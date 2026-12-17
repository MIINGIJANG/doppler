// The simulation clock and estimator remain the only sources of live readings.
;(()=>{
 const panel=document.querySelector('.card.live')
 const queryAll=(q)=>[...document.querySelectorAll(q)]
 const put=(e,txt)=>{if(e.textContent!==txt)e.textContent=txt}
 const monitor=(node,fn)=>new MutationObserver(fn).observe(node,{childList:true,subtree:true,characterData:true})
 const setScores=()=>{
   const label=$('sSide').textContent
   put($('liveDir'),label==='–'||!label?'–':label)
   const radar=panel.querySelector('.radar')
   const name='사이렌 방향 '+(label==='–'?'대기 중':label)
   if(radar.getAttribute('aria-label')!==name)radar.setAttribute('aria-label',name)
   put($('liveScore'),$('sScore').textContent)
 }
 for(const k of ['sSide','sScore'])monitor($(k),setScores)
 let feedbackTimer
 monitor($('msg'),()=>{
  const s=$('msg').textContent.trim(),el=$('msgPanel')
  clearTimeout(feedbackTimer)
  put(el,s);el.classList.toggle('shown',!!s)
  feedbackTimer=setTimeout(()=>el.classList.remove('shown'),3600)
 })
 const syncConfig=()=>{
  const type=({amb:'구급차',fire:'소방차',police:'경찰차'})[V3.vt]||'구급차'
  const tone=({wail:'웨일',yelp:'옐프',hilo:'하이로'})[opt.siren]
  put($('vehicleTxt'),type)
  put($('rangeLabel'),type+' 거리')
  put($('vehicleSpeed'),opt.ev+' km/h')
  put($('tone'),tone)
  put($('sirenInfo'),({wail:'웨일은 음높이가 길게 오르내립니다.',yelp:'옐프는 음높이가 빠르게 오르내립니다.',hilo:'하이로는 두 음을 번갈아 냅니다.'})[opt.siren])
  put($('placeNow'),place==='fb'?'마이크가 차량 앞뒤 방향으로 놓입니다.':'마이크가 차량 좌우 방향으로 놓입니다.')
  const sel=document.querySelector('[data-s][aria-pressed=true]')
  if(sel)put($('quickLabel'),scenario==='over'?'고가도로':sel.closest('.route').querySelector('h3').textContent+' '+sel.textContent)
  const text=$('laneTxt').textContent.replace(/구급차|소방차|경찰차/g,type)
  put($('laneTxt'),text)
  const tunnel=document.querySelector('[data-env="tunnel"]')
  const locked=/^cross|^over/.test(scenario)
  tunnel.disabled=locked
  tunnel.title=locked?'직선 도로에서 사용 가능':''
  const slow=['pass','passR','approach'].includes(scenario)&&opt.ev<70
  $('play').title=slow?'뒤에서 접근할 때는 긴급차량 속도를 80 km/h 이상으로 선택하세요.':''
  if(slow&&!liveRun&&!livePaused)$('msg').textContent=$('play').title

  $('play').dataset.speedError=String(slow)
  $('sirenInfo').textContent=slow?$('play').title:$('sirenInfo').textContent
  $('sirenInfo').classList.toggle('invalid',slow)
 }
 for(const b of queryAll('[data-vt],[data-s],[data-o],[data-p]'))b.addEventListener('click',syncConfig)
 for(const pic of queryAll('.preview'))pic.onclick=()=>{
   const route=pic.parentElement
   if(!route.querySelector('[aria-pressed=true]'))route.querySelector('[data-s=oncoming], [data-s=pass], [data-s=crossL], [data-s=over]').click()
 }
 const pick=$('pickRoute'),board=document.querySelector('.routeBoard')
 $('chooseScenario').onclick=()=>{$('routePlace').append(board);pick.showModal()}
 pick.addEventListener('close',()=>$('routes').insertBefore(board,$('laneTxt')))
 board.addEventListener('click',e=>{if(pick.open&&e.target.closest('[data-s]'))pick.close()})
 const q=$('quietRun')
 q.onclick=()=>{
   const on=q.getAttribute('aria-pressed')!=='true'
   q.setAttribute('aria-pressed',String(on))
   q.title=on?'음소거 해제':'음소거'
   if(globalThis.driveOutput)globalThis.driveOutput.gain.setTargetAtTime(on?0:1,actx.currentTime,.02)
 }
 for(const b of queryAll('[data-open]')){
   const d=$(b.dataset.open)
   b.setAttribute('aria-controls',d.id)
   b.setAttribute('aria-haspopup','dialog')
   b.onclick=()=>{
     d.showModal()
     if(d.id==='phonePreview')globalThis.refreshDrive?.()
     if(d.id==='settings')d.querySelector('.scroller').scrollTop=0
   }
 }
 for(const d of queryAll('dialog')){
   d.querySelectorAll('[data-close]').forEach(x=>x.onclick=()=>d.close())
   d.addEventListener('click',e=>{
    const r=d.getBoundingClientRect()
    if(e.target===d&&(e.clientX<r.left||e.clientX>=r.right||e.clientY<r.top||e.clientY>=r.bottom))d.close()
   })
 }
 $('play').addEventListener('click',e=>{
   if($('play').dataset.speedError==='true'&&!raf&&!liveRun){
      e.preventDefault();e.stopImmediatePropagation()
      if($('phonePreview').open)$('phonePreview').close()
      $('settings').showModal()
      document.querySelector('[data-o="ev:80"]').focus()
      $('sirenInfo').scrollIntoView({block:'center'})
   }
 },true)
 const phoneBtn=document.querySelector('[data-run]')
 const mirrorPlay=()=>{phoneBtn.disabled=$('play').disabled;put(phoneBtn,$('play').textContent)}
 monitor($('play'),mirrorPlay)
 phoneBtn.onclick=()=>$('play').click()
 document.querySelector('[data-restart]').onclick=()=>$('rewind').click()
 const tabs=queryAll('[data-page]')
 for(const tab of tabs)tab.onclick=()=>{
  const audio=tab.dataset.page==='audio'
  for(const other of tabs)if(other===tab)other.setAttribute('aria-current','page');else other.removeAttribute('aria-current')
  $('driveView').hidden=audio;$('routes').hidden=audio;$('audioView').hidden=!audio;$('soundOptions').hidden=!audio
  if(audio)draw(results,results.at(-1)?.t||0,0)
  else {V3.kick();globalThis.refreshDrive?.()}
 }
 setScores();syncConfig();mirrorPlay();driveStatus('대기')
})()
