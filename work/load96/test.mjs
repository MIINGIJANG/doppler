// 개발판 96: 준비하는 동안 그리지 않다가, 준비가 끝나거나 먼저 출발하면 바로 그린다
import fs from 'node:fs';import assert from 'node:assert/strict';
const src=fs.readFileSync(new URL('./load96.js',import.meta.url),'utf8'),h=fs.readFileSync(process.argv[2],'utf8');assert(h.includes(src.trim()));assert(h.includes('id="load96"'));
const run=async(job,first)=>{const log=[],bar={style:{}},set=new Set(),box={classList:{add:k=>set.add(k),remove:k=>set.delete(k)}},note={parentNode:box,querySelector:()=>bar,remove(){note.gone=true}};
 const warm96={step:0,job:null,timer:0},G={dopplerGL:a=>{log.push([warm96.step,!!a.live]);if(warm96.step===1)warm96.job=job},refreshDrive:()=>G.dopplerGL({live:false})};
 new Function('globalThis','warm96','document','r','setInterval','clearInterval','setTimeout',src)(G,warm96,{getElementById:()=>note},{info:{programs:[{isReady:()=>true},{isReady:()=>false}]}},f=>(f(),1),()=>{},()=>{});
 G.dopplerGL({live:false});if(first){assert(set.has('warm96'));assert.equal(bar.style.transform,'scaleX(0.5)');G.dopplerGL({live:false});assert.equal(log.length,1);G.dopplerGL({live:true});assert(note.gone);assert.deepEqual(log[1],[3,true])}
 await new Promise(r=>setImmediate(r));assert(note.gone);assert(!set.has('warm96'));assert.equal(log.length,2);assert.equal(log[1][0],3)};
await run(Promise.resolve());await run(Promise.reject(Error('x')));await run(null);await run(new Promise(()=>{}),true);console.log('load96: ready bar, early start, failed preparation ok');
