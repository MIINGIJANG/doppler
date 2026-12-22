// Whiten each spectral slice against neighbouring bins, limiting transient influence.
function sweepBank52(s,P,L,bin,dt){
 if(!s.bank){
  const bank=s.bank={long:[],short:[],ticks:0,slow:[],fast:[]}
  for(const rate of [-560,-490,-420,-350,-280,280,350,420,490,560]){
   bank.slow.push(Array.from({length:15},(_,j)=>Math.round(j*rate*dt*8/bin)))
  }
  for(const period of [.248,.266,.286,.308,.332,.358]){
   for(let k=0;k<16;k++){
    bank.fast.push(Array.from({length:22},(_,j)=>Math.round(800*(1-Math.abs(2*((j*dt/period+k/16)%1)-1))/bin)))
   }
  }
 }
 const b=s.bank
 function whiten(p,limit,width,r){
  const row=new Float32Array(limit)
  let total=0
  for(let j=0;j<2*width;j++)total+=p[j]
  for(let i=width;i<limit;i++){
   total+=p[i+width]
   const core=r===1?p[i-1]+p[i]+p[i+1]:p[i]
   const ratio=core*(2*width-2*r)/((2*r+1)*Math.max(1e-22,total-core))
   row[i]=Math.min(9,Math.max(-4,10*Math.log10(ratio+1e-12)))
   total-=p[i-width]
  }
  return row
 }
 b.short.push(whiten(P,49,6,0))
 if(b.short.length>22)b.short.shift()
 if(++b.ticks%2)return
 b.long.push(whiten(L,184,19,1))
 if(b.long.length>15)b.long.shift()
 if(b.long.length<15)return
 let slow=-100,fast=-100,flat=-100,up=-100,down=-100
 const step=bin/4
 for(const path of b.slow){
  const end=path[14]
  for(let k=Math.ceil(530/step)-Math.min(0,end);k<Math.floor(1830/step)-Math.max(0,end);k++){
   let a=0,c=0
   for(let j=0;j<7;j++)a+=b.long[j][k+path[j]]
   for(let j=7;j<15;j++)c+=b.long[j][k+path[j]]
   const score=(a+c)/15-.25*Math.abs(a/7-c/8)
   if(end>0)up=Math.max(up,score)
   else down=Math.max(down,score)
   if(score>slow)slow=score
  }
 }
 for(let k=Math.round(530/step);k<Math.round(1680/step);k++){
   let sum=0
   for(let j=0;j<15;j++)sum+=b.long[j][k]
   flat=Math.max(flat,sum/15)
 }
 for(const path of b.fast){
  for(let k=Math.round(550/bin);k<=Math.round(865/bin);k++){
   let a=0,c=0
   for(let j=0;j<11;j++)a+=b.short[j][k+path[j]]
   for(let j=11;j<22;j++)c+=b.short[j][k+path[j]]
   fast=Math.max(fast,(a+c)/22-.25*Math.abs(a-c)/11)
  }
 }
 // Require two sustained tones trading places, then a return to the first.
 const tones=b.tones??=[]
 let low=-10,index=0
 for(let k=Math.round(525/step);k<=Math.round(1050/step);k++){
  let v=0
  for(let j=8;j<15;j++)v+=b.long[j][k]
  if(v/7>low){low=v/7;index=k}
 }
 if(low>=3.65){
  const prev=tones.at(-1)
  if(prev&&Math.abs(index-prev.k)<=3&&b.ticks-prev.last<=8){
   prev.last=b.ticks;prev.n++;prev.k=prev.k*.75+index*.25
  }else tones.push({k:index,start:b.ticks,last:b.ticks,n:1})
 }
 while(tones.length&&b.ticks-tones[0].last>2.35/dt)tones.shift()
 const held=tones.filter(q=>q.n>=3).slice(-3)
 let pair=false
 if(held.length===3){
  const [x,y,z]=held,ratio=Math.max(x.k,y.k)/Math.min(x.k,y.k)
  pair=ratio>1.18&&ratio<1.44&&Math.abs(x.k/z.k-1)<.065&&
    (z.start-x.start)*dt<1.5&&(y.start-x.start)*dt>.26&&(z.start-y.start)*dt>.26&&b.ticks===z.last
 }
 // A coherent sweep must persist, with evidence against a stationary tone.
 const hist=b.hist??=[]
 hist.push([up,down,fast,flat])
 if(hist.length>Math.ceil(2.6/(2*dt)))hist.shift()
 let a=0,c=0,quick=0,opposite=false
 for(let i=hist.length-1;i>=0;i--){
  const [u,d,q,f]=hist[i]
  if(hist.length-i<=6){
   if(u>2.4&&u>f-.45)a++
   if(d>2.4&&d>f-.45)c++
   if(q>2.15&&q>f-.9)quick++
  }
  if(hist.length-i>6&&(up>down?d:u)>1.85)opposite=true
 }
 const moving=slow>2.65&&slow>flat-.35&&Math.max(a,c)>=3
 if(pair)return 'pair'
 if(quick>=2&&fast>2.55)return 'fast'
 if(moving&&(opposite||(slow>3.4&&slow>flat+.35)))return 'slow'
}
