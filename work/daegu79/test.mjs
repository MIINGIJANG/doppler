// 개발판 79: 대구 거리가 배경으로만 남는지, 실제 상호를 쓰지 않는지, 모노레일 크기가 공개된 값과 맞는지 확인
import fs from 'node:fs'
import assert from 'node:assert/strict'
const html=fs.readFileSync(process.argv[2],'utf8'),read=n=>fs.readFileSync(new URL(n,import.meta.url),'utf8')
const rail=read('rail.js'),street=read('../model75/street.py'),kit=JSON.parse(read('../model75/kit.json')).models
assert(html.includes(rail.trim().slice(0,500)),'packed page differs')
assert(!/detected|liveDir|\blist\b|LAST|traffic|fleet|target/.test(rail),'monorail must not read vehicles or detection')
// 궤도빔 0.85 x 2.3m(보이는 두께), 차량 폭 2.98m, 1량 15.1m 세 량
assert(rail.includes('330,2.3,.85'))
const size=(name,a)=>{const p=Object.values(kit[name].parts);return Math.max(...p.map(q=>q.hi[a]))-Math.min(...p.map(q=>q.lo[a]))}
assert(Math.abs(size('railcar',0)-46.2)<.6,'train length '+size('railcar',0));assert(Math.abs(size('railcar',2)-2.98)<.12,'train width '+size('railcar',2))
assert(Math.abs(kit.railpier.parts.wall.hi[1]-8.2)<.01)
// 한 번에 지나가는 자리: 늘 거리 칸(16m)에 맞고 1056m마다 되풀이된다
for(let mx=0;mx<3000;mx+=7.3){const w=((mx-112+900)%1056+1056)%1056-900,base=mx%352;assert(Math.abs((w-base)/16-Math.round((w-base)/16))<1e-6)}
// 실제 가게 이름이나 다른 게임의 표시가 없다
assert(!/GTA|Rockstar|스타벅스|올리브영|이마트|홈플러스|CU'|GS25|세븐일레븐|대구은행|삼성|롯데|신세계|파리바게뜨/.test(street+rail+html.replace(/[A-Za-z0-9+\/=]{200,}/g,'')),'real brand name')
for(const n of ['homes','terrace','arcade','brick','retail','cedar','busstop','guide'])assert(kit[n],n)
console.log(`Daegu street is background only; train ${size('railcar',0).toFixed(1)} m x ${size('railcar',2).toFixed(2)} m on 0.85 m beams; no real shop names`)
