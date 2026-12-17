;(()=>{
 const get=id=>document.getElementById(id)
 const keys={Space:'play',KeyR:'rewind',KeyM:'quietRun',KeyF:'focusView'}
 for(const [code,id] of Object.entries(keys)){
  const el=get(id), key=code==='Space'?'Space':code.slice(-1)
  el.setAttribute('aria-keyshortcuts',key)
  if(id==='rewind')el.title='처음으로 (R)'
 }
 let focusByTab=false
 document.addEventListener('pointerdown',()=>{focusByTab=false},true)
 document.addEventListener('keydown',e=>{
  if(e.key==='Tab')focusByTab=true
  if(e.defaultPrevented||e.ctrlKey||e.altKey||e.metaKey||e.shiftKey||e.isComposing||e.target.isContentEditable||
     get('driveView').hidden||document.querySelector('dialog[open]')||e.target.closest('input,select,textarea,[role=textbox]'))return
  if(e.code==='Space'&&e.target.closest('a,button,summary')&&focusByTab&&e.target!==get('play'))return
  const id=keys[e.code]
  if(!id)return
  e.preventDefault()
  if(!e.repeat)get(id).click()
 })
 const lights=[...document.querySelectorAll('[data-light]')]
 for(const b of lights)b.onclick=()=>{
  document.getElementById('driveView').dataset.light=b.dataset.light
  for(const o of lights)o.setAttribute('aria-pressed',String(o===b))
  globalThis.refreshDrive?.()
 }
})()
