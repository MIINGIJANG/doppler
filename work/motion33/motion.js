;(()=>{
 const reduce=matchMedia('(prefers-reduced-motion: reduce)')
 const ease='cubic-bezier(.22,1,.36,1)'
 const anim=(el,frames,ms=300,opts={})=>{
   if(!el||reduce.matches||!el.animate)return
   try{return el.animate(frames,{duration:ms,easing:ease,...opts})}catch{}
 }
 const byId=id=>document.getElementById(id)
 const reveal=el=>anim(el,[{opacity:.4,transform:'translateY(5px)',filter:'blur(2px)'},{opacity:1,transform:'none',filter:'none'}],280)
 for(const card of document.querySelectorAll('.route')){
  card.addEventListener('pointermove',e=>{
   if(e.pointerType!=='mouse'||reduce.matches)return
   const r=card.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height
   for(const [k,v] of Object.entries({px:x*100+'%',py:y*100+'%',rx:(.5-y)*7+'deg',ry:(x-.5)*8+'deg'}))card.style.setProperty('--'+k,v)
   card.classList.add('tilt')
  })
  for(const ev of ['pointerleave','pointercancel','blur'])card.addEventListener(ev,()=>card.classList.remove('tilt'))
 }
 const slide=(parent,active,pseudo)=>{
  let moving
  parent.addEventListener('click',e=>{
   const b=e.target.closest('button'),old=parent.querySelector(active)
   if(reduce.matches||!old||!b||b===old||b.disabled||b.id==='chooseScenario')return
   const before=old.getBoundingClientRect()
   requestAnimationFrame(()=>{
    if(!b.matches(active))return
    const after=b.getBoundingClientRect()
    moving?.cancel()
    moving=anim(b,[{transform:'translateX('+(before.left-after.left+(before.width-after.width)/2)+'px) scaleX('+before.width/after.width+')'},{transform:'none'}],330,{pseudoElement:pseudo})
    if(b.dataset.page){
      const audio=b.dataset.page==='audio'
      reveal(byId(audio?'audioView':'driveView'));reveal(byId(audio?'soundOptions':'routes'))
    }
   })
  },true)
 }
 slide(document.querySelector('nav'),'[aria-current]','::after')
 slide(document.querySelector('.cameraBar'),'[aria-pressed=true]','::before')
 document.addEventListener('click',e=>{
  const b=e.target.closest('button')
  if(!b||reduce.matches)return
  if(b.matches('[data-s]')){reveal(byId('laneTxt'));reveal(byId('roadName'))}
  if(b.matches('[data-s],.seg button'))anim(b,[{scale:'.94'},{scale:'1.025',offset:.56},{scale:'1'}],260)
  if(b.id==='rewind')anim(b.querySelector('svg'),[{transform:'rotate(0)'},{transform:'rotate(-360deg)'}],400)
  if(b.id==='focusView')anim(byId('driveView'),[{opacity:.83},{opacity:1}],230)
 })
 for(const id of ['driveRange','driveSpeed','liveScore','liveDir','vehicleSpeed','vehicleTxt','tone']){
  const el=byId(id)
  let prev=el.textContent
  new MutationObserver(()=>{
   const v=el.textContent
   if(v===prev)return
   const pop=prev==='–'||id.startsWith('vehicle')||id==='tone'||(id==='driveSpeed'&&v==='0 km/h')
   prev=v
   if(pop&&v!=='–')anim(el,[{scale:'.96'},{scale:'1.045',offset:.45},{scale:'1'}],290)
  }).observe(el,{childList:true,characterData:true,subtree:true})
 }
})()
