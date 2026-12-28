// 개발판 102: 그림 시계, 단계 스위치, 숫자 키를 브라우저 없이 본다
import fs from 'node:fs';import assert from 'node:assert/strict'
const d=f=>fs.readFileSync(new URL(f,import.meta.url),'utf8'),h=fs.readFileSync(process.argv[2],'utf8'),clock=d('./clock.js'),level=d('./level.js'),keys=d('./keys.js')
for(const k of [clock,level,keys,d('./level.css')])assert(h.includes(k.trim()))
// 1. 시계: 화면 주기가 흔들려도 60장 화면에서는 꼭 한 칸씩, 120장에서는 한 장 걸러 한 칸씩, 30장에서는 두 칸씩 흐른다
const make=(hold,gap)=>{let now=0,q=[],n=0;const g={HOLD102:hold};const c=new Function('globalThis','performance','requestAnimationFrame',clock+';return clock102')(g,{now:()=>now},f=>q.push(f));return {c,go(){now=gap(++n);const a=q;q=[];for(const f of a)f()},get now(){return now}}}
let seed=1;const rnd=()=>(seed=seed*16807%2147483647)/2147483647
for(const [ms,want] of [[1000/60,[1]],[1000/120,[0,1]],[1000/30,[2]]]){const o=make(false,n=>n*ms+(rnd()-.5)*5),steps=[];let last=0,ran=0;const f=()=>{ran++;o.c.next(f)};o.c.next(f);o.go();for(let i=0;i<1200;i++){o.go();steps.push(o.c.tick-last);last=o.c.tick}
 const odd=steps.slice(10).filter(n=>!want.includes(n)).length;assert(odd<=2,ms+' '+odd);assert(Math.abs(o.c.tick-o.now*.06)<2.5,'실제 시간과 어긋남')}
{const o=make(false,n=>n*1000/60);o.c.next(()=>{});for(let i=0;i<5;i++)o.go();const t=o.c.tick;for(let i=0;i<120;i++)o.go();assert(o.c.now()>=1900,'쉬는 동안 흐른 시간')}
{const o=make(true,n=>n*16),seen=[];const f=t=>{seen.push(Math.round(t*.06));o.c.next(f)};o.c.next(f);const no=o.c.next(()=>assert.fail('취소한 일'));o.c.cancel(no);o.go();assert.equal(seen.length,0);o.c.step(5);assert.deepEqual(seen,[1,2,3,4,5])
 const a=o.c.random(7),b=o.c.random(7),x=[a(),a(),a()];assert.deepEqual(x,[b(),b(),b()]);assert(x.every(v=>v>=0&&v<1)&&new Set(x).size===3)}
