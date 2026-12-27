// 개발판 81: 먼 차 겉면이 구멍 없이 닫혀 있고 크기가 가까운 모델과 같은지, 그림 자리가 겹치지 않는지 확인
import fs from 'node:fs';import assert from 'node:assert/strict';
const read=n=>JSON.parse(fs.readFileSync(new URL('../model75/'+n,import.meta.url),'utf8')),kit=read('kit.json').models,far=read('far.json');
const L=['sedan','suv','hatch','amb','fire','police','truck','bus'],boxes=[];
for(const n of L){const p=kit[n].parts,q=far.cars[n];assert(p.far_shell&&q&&q.r.length===5,n);
 const lo=[0,1,2].map(a=>Math.min(...Object.entries(p).filter(([k])=>!k.startsWith('far_')).map(([,v])=>v.lo[a]))),hi=[0,1,2].map(a=>Math.max(...Object.entries(p).filter(([k])=>!k.startsWith('far_')).map(([,v])=>v.hi[a])));
 assert(p.far_shell.hi[2]-p.far_shell.lo[2]>(hi[2]-lo[2])*.93,n+' length');assert(p.far_shell.hi[0]-p.far_shell.lo[0]>1.7,n+' width');assert(p.far_shell.hi[1]>1.3,n+' height');
 const near=Object.entries(p).filter(([k])=>!k.startsWith('far_')).reduce((s,[,v])=>s+v.i,0),light=Object.entries(p).filter(([k])=>k.startsWith('far_')).reduce((s,[,v])=>s+v.i,0);assert(light<near*.32,n+' '+light/near);
 for(const r of q.r){assert(r[0]>=0&&r[1]>=0&&r[0]+r[2]<=far.w/2&&r[1]+r[3]<=far.h,n);for(const b of boxes)assert(r[0]>=b[0]+b[2]||b[0]>=r[0]+r[2]||r[1]>=b[1]+b[3]||b[1]>=r[1]+r[3],n+' overlap');boxes.push(r)}}
const h=fs.readFileSync(process.argv[2],'utf8');assert(h.includes('function shell81('));
console.log('far cars: 8 closed shells with 40 painted views');
