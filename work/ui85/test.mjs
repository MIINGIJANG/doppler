// 개발판 85: 표 그리기 함수가 빈 자료, 경고 구간, 끊긴 음을 문제없이 그리는지, 리포트 칸이 그대로 있는지 확인
import fs from 'node:fs';import assert from 'node:assert/strict';
const h=fs.readFileSync(process.argv[2],'utf8'),a=h.indexOf('function draw(arr,tNow,span){'),b=h.indexOf('\n// the time of the sound now coming out',a);
let calls={};const g=new Proxy({},{get:(t,k)=>k in t?t[k]:(...q)=>{calls[k]=(calls[k]||0)+1;for(const v of q)if(typeof v==='number')assert(Number.isFinite(v),k);return {addColorStop(){}}},set:(t,k,v)=>(t[k]=v,true)});
const el={clientWidth:360,clientHeight:236,getContext:()=>g,dataset:{}};const run=new Function('$','document','devicePixelRatio','dur',h.slice(a,b)+';return draw')(()=>el,{documentElement:{dataset:{}}},2,39);
run([],0,0);const n=calls.fillRect||0;const arr=Array.from({length:200},(_,i)=>({t:i*.05,f:i%23<14?700+i*3:0,tonal:i%23<14,L:-4,detected:i>40&&i<120||i>150}));run(arr,10,0);assert(calls.fillRect>n);assert(el.measure59.vis.length===200);assert.equal(calls.createLinearGradient,4);
for(const k of ['firstAlert','firstDistance','alertTime','hitRate','hero85'])assert(h.includes(k),k);console.log('ui85: chart and report ok');
