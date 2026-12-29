// 개발판 77: 소리 분석과 안내 문구가 그대로인지, 재질과 하늘이 파일 안에 모두 들어 있는지, 화질 조절이 느릴 때만 움직이는지,
// 그림을 꾸미는 코드가 감지 값을 읽지 않는지 확인
import fs from 'node:fs'
import crypto from 'node:crypto'
import assert from 'node:assert/strict'
const html=fs.readFileSync(process.argv[2],'utf8'),read=n=>fs.readFileSync(new URL(n,import.meta.url),'utf8')
const main=html.split('<script>\n{')[1].split('</script>')[0],core=main.slice(0,main.indexOf('const $ = (id)'))
assert.equal(crypto.createHash('sha256').update(core).digest('hex'),read('../scene76/core.sha256').trim(),'analysis code changed')
for(const w of ['실제 도로에서의 감지 성능을 보장하지 않습니다','확률을 뜻하지 않습니다','확률 아님'])assert(html.replace(/<script[\s\S]*?<\/script>/g,'').includes(w),w)

const maps=fs.readdirSync(new URL('maps/',import.meta.url)).filter(f=>/jpg|webp/.test(f)).sort()
assert.deepEqual(maps,['day.jpg','dusk.jpg','lane.jpg','leaf.webp','road.jpg','road_n.jpg','walk.jpg','walk_n.jpg','wall.jpg','wall_n.jpg'])
for(const f of maps)assert(html.includes(fs.readFileSync(new URL('maps/'+f,import.meta.url)).toString('base64')),f+' is not the packed one')
assert(!/src=["']https?:|fetch\(["']https?:|\.src=["']https?:/.test(html),'pictures and code must not load from the network')
// 무게는 실제로 배포하는 파일로 잰다. 104부터 이 검사가 받는 plain.html은 압축해 떼어 내기 전의 글이라 더 크다
const ship=fs.readFileSync(new URL('../../Doppler-v24-3D.html',import.meta.url)).length;assert(ship<13_000_000,'page too heavy '+ship)
const drawing=['maps.js','world.js','car.js','street.js','road.js','pane.js','leaf.js','light.js','finish.js'].map(read).join('\n')
assert(!/truth|estimate|detected|confidence|liveDir|emergency/.test(drawing),'drawing code must not read detection or simulated positions')

// 화질 조절: 실제 코드를 가짜 시계로 돌린다
const src=read('light.js'),part=src.slice(src.indexOf('const pace77='))
function run(frame,{live=true,fixed=false,frames=1500}={}){
 let now=0;const size={x:2048,y:1024,set(x,y){this.x=x;this.y=y}},sun={shadow:{mapSize:size,map:null}},env={fixedQuality77:fixed}
 const p=new Function('performance','sun','globalThis','let sz="";'+part+';return {pace77,pace77Tick,cap77}')({now:()=>now},sun,env)
 for(let i=0;i<frames;i++){now+=frame(p.pace77.level);p.pace77Tick(live)}
 return {level:p.pace77.level,cap:p.cap77(),shadow:size.x}
}
assert.equal(run(()=>16.7).level,0);assert.equal(run(()=>8.3).level,0)
assert.equal(run(l=>[45,34,25,18][l]).level,2)
assert.deepEqual(run(l=>[120,90,70,50][l]),{level:3,cap:520000,shadow:1024})
assert.deepEqual(run(()=>33.3),{level:0,cap:2150000,shadow:2048},'a 30 Hz screen keeps full quality')
assert.equal(run(()=>90,{live:false}).level,0);assert.equal(run(l=>[120,90,70,50][l],{fixed:true}).level,0)
assert.equal(run(l=>[600,400,300,200][l]).level,3,'very slow devices also step down')
console.log(`11 maps packed offline, ${(html.length/1e6).toFixed(1)} MB; quality steps down only when slow and only while it helps; analysis code unchanged`)
