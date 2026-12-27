// 개발판 82: 보행자 네 종류의 비율, 걸음 규칙(팔과 다리를 가르는 폭), 가벼운 모델 크기, 두 가지 히말라야시다 확인
import fs from 'node:fs';import assert from 'node:assert/strict';
const kit=JSON.parse(fs.readFileSync(new URL('../model75/kit.json',import.meta.url),'utf8')).models,h=fs.readFileSync(process.argv[2],'utf8');
for(const n of ['person','person_w','person_s','person_o']){const p=kit[n].parts;
 const top=Math.max(p.trim.hi[1],p.wall.hi[1]);assert(top>1.68&&top<1.80,n+' height '+top);{const wide=p.wall.hi[0]-1.2;assert(wide<.32&&wide>.22,n+' arm width '+wide)} /* 팔은 x에 0.4m씩 세 단계가 더해져 실린다 */;assert(p.trim.lo[1]>-.02&&p.trim.lo[1]<.01,n+' feet');
 assert(p.far_trim.i+p.far_wall.i<(p.trim.i+p.wall.i)*.30,n+' far')}
assert(kit.cedar.parts.leaf.i!==kit.cedar_old.parts.leaf.i);
for(const k of ['cloth82','crowd82','cedar_old','hi82'])assert(h.includes(k),k);assert(!h.includes('cloth78='));
const folk=fs.readFileSync(new URL('./folk.js',import.meta.url),'utf8');assert(folk.includes('count>0'),'빈 묶음은 그리지 않는다');
console.log('scene82: 4 walkers, 2 cedars');
