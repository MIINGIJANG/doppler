// Dechirp the microphones separately. Positive and negative bins capture
// rising and falling pitch respectively, without summing microphone phases.
function yelp53(a,s){
 const n=a.N*2,bin=a.sr/n,h=a.N/a.sr,m=24,stride=Math.ceil(1800/bin)+14
 if(!s.chirp){
  const co=new Float64Array(n),si=new Float64Array(n),paths=[]
  for(let i=0;i<n;i++){
   const w=Math.sin(Math.PI*i/n)**2,phi=-Math.PI*5450*((i-n/2)/a.sr)**2
   co[i]=w*Math.cos(phi);si[i]=w*Math.sin(phi)
  }
  for(let period=.248;period<.365;period+=.009)
   for(let scale=.88;scale<=1.155;scale+=.035)
    for(let j=0;j<24;j++){
     const path=new Uint16Array(m)
     for(let i=0;i<m;i++){
      const phase=(j/24+i*h/period)%1
      path[i]=(phase>=.5?stride:0)+Math.round(scale*(700+800*(1-Math.abs(2*phase-1)))/bin)
     }
     path.previous=paths.length-j+(j-Math.round(3*h/period*24)+24)%24
     paths.push(path)
    }
  s.chirp={prev:new Float32Array(paths.length),curr:new Float32Array(paths.length),noise:new Float64Array(2*stride),history:[],co,si,paths,fft:makeFFT(n),r:new Float64Array(n),v:new Float64Array(n),p:new Float64Array(2*stride),rows:[],tick:0}
 }
 const {co,si,paths,fft,r,v,p,rows}=s.chirp
 p.fill(0)
 for(const ch of a.bufL){
  for(let i=0;i<n;i++){const x=ch[i+n];r[i]=x*co[i];v[i]=x*si[i]}
  fft(r,v)
  for(let k=1;k<stride;k++){
   p[k]+=r[k]*r[k]+v[k]*v[k];p[k+stride]+=r[n-k]*r[n-k]+v[n-k]*v[n-k]
  }
 }
 const {noise,history}=s.chirp
 const power=history.length===m?history.shift():new Float32Array(2*stride)
 const row=rows.length===m?rows.shift():new Float32Array(2*stride)
 for(let sign=0;sign<2;sign++){
  const o=sign*stride
  let total=0
  for(let k=1;k<=24;k++)total+=p[o+k]
  for(let k=13;k<stride-12;k++){
   const x=o+k;total+=p[x+12]
   const peak=p[x-1]+p[x]+p[x+1]
   row[x]=Math.min(10,Math.max(-4,10*Math.log10(22*peak/Math.max(1e-21,3*(total-peak))+1e-12)))
   // Adapt slowly to each frequency's noise, without learning a loud outlier.
   const bg=noise[x]||peak
   const q=peak/Math.max(1e-20,bg,.06*(total-peak))
   noise[x]=bg+.026*(Math.min(peak,4*bg)-bg)
   power[x]=Math.min(9,q)-1
   total-=p[x-12]
  }
 }
 history.push(power);rows.push(row)
 if(rows.length<m||++s.chirp.tick%3)return
 let best=-10,extra=-10,id=0
 const {prev,curr}=s.chirp
 for(const path of paths){
  let u=0,d=0,f=0,b=0,up=0,down=0,first=0,second=0
  for(let i=0;i<m;i++){
   const k=path[i],q=rows[i][k]
   const v=history[i][k]
   if(k>=stride)d+=v;else u+=v
   if(i<12)f+=v;else b+=v
   if(k>=stride)down+=q;else up+=q
   if(i<12)first+=q;else second+=q
  }
  const score=(u+d-.24*Math.abs(u-d)-.24*Math.abs(f-b))/m
  curr[id++]=score
  extra=Math.max(extra,.65*score+.35*prev[path.previous])
  best=Math.max(best,(up+down-.38*Math.abs(up-down)-.3*Math.abs(first-second))/m)
 }
 s.chirp.prev=curr;s.chirp.curr=prev
 // Correlated copies of one noise channel lack the variance reduction of stereo.
 let aa=0,bb=0,ab=0
 const [l,rch]=a.bufL
 for(let i=n;i<2*n;i+=4){
  aa+=l[i]*l[i];bb+=rch[i]*rch[i];ab+=l[i]*rch[i]
 }
 s.extra=s.chirp.tick>30&&ab*ab<.92*aa*bb?extra:0
 return best
}
