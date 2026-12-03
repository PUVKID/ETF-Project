"""기존 계좌를 변경하지 않는 원장 진단과 전진 병렬 모의운용입니다."""
from copy import deepcopy
from datetime import datetime, timezone
import argparse
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import subprocess
import sys
import time
import uuid

ROOT=Path(__file__).resolve().parent
PROJECT=ROOT.parent
PRIVATE=PROJECT/'1차/work/비공개'
WORK=ROOT/'work'
SPEC=importlib.util.spec_from_file_location('etf_existing_backend',PROJECT/'6차/src/__init__.py',submodule_search_locations=[str(PROJECT/'6차/src')])
BACKEND=importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name]=BACKEND
SPEC.loader.exec_module(BACKEND)
from etf_existing_backend.autotrading import queue_orders, fill_orders, apply_corporate_actions
from etf_existing_backend.core import save_json, now_iso
from etf_existing_backend.paper import mark_account
from etf_existing_backend.universe import UNIVERSE_HASH

RULES={
    'model':{'name':'모델 매일 조정','band':0.0,'minimum_usd':0.0,'weekly':False},
    'band':{'name':'모델 5%p·25달러 변경 기준','band':0.05,'minimum_usd':25.0,'weekly':False},
    'weekly':{'name':'모델 주 1회 조정','band':0.0,'minimum_usd':25.0,'weekly':True},
    'hold':{'name':'시작 시점 보유 유지','hold':True},
}
SLIPPAGE=0.0005
MONITOR_SESSION=uuid.uuid4().hex
# 30초 감시의 세 주기를 넘는 공백은 새 관측 활성화로 취급합니다.
MAX_OBSERVATION_GAP_SECONDS=90

def read(path):
    raw=path.read_bytes()
    return json.loads(raw.decode('utf-8-sig')),hashlib.sha256(raw).hexdigest()

def audit_account(account):
    args=['account',account['initial_value_usd'],account['initial_fx'],account['fx']['rate'],account['initial_capital_krw'],account['cash_usd'],account['cash_krw']]
    lines=['\t'.join(map(str,args))]
    for t in account['trades']:
        lines.append('\t'.join(map(str,['trade',t['symbol'],'B' if t['side']=='매수' else 'S',t['quantity'],t['price_usd'],t['amount_usd'],t['fee_usd']])))
    for p in account['positions']:
        lines.append('\t'.join(map(str,['position',p['symbol'],p['quantity'],p['price_usd']])))
    exe=ROOT/'target/release/etf-ledger-audit.exe'
    result=subprocess.run([str(exe)],input='\n'.join(lines)+'\n',text=True,encoding='utf-8',capture_output=True,check=True,timeout=10)
    value=json.loads(result.stdout)
    expected=account['cash_krw']+(account['cash_usd']+sum(p['quantity']*p['price_usd'] for p in account['positions']))*account['fx']['rate']
    if not math.isclose(value['value_krw'],expected,abs_tol=1e-6):raise ArithmeticError('Rust와 Python 평가액 불일치')
    value['reconciliation_status']='matched' if abs(value['cash_gap_usd'])<1e-6 and value['quantity_gap']<1e-6 else 'unexplained_movements'
    value['reconciliation_note']='현금·수량 차이는 입출금·분배금·분할을 포함해 별도 원장 대조 필요; 차이를 전략 손익으로 단정하지 않음'
    return value

def same_start_hold(account, market):
    trades=account['trades']
    if len(trades)<3 or any(t['side']!='매수' for t in trades[:3]):
        return {'status':'unavailable','reason':'최초 매수 세 건의 근거가 없습니다'}
    first=trades[:3]
    if {t['symbol'] for t in first}!={'QQQM','SCHG','SPYM'}:return {'status':'unavailable','reason':'기존 최초 세 종목 범위가 다릅니다'}
    end=min(rows[-1]['date'] for rows in market['series'].values())
    cash=account['initial_value_usd']-sum(t['amount_usd']+t['fee_usd'] for t in first)
    terminal=0.0
    for t in first:
        q=t['quantity']; rows=[r for r in market['series'][t['symbol']] if r['date']<=end]
        for r in rows:
            if r['date']>t['execution_date']:
                if r.get('split',0)>0:q*=r['split']
                cash+=q*r.get('dividend',0)
        terminal+=q*rows[-1]['raw_close']
    rate=account['fx']['rate']
    actual=account['cash_usd']+account['cash_krw']/rate
    for p in account['positions']:
        rows=[r for r in market['series'][p['symbol']] if r['date']<=end]
        actual+=p['quantity']*rows[-1]['raw_close']
    value=(cash+terminal)*rate
    return {'status':'ready','start':first[0]['execution_date'],'end':end,'value_krw':value,'actual_same_close_krw':actual*rate,'difference_krw':actual*rate-value,'return':value/account['initial_capital_krw']-1,'basis':'최초 실제 모의매수와 동일 수량·수수료·초기환전, 같은 일봉 종가·현재 환율; 추가 매매 없음'}

