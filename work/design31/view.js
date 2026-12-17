;(()=>{
 const view=$('driveView'), viewer=view.parentElement, focus=$('focusView'), hud=view.querySelector('.focusStatus')
 const text=(el,value)=>{if(el.textContent!==value)el.textContent=value}
 const setText=()=>{
   text($('roadName'),$('quickLabel').textContent)
   if(!document.body.classList.contains('focusDrive'))return
   text($('focusSpeed'),$('driveSpeed').textContent)
   const data=document.querySelector('.card.live').dataset
   const alert=data.detected==='true'
   const dir=$('liveDir').textContent
   const note=data.held==='true'?'방향 보류':dir&&dir!=='–'?dir:'감지'
   text($('focusRead'),alert?'사이렌 · '+note:'시뮬레이션')
   hud.classList.toggle('alert',alert)
 }
 const watch=new MutationObserver(setText)
 for(const key of ['quickLabel','driveSpeed','liveDir','state'])watch.observe($(key),{childList:true,characterData:true,subtree:true})
 setText()
 $('roadPicker').onclick=()=>$('chooseScenario').click()
 const controls=[...view.querySelectorAll('[data-cam]')]
 function refresh(){requestAnimationFrame(()=>{V3.kick();globalThis.refreshDrive?.()})}
 for(const b of controls)b.onclick=()=>{
   view.dataset.camera=b.dataset.cam
   for(const btn of controls)btn.setAttribute('aria-pressed',String(b===btn))
   refresh()
 }
 function expand(v){
   document.body.classList.toggle('focusDrive',v)
   for(const el of document.querySelectorAll('.top,.side,#routes,#soundOptions,footer'))el.inert=v
   focus.setAttribute('aria-pressed',String(v))
   focus.title=v?'기본 크기로 돌아가기':'화면 확대'
   focus.setAttribute('aria-label',focus.title)
   setText();refresh()
 }
 focus.onclick=()=>expand(!document.body.classList.contains('focusDrive'))
 document.addEventListener('keydown',e=>{
   if(e.key==='Escape'&&document.body.classList.contains('focusDrive')&&!document.querySelector('dialog[open]')){
     expand(false);focus.focus({preventScroll:true})
   }
 })
 document.querySelector('[data-page=drive]').addEventListener('click',()=>{
   if(live||inputRequest){stopAll();mode='sim';show(null);$('msg').textContent='마이크 입력을 종료했습니다.'}
 })
})()
