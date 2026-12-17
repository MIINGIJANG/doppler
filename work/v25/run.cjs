const fs=require('fs'),make=require('./cases.cjs'),[file,a,b,step,dir,sample]=process.argv.slice(2)
const html=fs.readFileSync(file,'utf8')
let src=html.split('<script>\n{')[1].split('const $ = (id)')[0]
if(['raw','fresh'].includes(dir))src=fs.readFileSync('work/v25/trace.js','utf8')+src.replace('return { windy, t, f:','return { vector:frameVector(this,t,tonal,L,tonDb,fT,dirNow,slope,score,hilo,glide,gconf,tdoa,frac,span,motion),windy, t, f:')
let {simulate,analyzeBuffers,evalCase,simTruth}=new Function(src+';return {simulate,analyzeBuffers,evalCase,simTruth}')()
for(let i=+a;i<+b;i+=+step){
 const path='work/v25/'+dir+'/'+i+'.json';if(fs.existsSync(path))continue
 const {kind,opts,place}=make(i),sr=+sample||22050
 const start=Date.now()
 const sim=simulate(kind,sr,place,opts)
 const res=analyzeBuffers(sim.mic,sr,sim.geom,sim.yawAt,sim.spdAt)
 const row=evalCase(kind,place,opts,sr,true,()=>res,sim)
 if(!row)throw Error('bad case '+i)
 const frames=[]
 for(let j=0;j<res.length;j+=8){
 const r=res[j]
 let th=0,v=0,range=0
 if(sim.geo){let x=simTruth(sim.geo,r.t);th=x.th;range=x.r;v=2*(simTruth(sim.geo,r.t+.5).r-range)}
 const round=v=>Math.round(v*1e4)/1e4
 frames.push([round(r.t),round(th),round(v),round(range),+r.detected,r.motion,r.vector?.map(round),r.dir?.map(round),r.displayDir??null])
 }
 fs.writeFileSync(path,JSON.stringify({i,row,frames}))
 console.log(i,kind,row.alarm,frames.length,Date.now()-start)
}