def valuation_marks(market, snapshot, current):
    marks={s:rows[-1] for s,rows in market['series'].items()}
    now=datetime.fromisoformat(current)
    for s,q in snapshot.get('quotes',{}).items():
        try:
            start,end,fetched,opening,closing=(datetime.fromisoformat(q[k]) for k in ('bar_start','bar_end','fetched_at','session_open','session_close'))
            price=float(q['price'])
            if (math.isfinite(price) and price>0 and q.get('regular_session') is True
                and q.get('interval_seconds') in (60,300) and (end-start).total_seconds()==q['interval_seconds']
                and opening<=start<end<=closing and end<=fetched<=now
                and end.date().isoformat()>=marks.get(s,{}).get('date','0000')):
                marks[s]={'raw_close':price,'date':end.date().isoformat(),'price_as_of':q['bar_end']}
        except (KeyError,ValueError,TypeError,OverflowError):pass
    return marks

def record_drawdown(account, current):
    value=account['current_balance_krw']
    if not math.isfinite(value) or value<=0:raise ValueError('유효하지 않은 비교 평가액')
    peak=max(account.get('peak_value_krw',account['initial_capital_krw']),value)
    account['peak_value_krw']=peak
    account['max_drawdown']=max(account.get('max_drawdown',0.0),1-value/peak)
    history=account.setdefault('equity_observations',[])
    if not history or history[-1]['value_krw']!=value:
        history.append({'observed_at':current,'value_krw':value})
        del history[:-3000]

def seed(account, market, current, snapshot=None, fx=None):
    base=deepcopy(account)
    mark_account(base,valuation_marks(market,snapshot or {},current),fx or base['fx'])
    capital=base['current_balance_krw']
    for key in ['trades','orders','processed_signal_ids','cash_movements','history']:base[key]=[]
    base.update(initial_capital_krw=capital,initial_value_usd=(capital-base['cash_krw'])/base['fx']['rate'],initial_fx=base['fx']['rate'],created_at=current,fees_usd=0.0,fees_krw=0.0,exchange_cost_krw=0.0,realized_pnl_krw=0.0)
    base['corporate_actions_through']={s:rows[-1]['date'] for s,rows in market['series'].items()}
    for p in base['positions']:
        p['cost_basis_usd']=p['value_usd'];p['cost_basis_krw']=p['value_krw'];p['average_cost_usd']=p['price_usd']
    base.pop('fx_receipt',None)
    base['peak_value_krw']=capital;base['max_drawdown']=0.0
    base['equity_observations']=[{'observed_at':current,'value_krw':capital}]
    return {'schema_version':1,'monitor_session':MONITOR_SESSION,'execution_active_after':current,'paused_with_main':False,'started_at':current,'initial_capital_krw':capital,'rules':deepcopy(RULES),'slippage_per_side':SLIPPAGE,'accounts':{k:deepcopy(base) for k in RULES},'weeks':{},'source_account_created_at':account['created_at'],'last_inputs':{},'last_error':None}

def filtered_queue(account, signal, prices, rule, current=None):
    before=len(account['orders'])
    observed=deepcopy(signal)
    observed['created_at']=current or now_iso()
    queue_orders(account,observed,prices)
    wealth=account['cash_usd']+sum(p['quantity']*prices.get(p['symbol'],p['price_usd']) for p in account['positions'])
    for order in account['orders'][before:]:
        notional=order['quantity']*prices[order['symbol']]
        order['signal_as_of']=signal['as_of']
        order['source_signal_created_at']=signal['created_at']
        # 작은 비중 변경은 사전에 고정한 금액·비중 기준으로만 건너뜁니다.
        if notional < rule.get('minimum_usd',0) or (wealth>0 and notional/wealth < rule.get('band',0)):
            order.update(status='cancelled',cancel_reason='고정한 변경 비중·금액 기준 미달',cancelled_at=signal['created_at'])

def quote_after_activation(quote, active_after):
    try:
        start=datetime.fromisoformat(quote['bar_start'])
        return start.tzinfo is not None and start>=active_after
    except (KeyError,ValueError,TypeError,OverflowError):
        return False


