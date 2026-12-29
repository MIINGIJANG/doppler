// ---- 개발판 105: 주행 환경음, 방해음, 앱 알림음 (work/sound105) ----
// 소리는 세 길로 들어간다. 바깥 소리는 창문 여섯 곳을 거치고(유리, 열린 창, 방향, 거리, 도플러), 실내 소리는 자리에서 두 마이크로
// 바로 가고, 달리는 소리(엔진, 도로, 바람)는 실내 소음의 질감이 된다. 모두 감지기가 듣는 신호에 더해진다.
// 아래 dB(A)는 견주기 위해 정한 값이며 이 음원들을 잰 값이 아니다. 바깥 소리는 7.5m에서의 값이고, 경적은 2m에서 110dB 이하라는 국내 기준 안에서 정했다. 실내 소음 합계만 CAVEMOVE 평균값을 그대로 따른다.
// kind: bed 달리는 소리, room 실내, road 길가에 서 있음, with 내 차와 함께 달림, pass 내 차를 앞질러 감. 지나가며 커지고 높이가 바뀌는 것은 모두 자리에서 계산한다
const SOUND105={
 engine:{kind:'bed',auto:1,name:'엔진'},road:{kind:'bed',auto:1,name:'도로'},wind:{kind:'bed',auto:1,name:'바람'},
 rain:{kind:'bed',auto:1,name:'비',db:62},tunnel:{kind:'bed',auto:1,name:'터널'},junction:{kind:'bed',auto:1,name:'교차로 신호 대기',db:55},
 traffic:{kind:'pass',auto:1,name:'버스·트럭'},window:{kind:'room',auto:1,name:'창문 모터',db:60,at:[.3,.8,.7]},blink:{kind:'room',auto:1,name:'방향지시등',db:57,at:[.8,.37,.8]},
 chat:{kind:'room',name:'동승자 대화',db:63,at:[.1,-.37,1.1],every:12.5},nav:{kind:'room',name:'내비게이션',db:64,at:[.9,0,.9],every:11,from:1},
 radio:{kind:'room',name:'라디오',db:61,at:[.6,.8,.5],also:[.6,-.8,.5],every:12},fan:{kind:'room',name:'송풍기',db:56,at:[.95,0,.95]},
 bump:{kind:'room',name:'방지턱',db:76,every:8,from:2},
 alarm:{kind:'road',name:'도난 경보',db:95,x:60,y:-7,every:10,len:9},reverse:{kind:'road',name:'후진 경고음',db:93,x:40,y:-7,every:9,len:8,from:1.5},
 garage:{kind:'road',name:'출차 경고음',db:90,x:40,y:-6.5,every:9,len:8,from:.7},bell:{kind:'road',name:'건널목 종',db:95,x:70,y:-8,every:11,len:10,from:.3},
 horn:{kind:'with',name:'승용차 경적',db:98,x:-10,y:3.5,a:0,every:6,from:.8},airhorn:{kind:'with',name:'트럭 에어혼',db:101,x:-16,y:-3.5,a:0,every:9,from:1.2},
 rev:{kind:'with',name:'오토바이 급가속',db:89,x:-5,y:-3.2,a:1.2,every:8,from:1},brake:{kind:'with',name:'브레이크',db:93,x:10,y:3.5,a:0,every:7,from:2.2},
 bike:{kind:'pass',name:'오토바이 추월',db:84,x:-45,y:2.6,v:11,every:10,len:8.5,from:.3},
}
const ALERT105={detect:78,near:76,passed:75,end:74,on:74}
// 4비트로 줄인 묶음에서 하나를 꺼내 ±1로 푼다. 쓸 때 한 번만 풀고 다시 쓴다
function bank105(raw,head){
 const T=[7,8,9,10,11,12,13,14,16,17,19,21,23,25,28,31,34,37,41,45,50,55,60,66,73,80,88,97,107,118,130,143,157,173,190,209,230,253,279,307,337,371,408,449,494,544,598,658,724,796,876,963,1060,1166,1282,1411,1552,1707,1878,2066,2272,2499,2749,3024,3327,3660,4026,4428,4871,5358,5894,6484,7132,7845,8630,9493,10442,11487,12635,13899,15289,16818,18500,20350,22385,24623,27086,29794,32767],J=[-1,-1,-1,-1,2,4,6,8],made={}
 return k=>{
  if(made[k])return made[k]
  const h=head[k];if(!h)return null
  const x=new Float32Array(h.n);let p=h.p||0,i=h.i||0
  for(let n=0;n<h.n;n++){const c=raw[h.at+(n>>1)]>>(n&1?4:0)&15,s=T[i];let q=s>>3;if(c&4)q+=s;if(c&2)q+=s>>1;if(c&1)q+=s>>2;p=c&8?p-q:p+q;p=p>32767?32767:p<-32768?-32768:p;i+=J[c&7];i=i<0?0:i>88?88:i;x[n]=p/32767}
  return made[k]={x,n:h.n,loop:h.loop,a:h.a}
 }
}
// L: simulate가 만든 주행, bank: 위 묶음, set: {소리 이름: 0~1.5}, wet(): 비가 오는지
function ambience105(L,bank,set={},{wet=()=>false,turn=()=>false}={}){ // 모두 0이면 개발판 104와 같은 신호가 나온다
 const {sr,K,NP,PAN,geomTrue:mics}=L,D=L.driveScene,db=x=>Math.pow(10,(x-120)/20),B=32,names=Object.keys(SOUND105)
 const lev=Object.fromEntries(names.map(k=>[k,{v:set[k]||0,to:set[k]||0}])),win=PAN.map(()=>new Float32Array(B)),cab=mics.map(()=>new Float32Array(B)),ear=[0,1].map(()=>new Float32Array(B)),bed=mics.map(()=>new Float32Array(B)),app=mics.map(()=>new Float32Array(B)),ref=new Float32Array(B)
 const phase={},alerts=[],motor=[]
 const clip=bank
 const get=(c,u)=>{ // u번째 표본(소수). 반복 소리는 돌려 읽고, 한 번짜리는 밖이면 조용하다
  if(c.loop){u%=c.n;if(u<0)u+=c.n}else if(u<0||u>=c.n-1)return 0
  const i=u|0,f=u-i,j=i+1<c.n?i+1:0;return c.x[i]*(1-f)+c.x[j]*f}
 // 실내의 한 자리에서 마이크와 운전자의 두 귀로: 곧은 길 하나와 가까운 벽 두 번 튄 길
 const EAR=[[0,.46,1.15],[0,.28,1.15]],ends=[...mics,...EAR],walls=[[2,1.32,.4],[1,.86,.55],[1,-.86,.55]]
 const ways=q=>ends.map(m=>{const one=(p,g)=>{const r=Math.hypot(m[0]-p[0],m[1]-p[1],m[2]-p[2]);return [Math.round(r/C_SOUND*sr),g/Math.max(r,.25)]},o=[one(q,1)];for(const [ax,at,g] of walls){const p=q.slice();p[ax]=2*at-p[ax];o.push(one(p,g))}return o})
 const routes={};for(const k of names){const s=SOUND105[k];if(s.kind!=='room')continue;routes[k]=k==='bump'?ends.map(()=>[[0,1]]):s.also?ends.map((_,e)=>[...ways(s.at)[e],...ways(s.also)[e]]):ways(s.at)}
 // 보이는 버스와 트럭이 내 옆을 지나는 때
 const passes=[];for(const q of [...(D.cars||[]).filter(c=>c.bus).map(c=>({k:'bus',at:t=>c.pos(t)})),...(D.truck?.l?[{k:'truck',at:t=>[D.myX(t)+D.truck.rel(t),D.truck.y,.8]}]:[])]){
  let was=null;for(let t=0;t<L.dur;t+=.1){const d=q.at(t)[0]-D.myX(t);if(was!=null&&was*d<=0){passes.push({...q,t});break}was=d}}
 const psi=D.psi||(()=>0),wide=D.yMe||(()=>0)
 // 바깥 소리 하나가 창문 p에 닿는 세기와 늦음
 const reach=(p,t,at)=>{
  const a=psi(t),c=Math.cos(a),s=Math.sin(a),w=PAN[p],P=[D.myX(t)+c*w.p[0]-s*w.p[1],wide(t)+s*w.p[0]+c*w.p[1],w.p[2]];let te=t,X=at(te),r=1
  for(let i=0;i<3;i++){r=Math.hypot(P[0]-X[0],P[1]-X[1],P[2]-X[2]);te=t-r/C_SOUND;X=at(te)}
  const u=((X[0]-P[0])*(c*w.n[0]-s*w.n[1])+(X[1]-P[1])*(s*w.n[0]+c*w.n[1])+(X[2]-P[2])*w.n[2])/r,inc=w.omni?1:.2+.8*Math.max(0,u)
  return [te,inc*7.5/Math.max(r,2)*Math.pow(10,-.005*r/20)]}
 const live=new Map() // 지금 울리는 바깥 소리마다 창문별 앞 칸의 값
 const out=(key,c,amp,at,start,i0,n)=>{
  let st=live.get(key);const t0=i0/sr,t1=(i0+n)/sr;if(!st||st.i!==i0)st={g:PAN.map((_,p)=>reach(p,t0,at))}
  const nx=PAN.map((_,p)=>reach(p,t1,at))
  for(let p=0;p<NP;p++){const [ta,ga]=st.g[p],[tb,gb]=nx[p],o=win[p];for(let j=0;j<n;j++){const f=j/n,te=ta+(tb-ta)*f;if(te<start)continue;o[j]+=amp*(ga+(gb-ga)*f)*get(c,(te-start)*sr)}}
  live.set(key,{i:i0+n,g:nx})}
 // 터널 안에서는 바깥 소리가 울린다. 차 소리에 쓰는 tunnelTail과 같은 값
 const echo=(D.tunnel||L.geo?.tunnel)?PAN.map((_,p)=>{const base=[[1116,1188,1277,1356],[1422,1491,1557,1617]][p%2].map(d=>Math.round(d*(1+.037*p)*sr/44100*2.2));return base.map(d=>({d,g:Math.pow(10,-3*d/sr/TUN.rt60),b:new Float32Array(d),i:0}))}):null
 const share={engine:0,road:0,wind:0};let any=false,rpm=null
 // 속도에서 엔진 회전수로: 자동변속기처럼 단마다 1150에서 2150까지 오르고, 거의 서면 공회전(740)
 const GEAR=[0,16,30,46,64,86,112,200],revs=v=>{let g=1;while(g<7&&v>GEAR[g])g++;const lo=GEAR[g-1],u=(v-lo)/(GEAR[g]-lo);return v<4?740:(g===1?1000:1250)+900*Math.min(1,u)*(g===7?.45:1)}
 const api={
  win,cab,ear,bed,app,ref,keep:1,get any(){return any},
  set(k,v){if(lev[k])lev[k].to=v},
  // 창문을 움직이기 시작한 때. 모터 소리는 창문이 움직이는 3초에 맞는다
  move(i,side){motor.push({i,side})},
  alert(k,i,g=1){if(bank(k))alerts.push({k,i,g})},
  // i0부터 n칸. c: 창문이 열린 정도, speed: 내 차 km/h, noise: 지금 실내 소음의 A특성 크기(dB)
  step(i0,n,c,speed,noise){
   for(const a of [...win,...cab,...ear,...bed,...app,ref])a.fill(0)
   const t=i0/sr,w=Math.max(c.aL,c.aR);any=false;let left=1
   for(const k of names){const q=lev[k],m=4*n/sr;q.v+=Math.max(-m,Math.min(m,q.to-q.v));if(q.v>0)any=true}
   api.keep=1;if(!any&&!alerts.length)return
   // 달리는 소리: 합계는 그대로 두고 몫만 나눈다. 끄면 그 몫은 원래의 합성 소음으로 돌아간다
   share.engine=Math.min(.6,Math.pow(10,(43+.18*speed-noise)/10));const rest=1-share.engine;share.road=rest*.62*Math.min(1,speed/50);share.wind=rest*Math.min(.36,.26*(speed/60)**2+.1*w*Math.min(1,speed/40))
   const want=revs(speed),stop=Math.max(0,Math.min(1,1-(speed-3)/6));rpm=rpm==null?want:rpm+(want-rpm)*Math.min(1,n/sr/.35)
   for(const [q,k] of [['engine','engine'],['idle','engine'],['road','road'],['wind','wind']]){
    const part=q==='idle'?stop:q==='engine'?1-stop:1,v=lev[k].v*Math.sqrt(part);if(!v)continue
    const z=clip(q),on=Math.min(1,lev[k].v*4),f=share[k]*on*part;left-=f;if(!f)continue
    const g=v*Math.sqrt(share[k])*db(noise)/z.a,rate=q==='idle'?1:k==='engine'?Math.max(.55,rpm/1850):k==='road'?.8+.2*speed/60:1
    let u=phase[q]??0;for(let j=0;j<n;j++){const m=get(z,u);for(let e=0;e<K;e++)bed[e][j]+=g*(.8*m+.6*get(z,u+z.n*(.31+.27*e)));u+=rate}phase[q]=u%z.n}
   for(const [k,g] of [['rain',wet()?db(SOUND105.rain.db+5*w):0],['tunnel',echo?db(noise-3):0],['junction',D.cross&&!D.over?db(SOUND105.junction.db+6*w)*Math.max(0,1-speed/30):0]]){
    const v=lev[k].v*g;if(!v)continue
    const z=clip(k);for(let j=0;j<n;j++){const u=i0+j,m=get(z,u);for(let e=0;e<K;e++)bed[e][j]+=v/z.a*(.8*m+.6*get(z,u+z.n*(.31+.27*e)))}}
   api.keep=Math.sqrt(Math.max(.05,left))
   const inside=(z,amp,start,route)=>{for(let e=0;e<ends.length;e++){const o=e<K?cab[e]:ear[e-K];for(const [d,g] of route[e])for(let j=0;j<n;j++)o[j]+=amp*g*get(z,i0+j-start-d)}}
   for(const k of names){
    const s=SOUND105[k],v=lev[k].v;if(!v||s.kind==='bed')continue
    if(k==='traffic'){for(const [m,q] of passes.entries()){const z=clip(q.k),u=Math.abs(t-q.t);if(u>6)continue;out('v'+m,z,v*Math.min(1,(6-u)/1.5)*db(q.k==='bus'?79:81)/z.a,q.at,q.t-7,i0,n)}continue}
    const z=clip(k);if(!z)continue
    if(k==='window'){for(const q of motor){const start=q.i-Math.round(.3*sr);if(i0+n>q.i&&i0<start+z.n+99){const at=q.side==='aR'?ways([.3,-.8,.7]):routes.window;inside(z,v*db(s.db)/z.a,start,at)}}continue}
    if(k==='fan'||k==='blink'&&turn()){inside(z,v*db(s.db)/z.a,0,routes[k]);continue}
    if(k==='blink')continue
    const u=t-(s.from||0),no=Math.floor(u/s.every);if(no<0)continue
    const start=(s.from||0)+no*s.every,long=s.len||z.n/sr;if(t-start>long+.6)continue
    if(s.kind==='room'){inside(z,v*db(s.db)/z.a,Math.round(start*sr),routes[k]);continue}
    const x0=D.myX(start),fade=s.len?Math.max(0,Math.min(1,(start+long-t)/.3,s.kind==='pass'?(t-start)/.6:1)):1
    const at=s.kind==='road'?()=>[x0+s.x,s.y,1]:s.kind==='with'?q=>{const e=Math.max(0,q-start);return [D.myX(q)+s.x+s.a*e*e,s.y,.8]}:q=>[D.myX(q)+s.x+s.v*(q-start),s.y,.8]
    out(k+no,z,v*fade*db(s.db)/z.a,at,start,i0,n)
   }
   if(echo)for(let p=0;p<NP;p++)for(let j=0;j<n;j++){const x=win[p][j];let y=0;for(const q of echo[p]){const o=q.b[q.i];q.b[q.i]=x+q.g*o;q.i=(q.i+1)%q.d;y+=o}win[p][j]=x+TUN.wet*.25*y}
   // 앱 알림음은 휴대폰 스피커에서 나와 제 마이크로 다시 들어간다. 무엇을 틀었는지 아는 소리라 음악처럼 기준 신호에 넣어 뺀다
   for(const q of alerts){const z=bank(q.k);if(i0+n<=q.i||i0>q.i+z.n+40)continue
    const g=q.g*db(ALERT105[q.k])/z.a;for(let j=0;j<n;j++){const u=i0+j-q.i;ref[j]+=g*get(z,u);for(let e=0;e<K;e++)app[e][j]+=g*(e?.45*get(z,u-7)+.2*get(z,u-19):.9*get(z,u-2)+.25*get(z,u-15))}}
  }}
 return api
}
