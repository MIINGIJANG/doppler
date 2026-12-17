// A causal second opinion for the simulator. Accumulate narrow ridges along
// multiple rising/falling slopes. A constant tone must not score as a sweep.
function ridgeEvidence(a,t){
 const s=a.ridges??={short:[],long:[],fast:[],slow:[],tones:[],until:0,frame:0}
 const every=++s.frame
 if(every%2)return t<s.until?s.reason:null
 function analyze(P,bin,rows,n,rate,dt){
  const lo=Math.round(515/bin),hi=Math.round(1860/bin),w=Math.round(260/bin)
  let band=0
  for(let k=lo-w;k<=lo+w;k++)band+=P[k]
  const energy=new Float32Array(hi-lo)
  for(let k=lo;k<hi;k++){
   const core=P[k-1]+P[k]+P[k+1]
   const ratio=core*(2*w-2)/(3*Math.max(1e-14,band-core))
   energy[k-lo]=Math.max(-2,Math.min(10,10*Math.log10(ratio+1e-12)-2))
   band+=P[k+w+1]-P[k-w]
  }
  rows.push(energy)
  if(rows.length<n)return [0,0,0]
  if(rows.length>n)rows.shift()
  let moving=0,flat=0,pitch=0
  for(let i=0;i<energy.length;i++){
   let sum=0
   for(let j=0;j<n;j++)sum+=rows[j][i]
   if(sum>flat){flat=sum;pitch=(i+lo)*bin}
  }
  for(const factor of [-1.24,-1,-.77,.77,1,1.24]){
   const delta=factor*rate*dt/bin
   const offs=rows.map((_,j)=>Math.round(delta*j))
   const first=Math.max(0,-offs[n-1]),last=energy.length-Math.max(0,offs[n-1])
   for(let i=first;i<last;i++){
    let sum=0
    for(let j=0;j<n;j++)sum+=rows[j][i+offs[j]]
    if(sum>moving)moving=sum
   }
  }
  return [moving/n,flat/n,pitch]
 }
 const dt=a.hop/a.sr
 const [fast,still]=analyze(a.P,a.bin,s.short,5,5200,dt*2)
 const count=(arr,value,size)=>{arr.push(value?1:0);if(arr.length>size)arr.shift();return arr.reduce((x,y)=>x+y,0)}
 const quick=count(s.fast,fast>3.45&&fast>still+.7,24)
 let reason=quick>=9?'fast':null
 if(!(every%4)){
  const [slow,plateau,hz]=analyze(a.PL,a.bin/4,s.long,8,400,dt*4)
  const long=count(s.slow,slow>3.25&&slow>plateau+.7,14)
  if(long>=6)reason='slow'
  if(plateau>=4.45&&hz>=535&&hz<=1080){
   const last=s.tones.at(-1)
   if(last&&t-last.end<.17&&Math.abs(hz/last.hz-1)<.035){
    last.end=t;last.hz=.8*last.hz+.2*hz;last.n++
   }else s.tones.push({t,end:t,n:1,hz})
  }
  while(s.tones.length&&t-s.tones[0].end>2.65)s.tones.shift()
  const held=s.tones.filter(q=>q.n>=3).slice(-3)
  if(held.length===3){
   const [x,y,z]=held,ratio=Math.max(x.hz,y.hz)/Math.min(x.hz,y.hz)
   if(t-z.end<.12&&ratio>1.17&&ratio<1.49&&Math.abs(x.hz/z.hz-1)<.059&&
     y.t-x.t>.24&&z.t-y.t>.24&&z.t-x.t<1.55)reason='pair'
  }
 }
 if(reason){s.until=t+.36;s.reason=reason}
 return t<s.until?s.reason:null
}
