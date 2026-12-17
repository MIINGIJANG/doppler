;(()=>{
 const liveCard=document.querySelector('.card.live'),stats=$('detailsLive')
 for(const el of [$('dirNote'),...liveCard.querySelectorAll('.stats')])stats.append(el)
 const crumb=$('liveDir'),score=$('liveScore'),msg=$('msgPanel')
 const sync=()=>{
  const label=$('sSide').textContent
  crumb.textContent=(label==='–'||!label)?'방향 대기':label
  score.textContent=$('sScore').textContent
  msg.textContent=$('msg').textContent
 }
 for(const key of ['sSide','sScore','msg'])new MutationObserver(sync).observe($(key),{childList:true,characterData:true,subtree:true})
 sync()
 const lanes=document.querySelectorAll('[data-s]')
 function syncScenario(){
  for(const q of document.querySelectorAll('[data-preset]'))q.setAttribute('aria-pressed',String(q.dataset.preset===scenario))
 }
 for(const q of document.querySelectorAll('[data-preset]'))q.onclick=()=>{
  if(q.dataset.preset===scenario)return
  if(livePaused) $('rewind').click()
  document.querySelector('[data-s="'+q.dataset.preset+'"]')?.click()
  syncScenario()
 }
 for(const b of lanes)b.addEventListener('click',syncScenario)
 syncScenario()
 $('quietRun').onclick=()=>{
   const on=$('quietRun').getAttribute('aria-pressed')!=='true'
   $('quietRun').setAttribute('aria-pressed',String(on))
   $('quietRun').textContent=on?'출력 음소거':'소리 출력'
   if(globalThis.driveOutput)globalThis.driveOutput.gain.setTargetAtTime(on?0:1,actx.currentTime,.02)
 }
})()
