'use strict';
const liveProgress=new ETFProgress.Progress();
let controlSnapshot=null,controlBusy=false,controlFresh=false;
const el=id=>document.getElementById(id);
const seoul=value=>new Date(value).toLocaleString('ko-KR',{timeZone:'Asia/Seoul',hour12:false})+' KST';
const phaseNames={running:'운용 중',pause_requested:'일시정지 대기',paused:'일시정지',stopping:'중지 처리 중',stopped:'중지됨',starting:'새 실행 시작 중',identity_changed:'실행 신원 확인 필요',partial_error:'일부 제어 실패 · 중지 확인 필요'};
function controlButtons(){
  const b=ETFProgress.buttonState(controlSnapshot?.display?.control?.phase,controlFresh&&!controlBusy);
  for(const [key,disabled] of Object.entries(b))el(`control-${key}`).disabled=disabled;
  if(controlSnapshot?.display?.control?.can_pause===false){el('control-pause').disabled=true;el('control-pause').title='학습 대기 중에만 메모리 일시정지를 할 수 있습니다';}else el('control-pause').title='';
  el('control-panel').setAttribute('aria-busy',String(controlBusy));
}
function staleControls(message){controlFresh=false;liveProgress.update({},'unavailable',performance.now());controlButtons();el('run-state').textContent=message||'연결 확인 필요 · 마지막 관측값';el('fit-eta').textContent='현재 상태 확인 후 계산';el('fit-end').textContent='예상 종료 미확정';}
function renderLive(state){
  controlSnapshot=state;
  const d=state.display||{},c=d.control||{};controlFresh=!d.error&&d.age_seconds<5;
  const failed=['error','failed','backoff'].includes(state.job?.status);
  const phase=controlFresh?(failed?'failed':c.phase):'unavailable';
  el('run-state').textContent=phase==='failed'?'운용 오류 · 작업자 상태 확인':phaseNames[phase]||'현재 상태 확인 필요';
  el('live-equity').textContent=typeof state.paper?.current_balance_krw==='number'?`${Math.round(state.paper.current_balance_krw).toLocaleString('ko-KR')}원`:'평가 대기';
  el('live-pnl').textContent=typeof state.paper?.pnl_pct==='number'?`초기 원금 대비 ${(state.paper.pnl_pct*100).toFixed(1)}% · 실제 주문 없는 모의계좌`:'손익 확인 중';
  el('fit-reuse').textContent=d.fit_counts?`이번 실행 새 학습 ${d.fit_counts.new_fit}회 / 동일 조건 복원 ${d.fit_counts.reused_fit}회`:'현재 실행 새 학습 / 복원 횟수 미계측 · 회차 식별자와 구분';
  el('run-message').textContent=c.message||state.job?.message||'실행 정보를 기다립니다';
  el('source-time').textContent=`화면 관측 ${d.observed_at?seoul(d.observed_at*1000):'미확정'} · 자료 기준 ${state.data?.as_of||'미확정'} · 1초 확인`;
  const progress=liveProgress.update(state.training||{},phase,performance.now());
  const track=el('fit-track');track.setAttribute('aria-valuemin','0');track.setAttribute('aria-valuemax','100');
  if(progress.percent===null){track.removeAttribute('aria-valuenow');el('fit-value').style.width='0%';el('fit-count').textContent='완료량 / 전체 단계 미확정';}
  else{track.setAttribute('aria-valuenow',progress.percent.toFixed(1));el('fit-value').style.width=`${progress.percent}%`;el('fit-count').textContent=`${progress.completed} / ${progress.total}단계 · 실제 ${progress.percent.toFixed(1)}%`;}
  el('fit-eta').textContent=progress.eta?`${ETFProgress.duration(progress.eta.low)} ~ ${ETFProgress.duration(progress.eta.high)}`:state.training?.status==='training'?'관측 속도 계산 중':'현재 학습 없음';
  el('fit-end').textContent=progress.eta?`${seoul(Date.now()+progress.eta.low*1000)} ~ ${seoul(Date.now()+progress.eta.high*1000)} · 예상 범위`:'예상 종료 미확정';
  el('run-end').textContent=phase==='running'?'상시 운용 · 종료 시각 없음':phase==='paused'?'일시정지 · 종료 시각 미확정':'예정 종료 시각 없음';
  el('run-total').textContent='전체 완료율 미확정 · 사용자 중지까지 반복';
  el('checkpoint-size').textContent=ETFProgress.bytes(d.checkpoint?.bytes);
  el('checkpoint-note').textContent=d.checkpoint?.note||'저장본 확인 대기';
  const actual=new Set((state.data?.symbols||[]).map(x=>x.symbol));
  const expected=['QQQM','SCHG','SPYM','VTI','VEA','VWO','BND','IEF','TLT','SGOV','GLD','XLE','XLF','XLK','XLV','KRW=X'];
  const count=expected.filter(s=>actual.has(s)).length;
  el('data-count').textContent=`${count} / ${expected.length}개 시계열 확보 · ${(count/expected.length*100).toFixed(1)}%`;
  el('data-value').style.width=`${count/expected.length*100}%`;
  el('data-track').setAttribute('aria-valuenow',String(100*count/expected.length));
  const stageRoot=el('live-stages');const stageTitle=document.createElement('h3');stageTitle.textContent='단계별 마지막 관측';const slots=document.createElement('div');slots.className='stage-slots';const stages=[['수집',state.data?.status],['학습',state.training?.status],['검증',state.validation?.status],['모의운용',state.paper?.status]];
  for(const [name,status]of stages){const slot=document.createElement('div');slot.className='stage-slot'+(['completed','complete','ready','success'].includes(status)?' done':['running','training','collecting','validating','simulating','evaluating','loading'].includes(status)?' current':'');slot.title=`${name}: ${status?statusText(status):'미확정'}`;slot.setAttribute('aria-label',slot.title);slots.append(slot);}
  const summary=document.createElement('p');summary.textContent=stages.map(([name,status])=>`${name} ${status?statusText(status):'미확정'}`).join(' · ');const caution=document.createElement('p');caution.textContent='각 단계의 최근 상태 · 전체 완료율이 아닙니다';
  let raw=stageRoot.querySelector('details');if(!raw){raw=document.createElement('details');const label=document.createElement('summary');label.textContent='단계별 원문 보기';const pre=document.createElement('pre');raw.append(label,pre);}
  if(!raw.open)raw.querySelector('pre').textContent=JSON.stringify(Object.fromEntries(stages.map(([name,status])=>[name,status??null])),null,2);stageRoot.replaceChildren(stageTitle,slots,summary,caution,raw);
  el('live-storage').replaceChildren(...(d.storage||[]).map((disk,i)=>{const row=document.createElement('div');row.className=`storage-card gradient-${i+1}`;const label=document.createElement('span');label.textContent=`${disk.drive} ${i===0?'활성 작업 공간':'자료 보존 공간'}`;const value=document.createElement('strong');value.textContent=`${ETFProgress.bytes(disk.free)} 남음`;const note=document.createElement('small');const percent=disk.total>0?disk.free/disk.total*100:null;note.textContent=`전체 ${ETFProgress.bytes(disk.total)} · 여유 ${percent===null?'미확정':percent.toFixed(1)+'%'}`;const track=document.createElement('div');track.className='real-track';track.setAttribute('role','progressbar');track.setAttribute('aria-label',`${disk.drive} 디스크 여유 비율`);track.setAttribute('aria-valuemin','0');track.setAttribute('aria-valuemax','100');if(percent!==null)track.setAttribute('aria-valuenow',percent.toFixed(1));const bar=document.createElement('i');bar.style.width=percent===null?'0%':`${percent}%`;track.append(bar);row.append(label,value,track,note);return row;}));
  const rows=state.comparison?.candidates||[];
  el('live-comparison').replaceChildren(...rows.map((r,i)=>{
    const row=document.createElement('div');row.className=`compare-row gradient-${i}`;
    const name=document.createElement('span');name.textContent=r.name;
    const value=document.createElement('strong');value.textContent=`${(r.return*100).toFixed(1)}% · 낙폭 ${(r.max_drawdown*100).toFixed(1)}%`;
    const track=document.createElement('div');track.className='compare-track';const bar=document.createElement('i');
    // 수익률을 완료율처럼 표시하지 않고 0 기준 ±5% 고정 축에 위치합니다.
    bar.style.left=`${50+Math.min(0,Math.max(-5,r.return*100))*10}%`;bar.style.width=`${Math.min(5,Math.abs(r.return*100))*10}%`;
    track.append(bar);row.append(name,value,track);return row;
  }));
  el('compare-note').textContent=`전진 비교 시작 ${state.comparison?.started_at||'미확정'} · 원계좌와 별도 기간 · 0 기준 ±5% 축 · 자료 ${state.comparison?.updated_at||'미확정'}`;
  const age=state.comparison?.updated_at?(Date.now()-Date.parse(state.comparison.updated_at))/1000:Infinity;
  if(age>120)el('compare-note').textContent+=' · 오래된 비교 관측';
  controlButtons();if(!controlFresh)staleControls(d.error||'연결 확인 필요 · 마지막 관측값');
}
for(const action of ['pause','resume','stop','restart'])el(`control-${action}`).addEventListener('click',()=>{
  if(!controlFresh||controlBusy)return;
  if(action==='stop'||action==='restart'){
    el('confirm-title').textContent=action==='stop'?'현재 운용을 중지할까요?':'저장 가중치에서 새 실행을 시작할까요?';
    el('confirm-description').textContent=action==='stop'?'수집·학습·모의운용에 협조적 중지를 요청합니다. 현재 미완료 학습은 채택되지 않으며 마지막 완료 가중치를 보존합니다.':'같은 실행의 재개가 아닙니다. 완료 가중치 무결성을 확인한 뒤 새 실행을 만듭니다. 과거 optimizer 상태는 복원하지 않습니다.';
    el('confirm-control').dataset.action=action;el('control-dialog').showModal();return;
  }
  sendControl(action);
});
el('cancel-control').addEventListener('click',()=>el('control-dialog').close());
el('confirm-control').addEventListener('click',()=>{const a=el('confirm-control').dataset.action;el('control-dialog').close();sendControl(a);});
async function sendControl(action){
  controlBusy=true;controlButtons();el('run-message').textContent='제어 요청을 처리하고 있습니다';
  try{
    const response=await fetch('/api/control',{method:'POST',headers:{'Content-Type':'application/json','X-Command-Token':controlSnapshot.display.command_token},body:JSON.stringify({action,run_id:controlSnapshot.display.control.run_id}),signal:AbortSignal.timeout(10000)});
    const result=await response.json();if(!response.ok||!result.accepted)throw new Error(result.error||'제어 요청 실패');
    await fetchState();
  }catch(e){el('run-message').textContent=`제어 확인 필요 · ${e.message}`;controlFresh=false;}
  finally{controlBusy=false;controlButtons();}
}
