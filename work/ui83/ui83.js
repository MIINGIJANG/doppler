;(()=>{
 // 장면을 화면 끝까지 채우는 배치. 주행 화면일 때만 켠다
 const $=id=>document.getElementById(id),root=document.documentElement,view=$('driveView'),card=document.querySelector('.card.live'),put=(o,k,v)=>{if(o[k]!==v)o[k]=v}
 const small=matchMedia('(max-width:559px),(max-width:719px) and (min-height:501px)'),wide=matchMedia('(min-width:1031px)'),flat=matchMedia('(max-height:500px) and (min-width:560px) and (max-width:1030px) and (orientation:landscape)')
 const px=(k,v)=>{v=Math.round(v)+'px';if(root.style.getPropertyValue(k)!==v)root.style.setProperty(k,v)}
 function place(){
  const on=!view.hidden&&!document.body.classList.contains('focusDrive')&&(small.matches?'phone':wide.matches?'wide':flat.matches?'flat':'')
  if(on)put(root.dataset,'im',on);else delete root.dataset.im
  if(on==='phone'){const bar=[...document.querySelectorAll('.viewer .lvbar,.viewer .replayBar')].find(e=>e.offsetHeight);if(bar)px('--dock83',Math.max(64,innerHeight-bar.getBoundingClientRect().top));if(card.offsetHeight)px('--card83',card.offsetHeight)}
 }
 const past=()=>{const v=root.dataset.im&&scrollY>view.offsetHeight-130;if(v)put(root.dataset,'past','1');else delete root.dataset.past}
 new MutationObserver(()=>{place();past()}).observe(document.body,{attributes:true,attributeFilter:['class']})
 new MutationObserver(()=>{place();past()}).observe(view,{attributes:true,attributeFilter:['hidden']})
 const size=new ResizeObserver(place);for(const e of [card,...document.querySelectorAll('.viewer .lvbar,.viewer .replayBar')])size.observe(e)
 addEventListener('resize',place);addEventListener('scroll',past,{passive:true});place();past()
 // 결과 카드와 재생 막대가 덮은 만큼 장면을 올려, 내 차가 남은 자리의 아래쪽에 오게 한다
 const lift=globalThis.sceneLift76,shift=globalThis.sceneShift77
 globalThis.sceneLift76=()=>{
  if(root.dataset.im==='phone')return Math.round((parseFloat(root.style.getPropertyValue('--card83'))+parseFloat(root.style.getPropertyValue('--dock83'))+22)*.54)
  return lift()
 }
 globalThis.sceneShift83=()=>{const k=root.dataset.im;return k==='wide'?150:k==='flat'?Math.round(card.offsetWidth*.42):null}
 // 기다릴 때 보여 줄 한 줄: 고른 상황의 설명
 const plan=document.createElement('p');plan.id='plan83';$('signalReadout').after(plan)
 // 재생 막대에 남기는 경고 구간. 카드에 표시된 상태와 진행률만 읽는다
 const bar=$('routeProgress'),marks=document.createElement('span');marks.id='marks83';marks.setAttribute('aria-hidden','true');bar.after(marks)
 let spans=[],at=0,seconds=0
 const clock=()=>{const m=/\/\s*(\d+):(\d+)/.exec($('runClock').textContent);return m?m[1]*60+ +m[2]:0}
 function track(){
  const v=bar.max?bar.value/bar.max:0,hot=card.dataset.detected==='true';if(clock())seconds=clock()
  if(v<at-.02){spans=[];marks.replaceChildren()}
  if(hot&&v>0&&v>=at){let s=spans.at(-1);if(!s||at-s.to>.004){s={from:Math.min(at||v,v),to:v,e:document.createElement('i')};spans.push(s);marks.append(s.e)}s.to=v;s.e.style.left=s.from*100+'%';s.e.style.width=Math.max(0,s.to-s.from)*100+'%'}
  at=v
 }
 new MutationObserver(track).observe(bar,{attributes:true,attributeFilter:['value']})
 // 끝난 뒤에는 무엇을 알렸는지 정리하고, 다음에 할 일을 단추에 적는다
 const play=$('play'),sub=$('sub'),state=$('state')
 // 제목은 따로 둔다. 감지 문장(say75)을 여기서 바꾸면 매 순간 쓰는 쪽과 번갈아 고쳐 써서 글자가 깜빡이다 사라진다
 const over=document.createElement('p');over.id='done83';over.textContent='주행을 마쳤어요';$('say75').after(over)
 function paint(){
  const done=sub.textContent==='주행 완료',idle=state.textContent==='대기 중'
  put(card.dataset,'idle',String(idle));put(card.dataset,'done',String(done))
  if(idle){
   const total=Math.round(spans.reduce((s,q)=>s+q.to-q.from,0)*seconds)
   put(plan,'textContent',done?(total?'주행하는 동안 사이렌을 '+spans.length+'번, 모두 '+total+'초 알렸어요':'사이렌을 알린 구간이 없어요'):($('laneTxt').textContent.split(' · ')[1]??$('laneTxt').textContent))
  }
  if(play.textContent==='주행 시작'&&done)play.textContent='다시 주행'
  else if(play.textContent==='다시 주행'&&!done)play.textContent='주행 시작'
 }
 const watch=new MutationObserver(paint);for(const e of [sub,state,play,$('laneTxt')])watch.observe(e,{childList:true,characterData:true,subtree:true})
 paint()
})()
