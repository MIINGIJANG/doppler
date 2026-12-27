// 개발판 78: 번호판이 없는지, 길 끝 배경과 사람이 감지나 주행 위치를 읽지 않는지, 주행 차로에 들어오지 않는지 확인
import fs from 'node:fs'
import assert from 'node:assert/strict'
const html=fs.readFileSync(process.argv[2],'utf8'),read=n=>fs.readFileSync(new URL(n,import.meta.url),'utf8')
for(const f of ['../model75/cars.py','../model75/heavy.py'])assert(!/box\('(pl|plf|plate|platef|fp|fpf)'|s\['tag'\]/.test(read(f)),f+' brings licence plates back')
const far=read('far.js'),struct=read('struct.js');for(const s of [far,struct])assert(html.includes(s.trim().slice(0,400)),'packed page differs')
assert(!/target|\btruth|detected|liveDir|traffic|fleet|\blist\b|LAST/.test(far+struct),'background must not read vehicles or detection')
// 보행자는 보도 안쪽, 먼 차는 230m 밖에만 있다
const rnd=(i,k)=>{const v=Math.sin(i*63.7+k*21.9)*43758.5453;return v-Math.floor(v)}
let near=99;for(let i=0;i<46;i++){const s=i%2?1:-1,pair=i%5===3,x=s*(11+3.7+2.7*rnd(pair?i-2:i,2))+(pair?.62*s:0);near=Math.min(near,Math.abs(x))}
assert(far.includes('11+3.7+2.7*rnd(pair?i-2:i,2)')&&near>14,'people must stay on the pavement '+near)
const d=(at,own,now,mx)=>250+(((own?at+15*now-mx*.9:at-mx-14*now)%640)+640)%640
for(let i=0;i<2000;i++)assert(d(i*.37%640,i%2,i*.05,i*.8)>=250)
assert(far.includes('d=250+(((q.own?q.at+15*now-mx*.9:q.at-mx-14*now)%640)+640)%640'))
console.log(`no licence plates; people stay ${near.toFixed(1)} m from the centre line; background traffic beyond 250 m; background reads no detection data`)
