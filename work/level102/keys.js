;(()=>{
 // 숫자 0~9: 그래픽 단계. 글자를 쓰는 중이거나 창이 열려 있으면 듣지 않는다
 const view=document.getElementById('driveView'),note=document.getElementById('note102'),row=[...document.querySelectorAll('[data-level]')]
 let timer=0
 const say=n=>{
  for(const b of row)b.setAttribute('aria-pressed',String(+b.dataset.level===n))
  if(!note||clock102.hold)return
  const own=n&&globalThis.level102?.slots[n].length
  note.textContent=n===0?'LEVEL 0 · 처음 모습':own?'LEVEL '+n:'LEVEL '+n+' · 아직 비어 있어요'
  note.classList.add('on');clearTimeout(timer);timer=setTimeout(()=>note.classList.remove('on'),1600)
 }
 const go=n=>{if(!globalThis.level102)return;LEVEL=n;say(LEVEL)}
 document.addEventListener('keydown',e=>{
  const m=/^(?:Digit|Numpad)([0-9])$/.exec(e.code)
  if(!m||e.repeat||e.defaultPrevented||e.ctrlKey||e.altKey||e.metaKey||e.shiftKey||e.isComposing||e.target.isContentEditable||
     view.hidden||document.querySelector('dialog[open]')||e.target.closest?.('input,select,textarea,[role=textbox]'))return
  e.preventDefault();go(+m[1])
 })
 for(const b of row)b.onclick=()=>go(+b.dataset.level)
})()
