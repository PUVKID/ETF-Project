"""실제 원장에 쓰지 않는 격리 검증입니다."""
from copy import deepcopy
from datetime import datetime, timedelta, timezone
import importlib.util
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('strategy_lab',ROOT/'전략비교.py')
lab=importlib.util.module_from_spec(spec);spec.loader.exec_module(lab)

def fixture():
    account={'initial_capital_krw':1000.0,'initial_value_usd':1000.0,'initial_fx':1.0,'current_balance_krw':1000.0,'cash_krw':0.0,'cash_usd':1000.0,'positions':[],'trades':[],'orders':[],'fx':{'rate':1.0,'as_of':'2026-12-01'},'created_at':'2026-12-01T22:00:00+00:00'}
    market={'series':{'QQQM':[{'date':'2026-12-01','raw_close':100.0,'close':100.0,'split':0,'dividend':0}]}}
    signal={'id':'v3:test','policy_version':3,'universe_hash':lab.UNIVERSE_HASH,'as_of':'2026-12-01','created_at':'2026-12-02T14:30:00+00:00','weights':{'QQQM':0.4},'reasons':{},'name':'test','max_positions':3,'cash_weight':0.6}
    quote={'symbol':'QQQM','price':100.0,'bar_start':'2026-12-02T14:31:00+00:00','bar_end':'2026-12-02T14:32:00+00:00','fetched_at':'2026-12-02T14:32:05+00:00','session_open':'2026-12-02T14:30:00+00:00','session_close':'2026-12-02T21:00:00+00:00','regular_session':True,'interval_seconds':60,'source':'격리 검사'}
    return account,market,signal,{'quotes':{'QQQM':quote}}

class Tests(unittest.TestCase):
    def test_seed_independent_and_source_preserved(self):
        a,m,s,q=fixture();original=deepcopy(a);state=lab.seed(a,m,'2026-12-02T14:30:00+00:00')
        state['accounts']['model']['cash_usd']=1
        self.assertEqual(state['accounts']['hold']['cash_usd'],1000)
        self.assertEqual(a,original)

    def test_no_double_fill_and_slippage_applied(self):
        a,m,s,q=fixture();state=lab.seed(a,m,'2026-12-02T14:29:00+00:00');fx={'rate':1.0,'as_of':'2026-12-01'}
        lab.advance(state,s,m,{'quotes':{}},fx,'2026-12-02T14:30:00+00:00')
        # Keep the observer active between polls while testing slippage and deduplication.
        lab.advance(state,s,m,{'quotes':{}},fx,'2026-12-02T14:31:00+00:00')
        lab.advance(state,s,m,q,fx,'2026-12-02T14:32:10+00:00')
        self.assertEqual(len(state['accounts']['model']['trades']),1)
        trade=state['accounts']['model']['trades'][0]
        self.assertAlmostEqual(trade['price_usd'],100.05)
        saved=deepcopy(state['accounts']['model'])
        lab.advance(state,s,m,q,fx,'2026-12-02T14:32:20+00:00')
        self.assertEqual(len(state['accounts']['model']['trades']),1)
        self.assertEqual(saved['cash_usd'],state['accounts']['model']['cash_usd'])
        self.assertEqual(len(state['accounts']['hold']['trades']),0)

    def test_future_quote_and_main_stop_do_not_fill(self):
        a,m,s,q=fixture();state=lab.seed(a,m,'2026-12-02T14:29:00+00:00');fx={'rate':1.0,'as_of':'2026-12-01'}
        lab.advance(state,s,m,q,fx,'2026-12-02T14:31:00+00:00')
        self.assertEqual(state['accounts']['model']['trades'],[])
        lab.advance(state,s,m,q,fx,'2026-12-02T14:32:10+00:00',stopped=True)
        self.assertEqual(state['accounts']['model']['trades'],[])

    def test_small_change_filtered(self):
        a,m,s,q=fixture();s['weights']['QQQM']=0.01
        lab.filtered_queue(a,s,{'QQQM':100.0},lab.RULES['band'])
        self.assertEqual(a['orders'][0]['status'],'cancelled')

    def test_observation_before_monitor_activation_cannot_fill(self):
        a,m,s,q=fixture();state=lab.seed(a,m,'2026-12-02T14:32:06+00:00')
        lab.advance(state,s,m,q,{'rate':1.0,'as_of':'2026-12-01'},'2026-12-02T14:32:10+00:00')
        self.assertEqual(state['accounts']['model']['trades'],[])

    def test_stale_pending_cancelled(self):
        a,m,s,q=fixture();state=lab.seed(a,m,'2026-12-02T14:29:00+00:00');fx={'rate':1.0,'as_of':'2026-12-01'}
        lab.advance(state,s,m,{'quotes':{}},fx,'2026-12-02T14:30:00+00:00')
        lab.advance(state,s,m,q,fx,'2026-12-07T14:32:10+00:00')
        self.assertTrue(all(o['status']!='pending' for o in state['accounts']['model']['orders']))
        self.assertEqual(state['accounts']['model']['trades'],[])

    def test_drawdown_remembers_trough_after_recovery(self):
        a,_,_,_=fixture()
        for value in (1000,900,950,1100):
            a['current_balance_krw']=value;lab.record_drawdown(a,'2026-12-02T14:32:10+00:00')
        self.assertAlmostEqual(a['max_drawdown'],0.1)
        self.assertEqual(a['peak_value_krw'],1100)

    def test_invalid_quote_does_not_poison_marks(self):
        _,m,_,q=fixture();q['quotes']['QQQM']['price']=float('nan')
        self.assertEqual(lab.valuation_marks(m,q,'2026-12-02T14:32:10+00:00')['QQQM']['raw_close'],100)

    def test_source_signal_lifetime_not_extended_by_late_queue(self):
        a,m,s,q=fixture();s['created_at']='2026-11-28T15:00:00+00:00'
        state=lab.seed(a,m,'2026-12-02T14:30:00+00:00');fx={'rate':1.0,'as_of':'2026-12-01'}
        lab.advance(state,s,m,{'quotes':{}},fx,'2026-12-02T14:30:00+00:00')
        lab.advance(state,s,m,q,fx,'2026-12-02T15:00:01+00:00')
        self.assertTrue(all(o['status']!='pending' for o in state['accounts']['model']['orders']))
        self.assertEqual(state['accounts']['model']['trades'],[])

    def test_rust_realized_and_fx_decomposition(self):
        a,_,_,_=fixture();a.update(initial_fx=1.0,fx={'rate':0.9},cash_usd=899.9)
        a['trades']=[{'symbol':'QQQM','side':'매수','quantity':1.0,'price_usd':100.0,'amount_usd':100.0,'fee_usd':0.1}]
        a['positions']=[{'symbol':'QQQM','quantity':1.0,'price_usd':95.0}]
        r=lab.audit_account(a)
        self.assertAlmostEqual(r['cash_gap_usd'],0.0)
        self.assertAlmostEqual(r['pnl_krw'],-104.59)
        self.assertAlmostEqual(r['exchange_cost_krw']+r['currency_change_krw']+r['market_pnl_krw']+r['trade_fees_at_end_fx_krw'],-104.59)

if __name__=='__main__':unittest.main(verbosity=2)
