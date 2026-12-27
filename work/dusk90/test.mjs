// 개발판 90: 크게 보기 막대가 장면 위에 뜨고 시점이 함께 올라가는지, 해질녘 노면 반사가 줄었는지 확인
import fs from 'node:fs';import assert from 'node:assert/strict';
const h=fs.readFileSync(process.argv[2],'utf8');assert(h.includes('.focusDrive #driveView:not([hidden]){position:absolute;inset:0'));
const src=fs.readFileSync(new URL('./dusk90.js',import.meta.url),'utf8');assert(h.includes(src.trim()));
let on=false;const rect=o=>({getBoundingClientRect:()=>o,offsetHeight:o.height}),g={sceneLift76:()=>7},doc={body:{classList:{contains:()=>on}},getElementById:()=>rect({top:0,bottom:800,height:800}),querySelectorAll:()=>[rect({top:0,height:0}),rect({top:720,height:64})]};
new Function('document','globalThis',src)(doc,g);assert.equal(g.sceneLift76(),7);on=true;assert.equal(g.sceneLift76(),84);
assert(h.includes('duskRoad.envMapIntensity=useDusk?.55:1'));console.log('dusk90: focus overlay, dusk road ok');
