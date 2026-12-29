// ---- 개발판 105: 경고로 굳히기 전에 더 듣는다 (work/sound105/hear.js) ----
// 104까지는 짧은 증거 한 번(0.36초 유지)으로 바로 경고했다. 고양이, 아기 울음, 전기톱처럼 잠깐 미끄러지는 소리가 거기에 걸렸다.
// 이제 감지기가 이미 구해 둔 값(음 높이의 움직임, 배음, 낮은 소리, 기존 규칙의 증거)을 작은 학습 모델이 모아 보고, 잦아드는 차임과 1초에 두 번 도는 경보는 따로 막는다.
// 배운 자료와 정한 값은 learn.py와 METHODS.md에 있다. 정답 방향이나 장면 정보는 읽지 않는다.
// 가장 뚜렷한 음 f가 더 낮은 음의 배음인지. 목소리와 울음은 f의 1/2~1/9 간격으로 봉우리가 줄지어 서고 사이렌은 그 자리가 빈다 (dB)
function voice105(a,f){
 const P=a.PL,b=a.bin/4,lo=Math.round(260/b),hi=Math.round(3400/b),n=hi-lo,W=Math.min(22,lo-2),q=a.vq105??=new Float32Array(n)
 let s=0;for(let k=lo-W;k<lo+W;k++)s+=P[k]
 for(let i=0;i<n;i++){const k=i+lo;q[i]=Math.max(-4,Math.min(10,10*Math.log10((P[k-1]+P[k]+P[k+1])/3/(s/(2*W)+1e-30)+1e-9)));s+=P[k+W]-P[k-W]}
 let best=-9
 for(let m=2;m<=9;m++){
  const d=f/m;if(d<85)break
  let u=0,c=0;for(let k=1;k*d<Math.min(3300,f*2.6);k++){if(k%m===0)continue;const x=Math.round(k*d/b)-lo;if(x>1&&x<n-2){u+=Math.max(q[x-1],q[x],q[x+1]);c++}}
  if(c>=2)best=Math.max(best,u/c-1.2*Math.sqrt(3/c))
 }
 return best
}
// 최근 1.6초의 음 높이 자취. chime: 음마다 뚝뚝 잦아든다, alarm: 0.43~0.62초마다 되풀이된다, wait: 빠르게 도는데 주기를 아직 모른다
// 구급차 소리는 요울프가 0.4초 안쪽, 하이로가 1초 안팎, 웨일이 2초 이상이라 alarm 구간에 들지 않는다
function pattern105(hist,dt){
 const H=hist.slice(-Math.floor(1.6/dt)-1),N=H.length,f=H.map(h=>Math.log2(h.f||1)),falls=[]
 for(let j=0;j<N;){
  if(!H[j].tonal){j++;continue}
  let k=j;while(k+1<N&&H[k+1].tonal&&Math.abs(f[k+1]-f[j])<.03)k++
  const n=k-j+1;if(n*dt>.2){const c=(n-1)/2;let u=0,v=0,w=0,q=0;for(let i=0;i<n;i++)q+=H[j+i].L/n;for(let i=0;i<n;i++){const x=(i-c)*dt,y=H[j+i].L-q;u+=x*y;v+=x*x;w+=y*y}falls.push({b:u/v,fit:u*u/(v*w+1e-9),drop:-u/v*(n-1)*dt})}
  j=k+1
 }
 // 울림이 출렁이는 사이렌은 빼려고, 음마다 곧게 4dB 넘게 잦아드는 것만 차임으로 본다
 if(falls.length>1&&falls.every(q=>q.b<-11&&q.fit>.8&&q.drop>4)&&falls.reduce((a,q)=>a+q.b,0)/falls.length<-16)return 'chime'
 const ton=f.filter((_,i)=>H[i].tonal),count=ton.length
 if(count*dt<.41||count<.7*Math.min(N,.7/dt))return null
 const mid=ton.slice().sort((a,b)=>a-b)[count>>1],ok=f.map((v,i)=>H[i].tonal&&Math.abs(v-mid)<.9)
 let m=0,c=0;f.forEach((v,i)=>{if(ok[i]){m+=v;c++}});m/=c
 let e=0;const y=f.map((v,i)=>ok[i]?v-m:0);for(const v of y)e+=v*v;e/=c
 if(e<=.004)return null
 const like=(from,to,need)=>{let best=-1;for(let l=Math.floor(from/dt);l<=Math.floor(to/dt);l++){let u=0,o=0;for(let i=l;i<N;i++)if(ok[i]&&ok[i-l]){u+=y[i]*y[i-l];o++}if(o*dt>=need)best=Math.max(best,u/o/e)}return best}
 const quick=like(.24,.38,.28),slow=like(.43,.62,.39)
 if(slow>.75&&slow>quick+.25)return 'alarm'
 const step=[];for(let i=1;i<N;i++)if(H[i].tonal&&H[i-1].tonal)step.push(Math.abs(f[i]-f[i-1]))
 const last=step.slice(-50).sort((a,b)=>a-b)
 return last[last.length>>1]>.018&&quick<.5&&count*dt<1.1?'wait':null
}
// 이 칸에서 들은 것을 숫자 28개로 적는다. 음 높이가 어떻게 움직였는지, 배음과 낮은 소리가 어떤지, 기존 규칙이 무엇을 보았는지
function look105(a,h,q,dt){
 const H=a.hist,N=H.length,now=H[N-1],s=a.ridges,P=a.PL,b=a.bin/4,c=(x,m)=>Math.max(-m,Math.min(m,x)),x=h.x??=new Float32Array(28),lg=z=>Math.log2(z.f||1),dB=v=>10*Math.log10(v+1e-20)
 const back=T=>{const z=H[N-1-Math.round(T/dt)];return z&&z.tonal&&now.tonal?Math.min(1.5,Math.abs(lg(now)-lg(z))):0},prev=H[N-2],df=prev&&prev.tonal&&now.tonal?c((lg(now)-lg(prev))/dt,6)/3:0
 const slow=(k,v,T)=>{const m=h.m??=[];if(!(k in m))m[k]=v;const d=v-m[k];m[k]+=d*(1-Math.exp(-dt/T));return c(d/10,3)}
 const band=(f0,f1)=>{let u=0;const e=Math.min(P.length-1,f1/b|0);for(let k=f0/b|0;k<=e;k++)u+=P[k];return u},at=f=>{const k=Math.round(f/b);let u=0;if(k>2&&k<P.length-3)for(let i=k-2;i<=k+2;i++)u=Math.max(u,P[i]);return u}
 x[0]=now.tonal?1:0;x[1]=Math.min(30,now.tonDb)/15;x[2]=now.tonal?lg(now)-10:0;x[3]=q.acoustic;x[4]=q.hilo;x[5]=q.glide||0;x[6]=c(q.span-1,2);x[7]=q.frac||0;x[8]=Math.min(1,q.cont*10)
 x[9]=q.veto?1:0;x[10]=s.hit;x[11]=s.pair;x[12]=Math.min(2,s.yelp);x[13]=h.v/4;x[14]=Math.min(2,h.run);x[15]=df;x[16]=Math.abs(df);x[17]=slow(0,now.L,1);x[18]=back(.25);x[19]=back(.5);x[20]=back(1)
 const mid=band(300,4000),p=at(now.f);h.mute=!(mid>1e-12)
 x[21]=slow(1,dB(band(110,350)),6);x[22]=slow(2,dB(band(450,1700)),6);x[23]=slow(3,dB(band(2000,5000)),6)
 x[24]=now.tonal?c(dB(at(now.f*2))-dB(p),40)/20:0;x[25]=now.tonal?c(dB(at(now.f*3))-dB(p),40)/20:0;x[26]=now.tonal?c(dB(at(now.f/2))-dB(p),40)/20:0;x[27]=c(dB(p)-dB(mid),30)/10
 for(let i=0;i<28;i++)if(!(Math.abs(x[i])<9))x[i]=0
 return x
}
// 작은 학습 모델: 위 숫자를 0.15초, 0.6초, 2초로 매끈하게 한 84개를 받아 사이렌다움 하나를 낸다. 값은 learn.py가 net.bin에 적는다
const NET105=(()=>{
 const w=new Float32Array(Uint8Array.from(atob('__NET__'),c=>c.charCodeAt(0)).buffer),n=84,H=(w.length-2*n-2)/(n+2);let o=0
 const take=k=>w.subarray(o,o+=k)
 return {n,H,mean:take(n),dev:take(n),A:take(n*H),a:take(H),B:take(H),b:take(1)[0],over:take(1)[0]}
})()
function siren105(h,dt){
 const {n,H,mean,dev,A,a,B,b}=NET105,m=h.s??=new Float32Array(n),x=h.x;let z=b
 for(let k=0;k<3;k++){const g=1-Math.exp(-dt/[.15,.6,2][k]);for(let i=0;i<28;i++)m[k*28+i]+=g*(x[i]-m[k*28+i])}
 for(let j=0;j<H;j++){let u=a[j];for(let i=0;i<n;i++)u+=Math.max(-5,Math.min(5,(m[i]-mean[i])/dev[i]))*A[i*H+j];z+=Math.tanh(u)*B[j]}
 return z
}
// 경고해도 되는지. 모델이 사이렌답다고 하고, 차임이나 도난 경보의 되풀이가 아닐 때만
function confirm105(a,t,q){
 const h=a.ear105??={v:0,run:0,gap:9,f:0,no:-1,look:-9,n:0},dt=a.hop/a.sr,now=a.hist.at(-1)
 if(now.tonal&&h.n%4===0)h.v+=(Math.max(-1,Math.min(8,voice105(a,now.f)))-h.v)*.18;else h.v*=.997
 h.n++
 // 음 높이가 매끄럽게 이어진 시간
 if(now.tonal){h.run=h.f&&h.gap<=3&&Math.abs(Math.log(now.f/h.f))<.05*(h.gap+1)?h.run+(h.gap+1)*dt:0;h.f=now.f;h.gap=0}else h.gap++
 look105(a,h,q,dt)
 // 신호가 끊긴 완전한 고요는 배운 적이 없다. 판단하지 않고, 소리가 돌아오면 처음부터 다시 듣는다
 if(h.mute){h.n=0;h.look=-9;h.s=h.m=null;h.z=-9;return false}
 h.z=siren105(h,dt);a.log105?.push(...h.x,h.z)
 if(a.detected||q.veto||h.n*dt<.5||h.z<NET105.over-2)return false
 if(h.n-h.look>=4){h.look=h.n;h.is=pattern105(a.hist,dt);if(h.is==='chime'||h.is==='alarm')h.no=t+2}
 return h.z>=NET105.over&&!h.is&&t>=h.no
}
