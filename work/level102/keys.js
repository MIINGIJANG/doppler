;(()=>{
 // 숫자 0~9: 그래픽 단계. 글자를 쓰는 중이거나 창이 열려 있으면 듣지 않는다
 const view=document.getElementById('driveView'),note=document.getElementById('note102'),row=[...document.querySelectorAll('[data-level]')]
 const names=['처음 모습','그림자','햇빛과 그늘','도로와 차 재질','반사','공기와 빛줄기','하늘과 구름','거리의 디테일','렌즈 효과','색감과 마무리']
 let timer=0,late=false,tied=false
 const say=n=>{
  for(const b of row)b.setAttribute('aria-pressed',String(+b.dataset.level===n))
  if(!note||clock102.hold)return
  // 처음 켤 때는 준비가 끝날 때까지 알림을 띄워 두고, 화면이 바뀌면 단계 이름을 알려 준다
  late=!!globalThis.level102?.waiting;note.textContent='LEVEL '+n+(late?' · 준비하고 있어요':' · '+names[n])
  note.classList.add('on');clearTimeout(timer);if(!late)timer=setTimeout(()=>note.classList.remove('on'),1600)
 }
 const go=n=>{const steps=globalThis.level102;if(!steps)return;if(!tied){tied=true;steps.watch(()=>{if(late&&!steps.waiting)say(LEVEL)})}LEVEL=n;say(LEVEL)}
 document.addEventListener('keydown',e=>{
  const m=/^(?:Digit|Numpad)([0-9])$/.exec(e.code)
  if(!m||e.repeat||e.defaultPrevented||e.ctrlKey||e.altKey||e.metaKey||e.shiftKey||e.isComposing||e.target.isContentEditable||
     view.hidden||document.querySelector('dialog[open]')||e.target.closest?.('input,select,textarea,[role=textbox]'))return
  e.preventDefault();go(+m[1])
 })
 for(const b of row)b.onclick=()=>go(+b.dataset.level)
})()
