const fs=require('fs'),assert=require('node:assert/strict')
const h=fs.readFileSync(process.argv[2],'utf8'),src=h.split('<script>\n{')[1].split('const $ = (id)')[0]
const {simulate}=new Function(src.replace('  // ---- outside -> each window','  return {trafCars,dur,XI,src,TR}; // ---- outside -> each window')+';return {simulate}')()
let n=0,min=1e5
for(const kind of ['pass','passR','approach','crossL','crossR','over','oncoming','horn','noise'])for(const truck of [false,true])for(let seed=1;seed<=4;seed++){
const {trafCars,dur,XI,src,TR}=simulate(kind,4000,'fb',{live:true,traffic:true,truck,seed,my:60,ev:80})
const cars=trafCars.filter(q=>q.cruise)
if(seed===1&&!truck)console.log(kind,cars.map(q=>Math.round(q.cruise*3.6)))
assert.equal(cars.length,4)
assert.equal(new Set(cars.map(q=>q.cruise)).size,4)
for(const q of cars)assert(src.some(a=>a.pos===q.pos&&a.cruise===q.cruise))
for(let t=0;t<dur;t+=.1){
const lanes=new Map()
for(const c of cars){
const [x,y]=c.pos(t),a=c.sign*x
assert(Number.isFinite(x+y)&&c.sign*(c.pos(t+.01)[0]-x)>-1e-5)
if(kind.startsWith('cross'))assert(a<=c.sign*XI-14.399)
const front=lanes.get(c.laneCenter)
if(front!=null){assert(front-a>=7.299); min=Math.min(min,front-a)}
lanes.set(c.laneCenter,a)
}}}
console.log('min gap',min)
const idle=new Function('opt','idleS','home58',h.slice(h.indexOf('  const IDLE_CARS ='),h.indexOf('  const still =',h.indexOf('  const IDLE_CARS =')))+';return idleCars()')
for(let t=0;t<600;t+=.1){const a=idle({my:60},t,false);assert(Math.abs(a[1].x-a[2].x)>40)}
