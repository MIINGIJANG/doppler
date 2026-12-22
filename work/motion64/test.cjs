const fs=require('fs'),assert=require('node:assert/strict')
const h=fs.readFileSync(process.argv[2],'utf8'),src=h.split('<script>\n{')[1].split('const $ = (id)')[0]
const {simulate}=new Function(src.replace('  // ---- outside -> each window','  return {trafCars,dur,XI,src,TR}; // ---- outside -> each window')+';return {simulate}')()
const leave=new Function("exit58","idleX","VM",h.slice(h.indexOf("function leaveFrame58()"),h.indexOf("function driveFrame(tv)"))+";return leaveFrame58()")
let peak=0,worst='',n=0,min=1e5
for(const kind of ['pass','passR','approach','crossL','crossR','over','oncoming','horn','noise'])for(const truck of [false,true])for(let seed=1;seed<=4;seed++){
const {trafCars,dur,XI,src,TR}=simulate(kind,4000,'fb',{live:true,traffic:true,truck,seed,my:60,ev:80})
const cars=trafCars.filter(q=>q.cruise)
if(seed===1&&!truck)console.log(kind,cars.map(q=>Math.round(q.cruise*3.6)))
assert.equal(cars.length,4)
assert.equal(new Set(cars.map(q=>q.cruise)).size,4)
for(const q of cars)assert(src.some(a=>a.pos===q.pos&&a.cruise===q.cruise))
const e={g:{},start:0,cars:cars.map(c=>({c,s:c.sign,offset:c.pos(dur)[0],x0:c.pos(0)[0],v0:Math.max(0,c.sign*(c.pos(dur)[0]-c.pos(dur-.1)[0])*10)}))}
for(const q of e.cars)q.lag64=q.v0<.5?.38+.94*e.cars.filter(a=>a.c.laneCenter===q.c.laneCenter&&q.s*(a.offset-q.offset)>0).length:0
let prev
for(let i=0;i<=120;i++){
e.time=i/10;e.d=10*e.time
const now=leave(e,e.d,'drive').list
const lanes=new Map()
for(const [k,q] of now.entries()){
const pos=q.s*(q.x+e.d)
if(i)assert(pos>=prev[k]-.0001)
const last=lanes.get(q.c.laneCenter)
if(last!=null)assert(last-pos>=7.299)
lanes.set(q.c.laneCenter,pos)
}
prev=now.map(q=>q.s*(q.x+e.d))
}
for(let t=0;t<dur;t+=.1){
const lanes=new Map()
for(const c of cars){
const [x,y]=c.pos(t),a=c.sign*x
if(t>.1){
const dec=(2*x-c.pos(t+.1)[0]-c.pos(t-.1)[0])*100*c.sign
if(dec>peak){peak=dec;worst=[kind,truck,seed,t,c.laneCenter]}}

assert(Number.isFinite(x+y)&&c.sign*(c.pos(t+.01)[0]-x)>-1e-5)
if(kind.startsWith('cross'))assert(a<=c.sign*XI-14.399)
const front=lanes.get(c.laneCenter)
if(front!=null){assert(front-a>=7.299); min=Math.min(min,front-a)}
lanes.set(c.laneCenter,a)
}}}
console.log('gap',min,'decel',peak,worst)
const idle=new Function('opt','idleS','home58',h.slice(h.indexOf('  const IDLE_CARS ='),h.indexOf('  const still =',h.indexOf('  const IDLE_CARS =')))+';return idleCars()')
for(let t=0;t<600;t+=.1){const a=idle({my:60},t,false);assert(Math.abs(a[1].x-a[2].x)>40)}
