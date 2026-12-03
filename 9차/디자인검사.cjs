'use strict';
const fs=require('fs'),vm=require('vm'),assert=require('assert/strict');
const handlers={},events={},sections=['overview','holdings','trades','learning','validation','settings'].map(id=>({id,hidden:false}));
const links=sections.map(s=>({hash:'#'+s.id,classList:{toggle(k,v){this[k]=v}},setAttribute(k,v){this[k]=v},removeAttribute(k){delete this[k]}}));
function node(){return {children:[],style:{},dataset:{},append(...x){this.children.push(...x)},replaceChildren(...x){this.children=x},setAttribute(k,v){this[k]=v},removeAttribute(k){delete this[k]},contains(){return false},getBoundingClientRect(){return {width:300,height:250}}};}
let tip;const body=node();
const context={location:{hash:'#learning'},document:{querySelectorAll(s){return s==='main>.section'?sections:links},createElement(){const n=node();tip??=n;return n;},body,addEventListener(k,f){(handlers[k]??=[]).push(f)}},window:{addEventListener(k,f){(events[k]??=[]).push(f)}},innerWidth:320,innerHeight:600};
const emit=(bag,k,e)=>{for(const f of bag[k]||[])f(e)};
vm.runInNewContext(fs.readFileSync(__dirname+'/web/design.js','utf8'),context);
assert.equal(sections.filter(s=>!s.hidden)[0].id,'learning');assert.equal(links[3]['aria-current'],'page');
context.location.hash='#trades';emit(events,'hashchange');assert.equal(sections.filter(s=>!s.hidden)[0].id,'trades');assert.equal(links[3]['aria-current'],undefined);
let focused=false;const p={...node(),dataset:{label:'SPYM 단순 보유',date:'2026-12-01',value:'101.234'},closest(){return p},getBoundingClientRect(){return {left:310,bottom:580}},focus(){focused=true;emit(handlers,'focusin',{target:p})}};
emit(handlers,'focusin',{target:p});assert.equal(tip.hidden,false);assert.equal(tip.style.left,'10px');assert.equal(tip.children[2].textContent,'101.234');
emit(handlers,'keydown',{key:'Escape'});assert.equal(tip.hidden,true);assert.equal(focused,true);
console.log('카테고리·현재 메뉴·원값 tooltip·320px 좌표 제한·Escape 복귀 계약 PASS (실제 렌더 검사 아님)');