def advance(state, signal, market, snapshot, fx, current, stopped=False):
    series=market['series'];prices={s:rows[-1]['raw_close'] for s,rows in series.items()}
    marks=valuation_marks(market,snapshot,current)
    if not math.isfinite(float(fx['rate'])) or fx['rate']<=0 or fx['as_of']>current[:10]:raise ValueError('유효하지 않은 환율')
    moment=datetime.fromisoformat(current)
    previous=datetime.fromisoformat(state.get('updated_at',state['started_at']))
    if moment.tzinfo is None or previous.tzinfo is None or moment<previous:
        raise ValueError('관측 시각은 시간대를 포함하고 뒤로 이동하지 않아야 합니다')
    reason=None
    if state.get('monitor_session')!=MONITOR_SESSION:reason='monitor_start_or_legacy_restore'
    elif state.get('paused_with_main',False) and not stopped:reason='main_stop_released'
    elif (moment-previous).total_seconds()>MAX_OBSERVATION_GAP_SECONDS:reason='observation_gap_over_90_seconds'
    if reason:
        state['execution_active_after']=current
        state['last_activation_reason']=reason
    state['monitor_session']=MONITOR_SESSION
    active_after=datetime.fromisoformat(state.get('execution_active_after',state['started_at']))
    if active_after.tzinfo is None or active_after>moment:raise ValueError('관측 활성화 시각 오류')
    for key,account in state['accounts'].items():
        apply_corporate_actions(account,series)
        rule=state['rules'][key]
        valid_signal=signal and signal.get('universe_hash')==UNIVERSE_HASH and signal.get('as_of')==min(r[-1]['date'] for r in series.values())
        for order in account['orders']:
            if order['status']=='pending':
                age=(datetime.fromisoformat(current)-datetime.fromisoformat(order['created_at'])).total_seconds()
                source_age=(datetime.fromisoformat(current)-datetime.fromisoformat(order.get('source_signal_created_at',order['created_at']))).total_seconds()
                if age>96*3600 or not 0<=source_age<=96*3600 or order.get('signal_as_of')!=min(r[-1]['date'] for r in series.values()):
                    order.update(status='cancelled',cancelled_at=current,cancel_reason='전망 날짜 갱신 또는 96시간 초과')
        if not stopped and not rule.get('hold') and valid_signal:
            moment=datetime.fromisoformat(signal['created_at'])
            age=(datetime.fromisoformat(current)-moment).total_seconds()
            week=moment.isocalendar()[:2]
            week_key=f'{week[0]}-{week[1]}'
            if 0<=age<=96*3600 and (not rule.get('weekly') or state['weeks'].get(key)!=week_key):
                filtered_queue(account,signal,prices,rule,current)
                if rule.get('weekly'):state['weeks'][key]=week_key
        if not stopped and not rule.get('hold'):
            # 같은 무료 관측에 모든 후보 공통으로 불리한 5bp를 적용합니다.
            quotes={symbol:deepcopy(quote) for symbol,quote in snapshot.get('quotes',{}).items()
                    if quote_after_activation(quote,active_after)}
            for order in account['orders']:
                if order['status']=='pending' and order['symbol'] in quotes:
                    quotes[order['symbol']]['price']*=1+SLIPPAGE if order['side']=='매수' else 1-SLIPPAGE
            fill_orders(account,quotes,fx,current=current,max_age=1200)
        mark_account(account,marks,fx)
        record_drawdown(account,current)
    state['updated_at']=current
    state['paused_with_main']=bool(stopped)
    return state

