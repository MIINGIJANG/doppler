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
     paths.push(path)
    }
  s.chirp={co,si,paths,fft:makeFFT(n),r:new Float64Array(n),v:new Float64Array(n),p:new Float64Array(2*stride),rows:[],tick:0}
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
 const row=rows.length===m?rows.shift():new Float32Array(2*stride)
 for(let sign=0;sign<2;sign++){
  const o=sign*stride
  let total=0
  for(let k=1;k<=24;k++)total+=p[o+k]
  for(let k=13;k<stride-12;k++){
   const x=o+k;total+=p[x+12]
   const peak=p[x-1]+p[x]+p[x+1]
   row[x]=Math.min(10,Math.max(-4,10*Math.log10(22*peak/Math.max(1e-21,3*(total-peak))+1e-12)))
   total-=p[x-12]
  }
 }
 rows.push(row)
 if(rows.length<m||++s.chirp.tick%3)return
 let best=-10
 for(const path of paths){
  let up=0,down=0,first=0,second=0
  for(let i=0;i<m;i++){
   const k=path[i],q=rows[i][k]
   if(k>=stride)down+=q;else up+=q
   if(i<12)first+=q;else second+=q
  }
  best=Math.max(best,(up+down-.38*Math.abs(up-down)-.3*Math.abs(first-second))/m)
 }
 return best
}
// Veto concentrated stationary or one-way tones. Fit only recent frames;
// a reversal or energy outside the dominant band releases the veto.
function narrow53(a,t){
 const p=a.P,lo=Math.max(2,Math.floor(240/a.bin)),hi=Math.min(p.length-2,Math.ceil(3800/a.bin))
 let total=0,k=lo
 for(let i=lo;i<=hi;i++){total+=p[i];if(p[i]>p[k])k=i}
 const core=p[k-1]+p[k]+p[k+1]
 const q=a.narrow53??=[]
 const f=(k+(p[k+1]-p[k-1])/Math.max(1e-22,core))*a.bin
 q.push({f,t,pure:total>1e-16&&core>.87*total})
 while(q.length&&q[0].t<t-1.25)q.shift()
 if(q.length<8)return false
 let count=0,low=Infinity,high=0,first,last
 for(const v of q)if(v.pure){
  count++;first??=v;last=v;low=Math.min(low,v.f);high=Math.max(high,v.f)
 }
 if(count<q.length*.78)return false
 const slope=(last.f-first.f)/(last.t-first.t)
 let near=0
 for(const v of q)if(v.pure&&Math.abs(v.f-first.f-slope*(v.t-first.t))<42)near++
 return high-low<58||near>=.9*count
}
