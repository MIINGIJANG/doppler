// 개발판 75: 모델 묶음이 화면 안에서 원본 그대로 풀리는지, 크기가 실제 차와 맞는지, 결과 문장이 표시된 판단만 읽는지 확인
import fs from 'node:fs'
import zlib from 'node:zlib'
import assert from 'node:assert/strict'
const html=fs.readFileSync(process.argv[2],'utf8'),dir=new URL('.',import.meta.url)
const head=JSON.parse(fs.readFileSync(new URL('kit.json',dir))),raw=zlib.inflateRawSync(fs.readFileSync(new URL('kit.bin',dir)))
assert.equal(raw.length,head.size)
// 실행 화면에 들어간 해제 코드 그대로
const at=html.indexOf('const kit75=(()=>{'),src=html.slice(at,html.indexOf('\n})()',at)+5)
class G{constructor(){this.a={}}setAttribute(k,v){this.a[k]=v}setIndex(v){this.i=v}}
const T={BufferGeometry:G,BufferAttribute:class{constructor(array,itemSize){this.array=array;this.itemSize=itemSize}}}
const {kit75,all}=new Function('T',src.replace('const made=new Map()','globalThis.raw75=raw;const made=new Map()')+';return {kit75,all:globalThis.raw75}')(T)
assert(Buffer.from(all).equals(raw),'page inflate differs')
let parts=0,tris=0
const box=m=>{const lo=[9e9,9e9,9e9],hi=[-9e9,-9e9,-9e9];for(const g of Object.values(m)){const p=g.a.position.array;for(let i=0;i<p.length;i++){lo[i%3]=Math.min(lo[i%3],p[i]);hi[i%3]=Math.max(hi[i%3],p[i])}}return hi.map((v,i)=>v-lo[i])}
const count=m=>Object.values(m).reduce((n,g)=>n+g.i.array.length/3,0)
for(const name of Object.keys(head.models)){
 const m=kit75(name)
 for(const g of [...Object.values(m.near),...Object.values(m.far)]){
  const n=g.a.position.array.length/3,p=g.a.position.array,q=g.a.normal.array
  assert(g.i.array.length%3===0&&g.i.array.every(v=>v<n),name+' index');assert(p.every(Number.isFinite),name)
  let bad=0;for(let i=0;i<n;i++){const l=Math.hypot(q[i*4],q[i*4+1],q[i*4+2])/127;if(l<.9||l>1.1)bad++}
  assert(bad/n<.01,name+' normals '+bad+'/'+n);parts++;tris+=g.i.array.length/3
 }
}
// 길이 범위(m). 거울 포함 폭은 한 차로 3.5m 안에 있어야 한다.
const L={sedan:[4.5,5],suv:[4.5,5],hatch:[3.6,4.2],police:[4.5,5],amb:[5.7,6.4],fire:[7,8.5],truck:[7.5,9.2],bus:[7.5,9]}
for(const [name,[a,b]] of Object.entries(L)){const m=kit75(name),s=box(m.near);assert(s[2]>=a&&s[2]<=b&&s[0]<3.1,name+' '+s);assert(count(m.far)<count(m.near)*.2,name+' far');assert.deepEqual(box(m.far).map((v,i)=>Math.abs(v-s[i])<.35),[true,true,true],name+' far size')}
// 결과 문장은 화면에 표시된 상태와 방향만 읽는다.
const say=html.slice(html.indexOf('// 감지 결과를 한 문장으로'));const body=say.slice(0,say.indexOf('})()'))
assert(!/simulate|carsAt|srcAng|trueDir|\btruth\b/.test(body))
for(const word of ['id="say75"','id="hud75"','설정 기준','확률 아님','실차 미검증'])assert(html.includes(word),word)
console.log('kit',Object.keys(head.models).length,'models',parts,'parts',tris,'triangles; page inflate matches; sizes OK')
