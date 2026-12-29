// ---- 개발판 105: 주행 소리 켜고 끄기, 앱 알림음, 오탐지 시험 (work/sound105/play.js) ----
const sound105=(()=>{
 const SIZE=__SIZE__,HEAD=__HEAD__,KEY='sound105',S={auto:1,alert:1,ear:1,on:{},vol:{}},names=Object.keys(SOUND105)
 const pack=()=>data105()
 try{const q=JSON.parse(localStorage.getItem(KEY)||'{}');for(const k of ['auto','alert','ear'])if(k in q)S[k]=q[k]?1:0
  for(const k of [...names,'alert']){if(k!=='alert'&&q.on&&k in q.on)S.on[k]=!!q.on[k];if(q.vol&&Number.isFinite(q.vol[k]))S.vol[k]=Math.max(0,Math.min(1.5,q.vol[k]))}}catch{}
 const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch{}}
 let bank=null,job=null
 // 소리 묶음은 화면이 먼저 뜬 뒤에 온다. 못 받으면 환경음 없이 104처럼 달린다
 const unzip=async s=>{const t=atob(s),b=new Uint8Array(t.length);for(let i=0;i<b.length;i++)b[i]=t.charCodeAt(i)
  try{const raw=new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer());if(raw.length===SIZE)return raw}catch{}
  return globalThis.unzip104(s,SIZE)}
 const load=()=>job??=Promise.resolve().then(pack).then(unzip).then(raw=>bank=bank105(raw,HEAD)).catch(e=>{console.warn('소리 묶음을 열지 못했어요',e);return null})
 const isOn=k=>S.on[k]??!!SOUND105[k].auto,vol=k=>S.vol[k]??1,level=k=>isOn(k)&&(S.auto||!SOUND105[k].auto)?vol(k):0
 // 알림음은 화면에 보여 준 판단만 따라 울린다. 정답이나 장면 정보는 읽지 않는다
 const cues=()=>{const q={begun:false,was:false,near:false,past:false,t:-9};return (r,t)=>{
  const say=k=>{q.t=t;return S.alert&&vol('alert')?k:null}
  if(!q.begun){q.begun=true;return say('on')}
  if(!r)return null
  if(r.detected&&!q.was){q.was=true;q.near=q.past=false;return say('detect')}
  if(!r.detected){if(!q.was)return null;q.was=false;return say('end')}
  if(t-q.t<2)return null
  if(!q.near&&!q.past&&r.motion==='approach'){q.near=true;return say('near')}
  if(!q.past&&(r.motion==='pass'||q.near&&r.motion==='recede')){q.past=true;return say('passed')}
  return null}}
 // 사이렌 없는 같은 도로에서 소리를 하나씩 틀고 감지기가 잘못 울리는지 본다. 감지기가 듣는 신호를 그대로 만든다
 async function* trial(place,opt,win,stop=()=>false){
  const rest=()=>new Promise(z=>setTimeout(z)),b=await load();if(!b)return
  const it=simulateSteps('noise',22050,place,{...opt,music:true,live:true,tunnel:false,truck:false,wall:false,seed:105});let q,then=performance.now()
  do{q=it.next();if(performance.now()-then>18){await rest();if(stop())return;then=performance.now()}}while(!q.done)
  const L=q.value,sr=L.sr,n=Math.min(L.n,Math.round(10.5*sr)),list=[null,...names.filter(k=>!SOUND105[k].auto),'alert']
  for(const [at,k] of list.entries()){
   const amb=ambience105(L,b,{...Object.fromEntries(names.filter(x=>SOUND105[x].auto).map(x=>[x,level(x)])),...(k&&k!=='alert'?{[k]:vol(k)||1}:{})});amb.music=false
   if(k==='alert')Object.keys(ALERT105).forEach((x,i)=>amb.alert(x,Math.round((.6+1.9*i)*sr)))
   const M=liveMix(L,liveCtl({...win,gS:0,gT:1,gM:0}),amb),nl=M.MIC.map(()=>nlmsLive(256,.3,sr)),C=M.MIC.map(()=>new Float32Array(n)),A=new SirenAnalyzer(sr,L.geom),N=A.N,a=new Float32Array(N),c=new Float32Array(N)
   let hit=null,fs=0;then=performance.now()
   for(let e=0;e<n&&hit==null;){const s=e;e=Math.min(n,e+2205);M.render(e);nl.forEach((f,i)=>f(M.MIC[i],M.RP,s,e,C[i]))
    for(;fs+N<=e;fs+=A.hop){a.set(C[0].subarray(fs,fs+N));c.set(C[1].subarray(fs,fs+N));const t=(fs+N/2)/sr,r=A.frame(a,c,null,L.yawAt?L.yawAt(t):null,L.spdAt?L.spdAt(t):null);if(r.detected){hit=(fs+N)/sr;break}}
    if(performance.now()-then>18){await rest();if(stop())return;then=performance.now()}}
   yield {name:!k?'소리 추가 없음':k==='alert'?'앱 알림음':SOUND105[k].name,hit,done:(at+1)/list.length}
  }}
 return {S,save,load,names,isOn,vol,level,cues,trial,get bank(){return bank},get gain(){return vol('alert')},
  start(L,music){if(!bank)return null;const a=ambience105(L,bank,Object.fromEntries(names.map(k=>[k,level(k)])),{wet:()=>$('driveView').dataset.weather==='rain',turn:()=>!!review?.turn});a.music=music;return a}}
})()