// 2. 스위치: 3을 켜면 1~3이 차례로 켜지고, 내리면 거꾸로 꺼진다. 0에서는 단계 코드가 하나도 불리지 않는다
class Any{constructor(){this.children=[];this.texture={};this.width=this.height=8}add(){}setSize(w,h){this.width=w;this.height=h}updateProjectionMatrix(){}set(){return this}copy(){return this}}
const g={refreshDrive(){log.push('다시 그림')}},log=[],T=new Proxy({},{get:()=>Any}),r={shadowMap:{},setRenderTarget(){},setClearColor(){},clear(){},render(){log.push('붙박이')}}
const flat={matrixWorld:{elements:Array(16).fill(0)},updateWorldMatrix(){},visible:false},eyes={near:1,far:9,position:{},projectionMatrix:{elements:Array(16).fill(1)}},stage={traverse(){}}
const L=new Function('globalThis','T','scene','cam','r','ego','u77','clock102','curve61','route','ribbon','senseMarker',level+';return level102')(g,T,stage,eyes,r,{},{},{hold:false,random(){}},{},flat,flat,{...flat,children:[flat]})
for(const n of [1,2,3])L.add(n,{on:()=>log.push('켬'+n),off:()=>log.push('끔'+n),frame:()=>log.push('장'+n),hdr:(t,o)=>log.push('빛'+n)})
const world={texture:{},depthTexture:{}};L.frame({});assert.equal(L.hdr(world,8,8,eyes),world.texture);assert.equal(L.front(8,8),null);assert.deepEqual(log,[])
g.LEVEL=3;assert.deepEqual(log.splice(0),['켬1','켬2','켬3','다시 그림']);L.frame({});assert.notEqual(L.hdr(world,8,8,eyes),world.texture);assert.deepEqual(log.splice(0),['장1','장2','장3','빛1','빛2','빛3'])
g.LEVEL=1;assert.deepEqual(log.splice(0),['끔3','끔2','다시 그림']);g.LEVEL=1;assert.deepEqual(log,[]);g.LEVEL=99;assert.equal(g.LEVEL,9);g.LEVEL='x';assert.equal(g.LEVEL,0);assert.throws(()=>L.add(10,{}));log.length=0
L.pinned.scene.children.push({visible:true});assert.equal(L.front(8,8),null);g.LEVEL=1;log.length=0;assert(L.front(8,8));assert.deepEqual(log,['붙박이'])
// 3. 숫자 키: 창이 열려 있거나 글자를 쓰는 중이면 듣지 않는다
{const say=[],G={level102:{slots:L.slots,waiting:false,watch:f=>{turned=f}}};let turned;let press,open=false;const view={hidden:false},note={classList:{add(){},remove(){}},set textContent(v){say.push(v)}}
 let LV=0;Object.defineProperty(G,'LEVEL',{get:()=>LV,set:v=>{LV=v}})
 new Function('globalThis','document','clock102','setTimeout','clearTimeout','with_','{'+keys.replace(/\bLEVEL\b(?! ·|')/g,'globalThis.LEVEL')+'}')(G,{getElementById:k=>k==='driveView'?view:note,querySelectorAll:()=>[],querySelector:()=>open?{}:null,addEventListener:(k,f)=>{press=f}},{hold:false},()=>0,()=>{})
 const key=(code,o={})=>press({code,target:{closest:()=>null},preventDefault(){},...o});key('Digit3');assert.equal(LV,3);key('Numpad7');assert.equal(LV,7);assert.match(say.at(-1),/디테일/);G.level102.waiting=true;key('Digit4');assert.match(say.at(-1),/준비/);G.level102.waiting=false;turned();assert.match(say.at(-1),/반사/);key('Digit7');key('Digit2',{ctrlKey:true});key('Digit2',{target:{closest:()=>({})}});key('KeyR');open=true;key('Digit2');assert.equal(LV,7);open=false;key('Digit0');assert.equal(LV,0);assert.match(say.at(-1),/처음/)}
// 4. 그림에 쓰는 시각은 그림 시계만 읽고, 씨앗 없는 무작위 값은 없다
const code=h.replace(/[A-Za-z0-9+/=]{200,}/g,'').replace(/^\s*\/\/.*$/gm,'');assert.equal(code.split('Math.random').length,1)
const live=code.slice(code.indexOf('function playLive()'),code.indexOf('// 정지 pauses')>0?code.indexOf('// 정지 pauses'):undefined).slice(0,9000);assert(!/performance\.now|requestAnimationFrame/.test(live))
for(const k of ['function moveCamera(','function adapt66(','function idle(ts)']){const i=code.indexOf(k);assert(i>0&&!/performance\.now|requestAnimationFrame/.test(code.slice(i,i+2600)),k)}
assert(h.includes("small||!level102.now?t.texture:level102.hdr(")&&h.includes('if(level102.now)level102.frame('))
// 5. 아홉 단계가 모두 들어 있고, 단계마다 이름이 있다
for(let n=1;n<=9;n++){const code=d(`./levels/${n}.js`);assert(h.includes(code.trim()),'단계 '+n);assert(code.startsWith(`// LEVEL ${n} · `));assert(code.includes(`level102.add(${n},`));assert(!/Math\.random|performance\.now|Date\./.test(code))}
console.log('level102 ok')
