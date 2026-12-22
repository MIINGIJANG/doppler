// Store the displayed estimates. Never run audio analysis on slowed-down material.
const review=(()=>{
 const report=$('driveReport'),open=$('openReport'),bar=document.querySelector('.replayBar'),regular=document.querySelector('.lvbar')
 const seek=$('reviewSeek'),toggle=$('reviewPlay')
 let frames=[],owner=null,complete=false,first=null,active=false,t=0,speed=.5,task=0,then=0,turn=0
 const last=()=>frames.at(-1)?.t||0
 const secs=n=>n.toFixed(1)+'초'
 const put=(id,v)=>$(id).textContent=v
 const setTurn=v=>{
  turn=v
  document.querySelectorAll('[data-indicate]').forEach(el=>el.setAttribute('aria-pressed',String(+el.dataset.indicate===v)))
 }
 for(const el of document.querySelectorAll('[data-indicate]'))el.onclick=()=>{
   if(active)return
   setTurn(+el.dataset.indicate===turn?0:+el.dataset.indicate)
   globalThis.refreshDrive?.()
 }
 function pause(){
   cancelAnimationFrame(task);task=0;toggle.textContent='재생'
 }
 function leave(restore=true){
  pause()
  if(!active)return
  active=false;bar.hidden=true;regular.hidden=false
  document.body.classList.remove('reviewing')
  document.querySelectorAll('[data-lv],[data-indicate]').forEach(el=>el.inert=false)
  if(restore&&frames.length){
   const f=frames.at(-1)
   show(f.r,true,f.t)
   if(complete)driveStatus('완료',1)
  }
 }
 function reset(){
   leave(false)
   if(report.open)report.close()
   frames=[];first=null;owner=null;complete=false;open.hidden=true
 }
 function record(L,r,time){
   if(owner!==L){reset();owner=L}
   const prev=frames.at(-1)
   const since=r?.detected?(prev?.since??time):null
   const f={t:time,r,since,turn,siren:lv.gS,duck:!!(lv.gM&&ducked)}
   frames.push(f)
   if(time>.1)open.hidden=false
   if(r?.detected&&!first)first=f
 }
 function summarize(){
   if(!owner||frames.length<2||!last())return
   let detected=0,shown=0,hits=0,hold=0
   const end=last(),runs=[]
   const geo=owner.geo
   for(let i=0;i<frames.length-1;i++){
     const {r,t}=frames[i],dt=frames[i+1].t-t
     if(!r?.detected||dt<=0)continue
     detected+=dt
     const known=!!geo?.pos&&r.displayDir!=null&&!r.limited
     if(known){
       const ref=simTruth(geo,t)
       const actual=(Math.round(ref.th*4/Math.PI)%8+8)%8
       shown+=dt
       if(actual===r.displayDir)hits+=dt
     }else hold+=dt
     const prior=runs.at(-1)
     if(prior&&prior.known===known&&prior.end===t)prior.end=frames[i+1].t
     else runs.push({start:t,end:frames[i+1].t,known})
   }
   put('reportSummary',$('quickLabel').textContent+' · '+$('vehicleTxt').textContent+' · '+(complete?'주행 완료':'일시정지 시점까지'))
   put('firstAlert',first?secs(first.t):'미감지')
   put('firstDistance',first&&geo?.pos?Math.round(simTruth(geo,first.t).r)+' m':'–')
   put('alertTime',secs(detected))
   put('hitRate',shown>0?Math.round(100*hits/shown)+'%':'산출 불가')
   put('reportEnd',secs(end))
   put('rateNote',shown>0?'방향 표시 '+secs(shown)+' 중 '+secs(hits)+' 일치 · 확인 중 또는 보류 '+secs(hold):first?'방향을 확인 중이거나 보류한 구간만 있어 일치율을 계산하지 않았습니다.':'이 구간에 기록된 감지가 없습니다.')
   const strip=$('bands');strip.replaceChildren()
   for(const run of runs){
     const x=document.createElement('i')
     x.style.left=100*run.start/end+'%';x.style.width=100*(run.end-run.start)/end+'%'
     if(run.known)x.className='known'
     strip.append(x)
   }
   $('viewFirst').hidden=!first
   if(!report.open)report.showModal()
 }
 function at(time){
   let lo=0,hi=frames.length
   while(lo<hi){const m=(lo+hi)>>1;if(frames[m].t<=time)lo=m+1;else hi=m}
   return frames[Math.max(0,lo-1)]
 }
 function paint(value){
   t=Math.max(0,Math.min(last(),value))
   const f=at(t)
   seek.value=t
   put('reviewClock',t.toFixed(1)+' / '+last().toFixed(1)+'초')
   show(f?.t<=t?f.r:null,true,t)
 }
 function step(now){
   if(!active)return
   paint(t+Math.max(0,now-then)*speed/1000)
   then=now
   if(t>=last())pause();else task=requestAnimationFrame(step)
 }
 function play(){
   if(task){pause();return}
   if(t>=last())paint(0)
   toggle.textContent='일시정지';then=performance.now();task=requestAnimationFrame(step)
 }
 function start(offset){
   report.close()
   if($('driveView').hidden)document.querySelector('[data-page=drive]').click()
   active=true;bar.hidden=false;regular.hidden=true
   document.body.classList.add('reviewing')
   document.querySelectorAll('[data-lv],[data-indicate]').forEach(el=>el.inert=true)
   seek.max=last();paint(offset);play()
   toggle.focus({preventScroll:true})
   if(!document.body.classList.contains('focusDrive'))$('driveView').parentElement.scrollIntoView({block:'nearest'})
 }
 open.onclick=()=>{
   if(liveRun){liveRun.pause();$('msg').textContent=''}
   summarize()
 }
 $('viewStart').onclick=()=>start(0)
 $('viewFirst').onclick=()=>start(Math.max(0,first.t-1.5))
 $('reviewExit').onclick=()=>leave()
 $('reportAgain').onclick=()=>{pause();summarize()}
 toggle.onclick=play
 seek.oninput=()=>{pause();paint(+seek.value)}
 for(const el of document.querySelectorAll('[data-rate]'))el.onclick=()=>{
   speed=+el.dataset.rate
   document.querySelectorAll('[data-rate]').forEach(b=>b.setAttribute('aria-pressed',String(b===el)))
 }
 document.addEventListener('keydown',e=>{
   if(!active||document.querySelector('dialog[open]')||e.metaKey||e.ctrlKey||e.altKey)return
   if(e.code==='Space'&&!e.target.closest('button,input')){e.preventDefault();e.stopImmediatePropagation();if(!e.repeat)play()}
   if(e.code==='Escape'){e.preventDefault();e.stopImmediatePropagation();leave()}
 },true)
 document.addEventListener('click',e=>{
  if(!active)return
  if(e.target.closest('[data-page],[data-vt],[data-open=settings],[data-s],[data-run],#play'))leave()
  if(e.target.closest('[data-open=phonePreview]'))pause()
 },true)
 return {reset,record,get active(){return active},get frame(){return active?at(t):null},get turn(){return active?at(t)?.turn:turn},
  end(){complete=true;if(!document.querySelector('dialog[open]')&&!$('driveView').hidden)summarize()},
  get frozen(){return active||complete}}
})()
