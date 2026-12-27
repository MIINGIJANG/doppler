const fs=require('fs'),assert=require('node:assert/strict'),h=fs.readFileSync(process.argv[2],'utf8')
const cut=(a,b)=>h.slice(h.indexOf(a),h.indexOf(b,h.indexOf(a)))
const logic=cut('if (score > 0.6) { this.onT','// ----- approaching / receding')
const detect=new Function('score','dt','t',logic+';return this.detected')
const gate=new Function(cut('function warningGate71()', 'function playLive()')+';return warningGate71')()
const win=new Function('return '+cut('function winTxt(r)','// the four judgements'))()
assert(win({detected:true,pw:[.49,.01,.5,0]}).includes('불확실'))
for(const hz of [30,60,120]){
 let view=gate(),state={onT:0,offT:0,ridgeT:0},t=0
 function step(score){t+=1/hz;const detected=detect.call(state,score,1/hz,t);return {detected,rechecking:view({score,t,detected})!=null}}
 function run(sec,v){let r;for(let i=0;i<Math.round(hz*sec);i++)r=step(v);return r}
 assert(run(1.2,.71).detected)
 assert(!run(.2,.05).rechecking);run(.4,.85)
 assert(run(.5,.05).rechecking)
 for(let i=0;i<hz;i++)assert(step(i%2?.29:.32).rechecking)
 assert(step(.51).rechecking);assert(run(.2,.71).rechecking===false);run(1,.71)
 assert(run(1.8,.05).detected);assert(!run(.3,.05).detected)
}
const src=h.split('<script>\n{')[1].split('const $ = (id)')[0]
const {buildScene,scenePath,simTruth,chain}=new Function(src+cut('const chain = (P, X, pl)','// the way round things')+';return {buildScene,scenePath,simTruth,chain}')()
const deck=buildScene({cross:true,XI:100,z:7})
assert(scenePath(deck,[100,0,1],[100,4,9]).hit)
assert(!scenePath(deck,[100,0,1],[105,0,1])?.hit)
const bounce=chain([0,0,1],[12,0,1],[{ax:1,at:-6,n:1}])
assert.deepEqual(bounce.R,[[6,-6,1]])
const g={myX:t=>t*60/3.6,yMe:t=>0,z0:1,psi:()=>0,pos:t=>[-50+t*80/3.6,0,1]}
const emission=t=>t-simTruth(g,t).r/343
for(const t of [2,6,12,16]){
 const ratio=(emission(t+.005)-emission(t-.005))/.01
 const sign=t<9?1:-1
 assert(Math.abs(ratio-(343-sign*60/3.6)/(343-sign*80/3.6))<1e-5)
}
const gain=new Function('r','const AIR=.005;return 1'+cut('/ Math.max(r, 2) * Math.pow(10, -AIR * r / 20)',', b:'))
assert(Math.abs(20*Math.log10(gain(20)/gain(10))+6.0706)<.001)
console.log('window, warning timing, radial motion, spreading, occlusion and reflection OK')
let seed=71932
const rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
for(let i=0;i<200;i++){
 const check=gate(),dt=.01+.025*rand()
 let time=0
 const hop=(score,detected=true)=>check(Object.freeze({t:time+=dt,score,detected}))
 for(let k=0;k<50;k++)hop(rand()*.29)
 const burst=.02+.11*rand()
 for(let k=0;k*dt<burst;k++)assert(hop(.45+rand()*.55)!=null)
 assert(hop(.2)!=null)
 for(let k=0;k<20;k++)hop(.7)
 assert.equal(hop(.7),null)
 for(let k=0;k<50;k++)hop(.1)
 assert.equal(hop(.1,false),null)
 assert.equal(hop(.2),null)
}
console.log('200 traces OK')
