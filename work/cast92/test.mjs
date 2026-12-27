// 개발판 92: 보행자 그림자가 걸음과 같은 식을 쓰는지, 유리와 창은 그림자를 만들지 않는지 확인
import fs from 'node:fs';import assert from 'node:assert/strict';
const h=fs.readFileSync(process.argv[2],'utf8');assert(h.includes("wear82[g].onBeforeCompile.call(this,p,q)")&&h.includes('m.customDepthMaterial=veil92'));assert(h.includes('!!opt.cast&&!mat.transparent&&mat!==pane75'));
for(const n of ['busstop','lamp','bench','planter'])assert(h.includes(`solid92('${n}',`),n);assert(h.includes('night?-12:-7)'));console.log('cast92: walker and street shadows ok');
