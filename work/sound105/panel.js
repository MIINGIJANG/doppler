// ---- 개발판 105: 환경 설정의 소리 칸 (work/sound105/panel.js) ----
;(()=>{
 const box=$('sound43'),S=sound105.S,groups=[['달리는 소리',k=>SOUND105[k].auto],['차 안 소리',k=>!SOUND105[k].auto&&SOUND105[k].kind==='room'],['사이렌과 헷갈리는 소리',k=>!SOUND105[k].auto&&SOUND105[k].kind!=='room']]
 const tell=k=>{const run=liveRun||livePaused;if(run)for(const x of k?[k]:sound105.names)run.sound?.(x)}
 const row=(k,name,on,flip)=>{
  const d=document.createElement('div');d.className='row105'
  const b=document.createElement('button'),t=document.createElement('span'),w=document.createElement('i'),r=document.createElement('input'),o=document.createElement('output')
  t.textContent=name;w.className='switch';b.append(t,w);r.type='range';r.min=0;r.max=150;r.step=5;r.setAttribute('aria-label',name+' 음량')
  const paint=()=>{b.setAttribute('aria-pressed',String(on()));r.value=Math.round(sound105.vol(k)*100);o.textContent=r.value+'%';r.style.setProperty('--at105',r.value/1.5+'%');d.classList.toggle('off105',!on())}
  b.onclick=()=>{flip();sound105.save();paint();count();tell(k)}
  r.oninput=()=>{S.vol[k]=r.value/100;sound105.save();paint();tell(k)}
  d.append(b,r,o);paint();return d}
 const marks=[],count=()=>{for(const f of marks)f()}
 const list=$('list105')
 for(const [title,pick] of groups){
  const ks=sound105.names.filter(pick),q=document.createElement('details'),s=document.createElement('summary'),n=document.createElement('small');s.append(title,n);q.append(s,...ks.map(k=>row(k,SOUND105[k].name,()=>sound105.isOn(k),()=>{S.on[k]=!sound105.isOn(k)})))
  marks.push(()=>{const c=ks.filter(sound105.isOn).length;n.textContent=!S.auto&&SOUND105[ks[0]].auto?'꺼짐':c?c+'개 켬':'모두 끔'});list.append(q)}
 list.append(row('alert','앱 알림음',()=>!!S.alert,()=>{S.alert=S.alert?0:1}));count()
 for(const b of box.querySelectorAll('[data-pick105]')){
  const [k,v]=b.dataset.pick105.split(':'),paint=()=>box.querySelectorAll(`[data-pick105^="${k}:"]`).forEach(x=>x.setAttribute('aria-pressed',String(+x.dataset.pick105.split(':')[1]===S[k])))
  b.onclick=()=>{S[k]=+v;sound105.save();paint();if(k==='auto'){count();tell()}};paint()}
 // 오탐지 시험
 const go=$('trial105'),out=$('found105');let busy=null
 go.onclick=async()=>{
  if(busy){busy.stop=true;return}
  const me=busy={stop:false};go.textContent='그만하기';out.replaceChildren();const head=document.createElement('p');head.textContent='준비하고 있어요';out.append(head)
  let bad=0,all=0
  try{for await(const r of sound105.trial(place,opt,{aL:lv.aL,aR:lv.aR},()=>me.stop)){
   const p=document.createElement('p'),a=document.createElement('span'),b=document.createElement('b');a.textContent=r.name;b.textContent=r.hit==null?'울리지 않음':r.hit.toFixed(1)+'초에 잘못 울림';if(r.hit!=null)p.className='bad105';p.append(a,b);out.append(p);all++;if(r.hit!=null)bad++
   head.textContent=r.done<1?`시험 중 ${Math.round(r.done*100)}%`:`${all}가지 중 ${bad}가지에서 잘못 울렸어요`}
   if(me.stop)head.textContent=`멈췄어요 · ${all}가지 중 ${bad}가지에서 잘못 울림`;else if(!all)head.textContent='소리 자료를 아직 받지 못했어요'
  }catch(e){console.error(e);head.textContent='시험을 끝내지 못했어요'}
  busy=null;go.textContent='시험하기'}
})()
