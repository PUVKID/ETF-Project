'use strict';
// ETF의 실제 패널·점 자료에만 공통 디자인 동작을 연결합니다.
(()=>{
 const sections=[...document.querySelectorAll('main>.section')],links=[...document.querySelectorAll('.sidebar nav a')];
 function navigate(){
  let id=location.hash.slice(1)||'overview';
  if(id==='raw-values')id='validation';
  if(!sections.some(s=>s.id===id))id='overview';
  for(const section of sections)section.hidden=section.id!==id;
  for(const a of links){const selected=a.hash==='#'+id;a.classList.toggle('selected',selected);if(selected)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');}
 }
 window.addEventListener('hashchange',navigate);navigate();
 const tip=document.createElement('aside');tip.id='history-tip';tip.className='point-card';tip.hidden=true;tip.setAttribute('role','tooltip');document.body.append(tip);
 let anchor=null,restoringFocus=false;
 function close(restore=false){const previous=anchor;anchor=null;tip.hidden=true;if(previous){previous.removeAttribute('aria-describedby');if(restore){restoringFocus=true;try{previous.focus();}finally{restoringFocus=false;}}}}
 function show(point){
  if(anchor!==point)close();anchor=point;
  const e=(tag,text)=>{const n=document.createElement(tag);n.textContent=text;return n;};
  const dl=document.createElement('dl');
  for(const [label,value]of [['기록 날짜',point.dataset.date],['저장 원값',point.dataset.value],['기준','초기값 100'],['출처','현재 ETF API · 과거 정책 비교']])dl.append(e('dt',label),e('dd',value));
  tip.replaceChildren(e('small','과거 정책 관측'),e('h3',point.dataset.label),e('strong',point.dataset.value),dl,e('p','모의계좌 실현 수익이 아닌 별도 과거 정책 지수입니다. 날짜는 범주 간격으로 배치합니다.'));
  tip.hidden=false;point.setAttribute('aria-describedby',tip.id);
  const b=point.getBoundingClientRect(),t=tip.getBoundingClientRect();
  tip.style.left=Math.max(10,Math.min(innerWidth-t.width-10,b.left))+'px';
  tip.style.top=Math.max(10,Math.min(innerHeight-t.height-10,b.bottom+10))+'px';
 }
 const point=t=>t.closest?.('.history-point');
 document.addEventListener('pointerover',e=>{const p=point(e.target);if(p)show(p);});
 document.addEventListener('focusin',e=>{if(restoringFocus)return;const p=point(e.target);if(p)show(p);else if(!tip.contains(e.target))close();});
 document.addEventListener('click',e=>{const p=point(e.target);if(p)show(p);else if(!tip.contains(e.target))close();});
 document.addEventListener('keydown',e=>{
  if(e.key==='Escape'){close(true);return;}
  const p=point(e.target);if(!p)return;
  if(['Enter',' '].includes(e.key)){e.preventDefault();show(p);}
  if(['ArrowRight','ArrowLeft'].includes(e.key)){e.preventDefault();const points=[...p.closest('svg').querySelectorAll('.history-point')],index=points.indexOf(p),next=points[(index+(e.key==='ArrowRight'?1:-1)+points.length)%points.length];p.tabIndex=-1;next.tabIndex=0;next.focus();}
 });
 window.addEventListener('resize',()=>close());window.addEventListener('hashchange',()=>close());
})();
