from pathlib import Path
d=Path(__file__).parent
p=d.parent/'motion32'
s=(d/'motion.js').read_text()
s=s[:s.index(' const slide=')]+""" // One persistent indicator per group. CSS interpolates from the current position on reversal.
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
"""+s[s.index(" document.addEventListener('click'"):]
s=s.replace("  if(b.matches('[data-s]'))","  if(b.matches('[data-s]'))b.closest('.route')?.classList.remove('tilt')\n  if(b.matches('[data-s]'))")
s=s.replace("   const pop=", """   if(id==='vehicleSpeed'&&!reduce.matches&&el.offsetWidth){
    const old=prev;prev=v
    if(old.length===v.length){
     const box=el.getBoundingClientRect()
     const range=document.createRange()
     for(let i=0;i<v.length;i++){
      if(old[i]===v[i]||!/\\d/.test(v[i]))continue
      range.setStart(el.firstChild,i);range.setEnd(el.firstChild,i+1)
      const rect=range.getBoundingClientRect()
      for(const enter of [false,true]){
       const digit=document.createElement('span')
       digit.setAttribute('aria-hidden','true')
       digit.textContent=enter?v[i]:old[i]
       digit.style.cssText='position:absolute;background:var(--base);pointer-events:none;left:'+(rect.left-box.left)+'px;top:0'
       el.append(digit)
       const fx=anim(digit,enter?[{transform:'translateY(.48em) scale(.76)',opacity:0},{transform:'translateY(-.025em) scale(1.03)',opacity:1,offset:.6},{transform:'none',opacity:1}]:[{transform:'none',opacity:1},{transform:'translateY(-.48em)',opacity:0}],enter?460:155)
       if(fx)fx.onfinish=fx.oncancel=()=>digit.remove()
       else digit.remove()
      }
     }
     return
    }
   }
   const pop=""")
# Keep observed text nodes unmodified. Animate the clock's changing digit in a separate overlay.
s=s[:s.index("   if(id==='vehicleSpeed'")]+s[s.index("   const pop="):]
s=s.replace('   const pop=',"""   if(id==='driveSpeed'&&v==='0 km/h'){
    anim(el,[{transform:'translateY(.24em) scale(.92)'},{transform:'translateY(-.025em) scale(1.02)',offset:.6},{transform:'none'}],340)
    prev=v;return
   }
   const pop=""")
s=s.replace("||(id==='driveSpeed'&&v==='0 km/h')","")
s=s.replace(' const reveal=',""" // The time output remains a single readable string. Animate only the digits that changed.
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
 const reveal=""")
(p/'motion.js').write_text(s)
