const fs=require('fs'),assert=require('node:assert/strict')
const h=fs.readFileSync(process.argv[2],'utf8'),src=h.split('<script>\n{')[1].split('const $ = (id)')[0]
const {simulate}=new Function(src.replace('  // ---- outside -> each window','  return {trafCars,dur,XI,src,TR}; // ---- outside -> each window')+';return {simulate}')()
let peak=0,count=0
for(const kind of ['pass','passR','approach','oncoming'])for(const ev of [80,110])for(let seed=1;seed<=4;seed++){
 const {trafCars,dur}=simulate(kind,4000,'fb',{live:true,traffic:true,seed,my:60,ev})
 for(const c of trafCars){
 let max=0
 for(let t=0;t<dur;t+=.05){
 const y=c.pos(t)[1],off=y-c.laneCenter
 assert(Math.abs(off)<=.54001&&off*c.laneCenter>=0)
 if(c.sign<0||kind==='oncoming')assert.equal(off,0)
 max=Math.max(max,Math.abs(off))
 peak=Math.max(peak,Math.abs(y-c.pos(t+.05)[1])*20)
 }
 if(max>.25)count++
 }}
assert(count>0&&peak<.6)
console.log({peak,count})
