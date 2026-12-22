const fs=require('fs')
for(const f of ['before','candidate']){
 const src=fs.readFileSync(f+'.html','utf8').split('<script>\n{')[1].split('const $ = (id)')[0],run=new Function(src+';return analyzeBuffers')()
 const sr=22050,counts=[]
 for(const slope of [100,240,350,420,500,-400]){
  let x=Float32Array.from({length:sr*5},(_,i)=>{const t=i/sr;return .05*Math.sin(2*Math.PI*((slope>0?400:1790)*t+.5*slope*t*t))})
  counts.push(run([x,x],sr,[[0,0,0],[.14,0,0]],()=>0,()=>14).filter(r=>r.detected).length)
 }
 console.log(f,counts)
}