def write_report(state, audit, benchmark):
    rows=[]
    for k,a in state['accounts'].items():
        rows.append({'id':k,'name':state['rules'][k]['name'],'value_krw':a['current_balance_krw'],'return':a['current_balance_krw']/state['initial_capital_krw']-1,'max_drawdown':a['max_drawdown'],'trades':len(a['trades']),'fees_krw':a['fees_krw'],'pending':sum(o['status']=='pending' for o in a['orders'])})
    hold_return=next(r['return'] for r in rows if r['id']=='hold')
    for r in rows:r['excess_return_vs_hold']=r['return']-hold_return
    report={'updated_at':state['updated_at'],'started_at':state['started_at'],'market_as_of':state.get('market_as_of'),'quote_as_of':state.get('quote_as_of'),'initial_capital_krw':state['initial_capital_krw'],'actual_account_audit':audit,'same_initial_hold':benchmark,'candidates':rows,'last_error':state.get('last_error'),'limitations':['원래 계좌·주문·모델·설정은 수정하지 않는 별도 모의계좌','과거 최고값으로 후보를 고르지 않은 사전 고정 규칙이며 수익 우위 미입증','모든 후보는 시작 때 같은 보유·현금·환율, 추가 납입 없음','무료 지연 1분봉·실제 기존 수수료 가정에 매수/매도 각각 불리한5bp 추가; 실제 호가차이 측정 아님','밴드·주간 방식은 기존 목표 비중과 달라질 수 있으며 손실 제한·종목별 상한의 상시 준수를 보장하지 않음','새 프로세스·이전 상태 복원·STOP 해제·90초 초과 관측 공백 뒤에는 활성화 이후 시작된 봉만 허용하며, 90초 이하 공백은 연속 관측으로 취급','향후 성과와 원래11월계좌 손익을 서로 다른 기간으로 구분','레버리지·공매도·실계좌 주문 없음, 자동 원계좌 전략 전환 없음']}
    save_json(WORK/'현재비교_비공개.json',report)
    text='# ETF 모의전략 전진 비교\n\n'+f"상태 확인 {state['updated_at']} · 시작 {state['started_at']}\n\n"
    text+=f"일봉 기준 {report['market_as_of']} · 단기 관측 {report['quote_as_of']} · 감시 오류는 같은 폴더의 감시상태_비공개.json에서 확인합니다.\n\n"
    text+='| 방식 | 평가액(원) | 시작 대비 | 보유 대비(%p) | 최대 관측 낙폭 | 신규 체결 | 매매비용(원) | 대기 |\n| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |\n'
    for r in rows:text+=f"| {r['name']} | {r['value_krw']:,.0f} | {r['return']:.2%} | {100*r['excess_return_vs_hold']:.2f} | {r['max_drawdown']:.2%} | {r['trades']} | {r['fees_krw']:,.0f} | {r['pending']} |\n"
    text+='\n## 기존 계좌 손실 진단\n\n| 항목 | 원화 기여 |\n| --- | ---: |\n'
    for k,n in [('환전 비용','exchange_cost_krw'),('환율 변화','currency_change_krw'),('종목·매매 가격 변화','market_pnl_krw'),('매매비용(현재 환율 환산)','trade_fees_at_end_fx_krw')]:text+=f"| {k} | {audit[n]:,.0f}원 |\n"
    if benchmark['status']=='ready':text+=f"\n최초3종목 동일매수 후 보유 {benchmark['value_krw']:,.0f}원, 같은 일봉종가로 원계좌 재평가 {benchmark['actual_same_close_krw']:,.0f}원. 차이 {benchmark['difference_krw']:,.0f}원. 기간 {benchmark['start']}~{benchmark['end']}.\n"
    text+='\n'+ '\n'.join('- '+s for s in report['limitations'])+'\n'
    if report['last_error']:text+='\n최근 오류: '+report['last_error']+'\n'
    (WORK/'모의전략_진행상황_비공개.md').write_text(text,encoding='utf-8')
    return report

def tick():
    WORK.mkdir(exist_ok=True)
    inputs={};values={}
    for name in ['모의계좌','시세','단기시세','환율','모의신호']:
        values[name],inputs[name]=read(PRIVATE/(name+'.json'))
    current=now_iso();path=WORK/'병렬계좌_비공개.json'
    state=read(path)[0] if path.exists() else seed(values['모의계좌'],values['시세'],current,values['단기시세'],values['환율'])
    signal=max(values['모의신호'],key=lambda r:r['created_at']) if values['모의신호'] else None
    stopped=(PRIVATE/'중지요청').exists()
    advance(state,signal,values['시세'],values['단기시세'],values['환율'],current,stopped)
    state['last_inputs']=inputs;state['last_error']=None;state['paused_with_main']=stopped
    state['market_as_of']=min(r[-1]['date'] for r in values['시세']['series'].values())
    state['quote_as_of']=max((q.get('bar_end','') for q in values['단기시세'].get('quotes',{}).values()),default=None)
    audit=audit_account(values['모의계좌'])
    benchmark=same_start_hold(values['모의계좌'],values['시세'])
    save_json(path,state)
    report=write_report(state,audit,benchmark)
    save_json(WORK/'감시상태_비공개.json',{'observed_at':current,'last_success_at':current,'status':'paused_with_main' if stopped else 'running','error':None})
    return report

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--watch',action='store_true');args=parser.parse_args()
    # 이중 실행이 비교 계좌를 동시에 덮어쓰지 않게 Windows 파일 잠금을 사용합니다.
    import msvcrt
    WORK.mkdir(exist_ok=True)
    with (WORK/'비교작업잠금').open('a+b') as lock:
        lock.seek(0);lock.write(b'1');lock.flush();lock.seek(0)
        msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
        while True:
            if (WORK/'중지요청').exists():break
            try:
                r=tick()
                if not args.watch:print(json.dumps(r,ensure_ascii=False));break
            except Exception as e:
                save_json(WORK/'최근오류_비공개.json',{'time':now_iso(),'error':str(e),'type':type(e).__name__})
                previous=read(WORK/'감시상태_비공개.json')[0] if (WORK/'감시상태_비공개.json').exists() else {}
                save_json(WORK/'감시상태_비공개.json',{'observed_at':now_iso(),'last_success_at':previous.get('last_success_at'),'status':'error','error':str(e)})
                if not args.watch:raise
            time.sleep(30)
if __name__=='__main__':main()
