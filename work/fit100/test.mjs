// 개발판 100: 낮은 휴대폰 화면에서만 장면을 더 올린다
import fs from 'node:fs';import assert from 'node:assert/strict';
const src=fs.readFileSync(new URL('./fit100.js',import.meta.url),'utf8'),h=fs.readFileSync(process.argv[2],'utf8');assert(h.includes(src.trim()));assert(h.includes(fs.readFileSync(new URL('./fit100.css',import.meta.url),'utf8').trim()));
assert(h.indexOf(src.trim())>h.lastIndexOf('globalThis.sceneLift76=()=>{\n'));
const at=(im,innerHeight,focus=false)=>{const g={sceneLift76:()=>100};new Function('globalThis','document','innerHeight',src)(g,{documentElement:{dataset:{im}},body:{classList:{contains:()=>focus}}},innerHeight);return g.sceneLift76()};
assert.deepEqual([at('phone',664),at('phone',844),at('wide',664),at('phone',664,true)],[120,100,100,100]);console.log('fit100: short phone screens ok');
