const fs=require('fs'),assert=require('node:assert/strict')
let src=fs.readFileSync(process.argv[2],'utf8').split('<script>\n{')[1].split('const $ = (id)')[0]
const {simulateSteps,liveCtl,liveMix,analyzeBuffers}=new Function(src+';makeMusic=n=>new Float32Array(n);return {simulateSteps,liveCtl,liveMix,analyzeBuffers}')()
for(const kind of ['noise','horn','crossL','pass','over']){
 const sr=22050,iter=simulateSteps(kind,sr,'fb',{my:kind==='horn'?0:60,ev:90,traffic:true,music:false,live:true,truck:true})
 let s,n=0;do{s=iter.next();n++}while(!s.done)
 const L=s.value;assert(n>1);assert(L.driveScene.cars.length>=4)
 const ctl=liveCtl({aL:0,aR:0,gS:1,gM:0,gT:1})
 ctl.set(2,'aR',1)
 const m=liveMix(L,ctl)
 m.render(L.n>>1);m.render(L.n)
 assert(m.MIC.every(a=>a.every(Number.isFinite)))
 const rr=analyzeBuffers(m.MIC,sr,L.geom,L.yawAt,L.spdAt)
 assert(rr.every(x=>!x.dir||x.dir.every(Number.isFinite)))
 console.log(kind,n,L.mySpd(L.dur),rr.filter(r=>r.detected).length,rr.filter(r=>r.tracked).length,rr.filter(r=>r.displayDir!=null).length)
}
