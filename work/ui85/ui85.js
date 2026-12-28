;(()=>{
 const $=id=>document.getElementById(id),small=matchMedia('(max-width:559px),(max-width:719px) and (min-height:501px)'),still=matchMedia('(prefers-reduced-motion:reduce)'),ease='cubic-bezier(.22,1,.36,1)'
 // 아래에서 올라온 창은 손가락으로 끌어내려 닫는다. 손을 뗀 속도를 이어받고, 덜 끌었으면 제자리로 돌아온다
 for(const id of ['pickRoute','driveReport','inspector']){
  const d=$(id),top=d.querySelector('.dialogTop'),shut=HTMLDialogElement.prototype.close;let leaving=null,grab=null,y=0
  const at=v=>{y=v;d.style.transform=v?'translateY('+v+'px)':''}
  d.close=function(v){
   if(!d.open||leaving)return
   if(still.matches||!d.animate)return shut.call(d,v)
   d.dataset.leaving='1';const from=y,rest=small.matches?[{transform:'translateY('+from+'px)'},{transform:'translateY('+(d.offsetHeight+20)+'px)'}]:[{opacity:1,transform:'none'},{opacity:0,transform:'scale(.98)'}]
   leaving=d.animate(rest,{duration:small.matches?Math.max(130,220*(1-from/(d.offsetHeight||1))):130,easing:from?'ease-out':'cubic-bezier(.4,0,.7,.4)',fill:'forwards'})
   const end=()=>{const a=leaving;if(!a)return;leaving=null;delete d.dataset.leaving;shut.call(d,v);at(0);a.cancel()};leaving.onfinish=end;setTimeout(end,400)
  }
  d.addEventListener('cancel',e=>{if(!still.matches){e.preventDefault();d.close()}})
  top.addEventListener('pointerdown',e=>{if(!small.matches||leaving||e.target.closest('button')||e.button)return;top.setPointerCapture(e.pointerId);grab={y:e.clientY-y,log:[[e.timeStamp,e.clientY]]};d.getAnimations().forEach(a=>a.cancel())})
  top.addEventListener('pointermove',e=>{if(!grab)return;grab.log.push([e.timeStamp,e.clientY]);if(grab.log.length>6)grab.log.shift();const v=e.clientY-grab.y;at(v>0?v:-(-v*.55*300)/(300+.55*-v))})
  const drop=()=>{
   if(!grab)return;const [a,b]=[grab.log[0],grab.log.at(-1)],speed=b[0]>a[0]?(b[1]-a[1])/(b[0]-a[0])*1000:0;grab=null
   if(speed>-50&&y+speed/1000*.99/(1-.99)*2>d.offsetHeight*.42&&y>6)return d.close()
   const from=y;at(0);if(from&&!still.matches)d.animate([{transform:'translateY('+from+'px)'},{transform:'none'}],{duration:320,easing:ease})
  }
  top.addEventListener('pointerup',drop);top.addEventListener('pointercancel',drop)
 }
 // 리포트의 첫 줄: 가장 궁금한 답을 문장으로. 아래 칸에 적힌 값만 옮긴다
 const hero=document.createElement('section');hero.id='hero85';hero.innerHTML='<span>최초 감지</span><b></b><small></small>';$('reportSummary').after(hero)
 const tell=()=>{const a=$('firstAlert').textContent,b=$('firstDistance').textContent,ok=/\d/.test(a);hero.dataset.ok=String(ok);hero.children[1].textContent=ok?a+' 만에 알아챘어요':'사이렌을 알아채지 못했어요';hero.children[2].textContent=ok&&/\d/.test(b)?'긴급차량까지 '+b+' 남았을 때 · 설정 기준':'소리가 약하거나 짧으면 놓칠 수 있어요'}
 const watch=new MutationObserver(tell);for(const id of ['firstAlert','firstDistance'])watch.observe($(id),{childList:true,characterData:true,subtree:true});tell()
})()
