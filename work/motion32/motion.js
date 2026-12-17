;(()=>{
 const reduce=matchMedia('(prefers-reduced-motion: reduce)')
 const ease='cubic-bezier(.22,1,.36,1)'
 const anim=(el,frames,ms=300,opts={})=>{
   if(!el||reduce.matches||!el.animate)return
   try{return el.animate(frames,{duration:ms,easing:ease,...opts})}catch{}
 }
 const byId=id=>document.getElementById(id)
 // The time output remains a single readable string. Animate only the digits that changed.
 const clock=byId('runClock')
 let lastTime=clock.textContent
 new MutationObserver(()=>{
  const value=clock.textContent,old=lastTime
  lastTime=value
  if(reduce.matches||!clock.offsetWidth||!value.includes(' / ')||old.length!==value.length||!clock.firstChild||clock.firstChild.nodeType!==3)return
  const range=document.createRange(),base=clock.parentElement.getBoundingClientRect()
  for(let i=value.indexOf(' ')-1,delay=0;i>=0;i--){
   if(value[i]===old[i]||!/[0-9]/.test(value[i]))continue
   range.setStart(clock.firstChild,i);range.setEnd(clock.firstChild,i+1)
   const r=range.getBoundingClientRect()
   const mask=document.createElement('span')
   mask.className='clockDigit';mask.setAttribute('aria-hidden','true')
   mask.style.cssText='left:'+(r.x-base.x)+'px;top:'+(r.y-base.y)+'px;width:'+r.width+'px;height:'+r.height+'px'
   clock.parentElement.append(mask)
   for(const incoming of [false,true]){
    const digit=document.createElement('span')
    digit.textContent=incoming?value[i]:old[i]
    mask.append(digit)
    const fx=anim(digit,incoming?[{transform:'translateY(.52em) scale(.72)',opacity:0,filter:'blur(1px)'},{transform:'translateY(-.02em) scale(1.03)',opacity:1,filter:'none',offset:.62},{transform:'none',opacity:1}]:[{transform:'none',opacity:1},{transform:'translateY(-.52em)',opacity:0}],incoming?500:155,{delay,fill:'both'})
    if(incoming){if(fx)fx.onfinish=fx.oncancel=()=>mask.remove();else mask.remove()}
   }
   delay+=40
  }
 }).observe(clock,{childList:true,characterData:true,subtree:true})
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
 // One persistent indicator per group. CSS interpolates from the current position on reversal.
 const slide=(parent,active)=>{
  const indicator=document.createElement('i')
  indicator.className='slideRail'
  indicator.setAttribute('aria-hidden','true')
  parent.append(indicator)
  const place=()=>{
    const b=parent.querySelector(active)
    if(!b||!b.offsetWidth)return
    indicator.style.transform='translateX('+b.offsetLeft+'px)'
    indicator.style.width=b.offsetWidth+'px'
    indicator.hidden=false
  }
  const resize=new ResizeObserver(place)
  resize.observe(parent)
  for(const b of parent.querySelectorAll('button'))resize.observe(b)
  new MutationObserver(place).observe(parent,{attributes:true,subtree:true,attributeFilter:['aria-current','aria-pressed']})
  place()
  requestAnimationFrame(()=>indicator.classList.add('ready'))
 }
 slide(document.querySelector('nav'),'[aria-current]')
 slide(document.querySelector('.cameraBar'),'[aria-pressed=true]')
 for(const tab of document.querySelectorAll('[data-page]')){
  tab.addEventListener('click',()=>{
   const audio=tab.dataset.page==='audio'
   const view=byId(audio?'audioView':'driveView')
   anim(view,[{opacity:.84},{opacity:1}],190)
   reveal(byId(audio?'soundOptions':'routes'))
  })
 }
 document.addEventListener('click',e=>{
  const b=e.target.closest('button')
  if(!b||reduce.matches)return
  if(b.matches('[data-s]'))b.closest('.route')?.classList.remove('tilt')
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
   if(id==='driveSpeed'&&v==='0 km/h'){
    anim(el,[{transform:'translateY(.24em) scale(.92)'},{transform:'translateY(-.025em) scale(1.02)',offset:.6},{transform:'none'}],340)
    prev=v;return
   }
   const pop=prev==='–'||id.startsWith('vehicle')||id==='tone'
   prev=v
   if(pop&&v!=='–')anim(el,[{scale:'.96'},{scale:'1.045',offset:.45},{scale:'1'}],290)
  }).observe(el,{childList:true,characterData:true,subtree:true})
 }
})()
