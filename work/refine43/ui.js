 const motion43=matchMedia('(prefers-reduced-motion:reduce)')
 const drawer43=$('settings'),scroll43=drawer43.querySelector('.scroller')
 const shortcuts43=[...drawer43.querySelectorAll('.jump43 button')]
 const groups43=shortcuts43.map(b=>$(b.getAttribute('aria-controls')))
 function mark43(){
   const top=scroll43.getBoundingClientRect().top
   let active=0
   groups43.forEach((g,i)=>{if(g.getBoundingClientRect().top<=top+30)active=i})
   if(scroll43.scrollTop>1&&scroll43.scrollTop+scroll43.clientHeight>=scroll43.scrollHeight-2)active=2
   shortcuts43.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===active)))
 }
 shortcuts43.forEach((b,i)=>b.onclick=()=>{
   const g=groups43[i]
   scroll43.scrollBy({top:g.getBoundingClientRect().top-scroll43.getBoundingClientRect().top-12,behavior:motion43.matches?'instant':'smooth'})
   g.tabIndex=-1;g.focus({preventScroll:true})
 })
 scroll43.addEventListener('scroll',mark43,{passive:true})
 new MutationObserver(()=>{if(drawer43.open){scroll43.scrollTop=0;mark43()}}).observe(drawer43,{attributes:true,attributeFilter:['open']})
 function pop43(el,frames,ms){
   if(!motion43.matches&&el?.getClientRects().length)el.animate(frames,{duration:ms,easing:'cubic-bezier(.2,.8,.25,1)'})
 }
 new MutationObserver(()=>pop43($('roadName'),[{opacity:.35,transform:'translateY(3px)'},{opacity:1,transform:'none'}],220)).observe($('roadName'),{childList:true,subtree:true,characterData:true})
 new MutationObserver(()=>pop43($('driveView').hidden?$('audioView'):$('driveView'),[{opacity:.6},{opacity:1}],180)).observe($('driveView'),{attributes:true,attributeFilter:['hidden']})
 const stat43=$('liveScore')
 let previous43='',last43=-1000
 new MutationObserver(()=>{
  if(previous43===stat43.textContent)return
  previous43=stat43.textContent
  if(performance.now()-last43>650){
   pop43(stat43,[{opacity:.75,transform:'translateY(2px)'},{opacity:1,transform:'none'}],160)
   last43=performance.now()
  }
 }).observe(stat43,{childList:true,characterData:true,subtree:true})
