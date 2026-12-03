'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const path=require('node:path');const root=__dirname;
const source=fs.readFileSync(path.join(root,'web/app.js'),'utf8'),html=fs.readFileSync(path.join(root,'web/index.html'),'utf8');
const ids=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);assert.equal(new Set(ids).size,ids.length);
const nodes={};let calls=0,release;
const element=()=>({textContent:'',innerHTML:'',dataset:{},style:{},open:false,disabled:false,classList:{toggle(){},add(){},remove(){}},setAttribute(){},addEventListener(){},querySelector(){return element()},checkValidity(){return true},scrollIntoView(){},focus(){}});
const context={DisplayNumbers:require('./web/numbers.js'),document:{querySelector(s){return nodes[s]||=element()},querySelectorAll(){return []},documentElement:element()},window:{matchMedia(){return{matches:false}}},localStorage:{getItem(){return null},setItem(){}},setTimeout(){},AbortSignal,AbortController,URLSearchParams,console,fetch:()=>{calls++;return new Promise(r=>release=r)}};
vm.createContext(context);vm.runInContext(source.replace(/poll\(\);\s*$/,''),context);
// 렌더 함수의 DOM 계약도 실제 전체 코드를 읽어 확인합니다.
for(const match of source.matchAll(/\$\('#([^']+)'\)/g))assert.ok(ids.includes(match[1]),`누락 ID ${match[1]}`);
vm.runInContext('render=()=>{};const first=fetchState();const second=fetchState();if(first!==second)throw Error("중첩 상태 요청");',context);
assert.equal(calls,1);release({ok:true,text:async()=>JSON.stringify({})});
setImmediate(()=>{assert.equal(calls,1);console.log('전체 기존 DOM ID·중복 ID·상태 요청 공유 계약 PASS')});
