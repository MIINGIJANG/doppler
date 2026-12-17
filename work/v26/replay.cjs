const fs=require('fs'),make=require('../v25/cases.cjs'),root='work/v26/',sr=22050
let [name,lo,hi,step,base]=process.argv.slice(2)
const html=fs.readFileSync(root+base+'.html','utf8')
const src=html.split('<script>\n{')[1].split('const $ = (id)')[0].replace('return { tracked, displayDir,','return { raw:[fT,tonDb,frac,span,glide,hilo,gconf,tdoa,L,+tonal],tracked, displayDir,')
const {simulate,liveCtl,liveMix,analyzeBuffers,simTruth}=new Function(src+';makeMusic=n=>new Float32Array(n);return {simulate,liveCtl,liveMix,analyzeBuffers,simTruth}')()
for(let i=+lo;i<+hi;i+=+step){
 const path=root+name+'/'+i+'.json';if(fs.existsSync(path))continue
 const k=i%24,kind=['over','crossL','horn','passR','noise','over','crossR','opp2','crossL','horn','oncoming','over','noise','pass','approach','crossR','over','horn','pass','opp3','noise','over','crossR','passR'][k]
 const {place,opts}=make(i+1240)
 opts.live=true;opts.music=false
 if(/pass|approach/.test(kind))opts.ev=Math.max(opts.my+20,opts.ev)
 const saved=root+'data/'+i
 let t0=Date.now(),data,M
 while(!fs.existsSync(saved+".json"))Atomics.wait(new Int32Array(new SharedArrayBuffer(4)),0,0,2000);if(false){
  const L=simulate(kind,sr,place,opts)
  const c=liveCtl({aL:+['openL','openB'].includes(opts.win),aR:+['openR','openB'].includes(opts.win),gS:1,gT:1,gM:0})
  if(i%7===0)c.set(4,'aL',1)
  const m=liveMix(L,c);m.render(L.n);M=m.MIC
  const truth=[]
  for(let j=0;j<L.n;j+=256){
   const t=(j+256)/sr,a=L.geo?simTruth(L.geo,t):{r:0,th:0}
   truth.push([a.th,L.geo?(simTruth(L.geo,t+.5).r-a.r)*2:0,a.r,L.yawAt?.(t)??null,L.spdAt(t)])
  }
  data={i,kind,place,opts,geom:L.geom,truth}
  fs.writeFileSync(saved+'.bin',Buffer.concat(M.map(x=>Buffer.from(x.buffer))))
  fs.writeFileSync(saved+'.json',JSON.stringify(data))
 }else{
  data=JSON.parse(fs.readFileSync(saved+'.json'))
  const buf=fs.readFileSync(saved+'.bin'),a=new Float32Array(buf.buffer,buf.byteOffset,buf.byteLength/4);M=[a.subarray(0,a.length/2),a.subarray(a.length/2)]
 }
 const get=t=>data.truth[Math.round(t*sr/256)-1]
 const res=analyzeBuffers(M,sr,data.geom,t=>get(t)[3],t=>get(t)[4])
 const frames=res.map((r,j)=>[+r.detected,r.motion,r.displayDir,r.dir,r.score,...r.raw])
 fs.writeFileSync(path,JSON.stringify({i,kind,place,frames},(k,v)=>typeof v==='number'?Math.round(v*10000)/10000:v))
 console.log(i,kind,res.find(r=>r.detected)?.t.toFixed(2)??'-',Date.now()-t0)
}
