;(()=>{
 const toggle=document.getElementById('themeSwitch')
 function theme(dark){
  document.documentElement.dataset.appearance=dark?'dark':'light'
  toggle.setAttribute('aria-pressed',String(dark))
  toggle.title=dark?'밝은 화면으로 전환':'어두운 화면으로 전환'
 }
 let choice
 try{choice=localStorage.getItem('doppler-appearance')}catch{}
 theme(choice==='dark')
 toggle.onclick=()=>{
   theme(toggle.getAttribute('aria-pressed')!=='true')
   try{localStorage.setItem('doppler-appearance',document.documentElement.dataset.appearance)}catch{}
   if(!document.getElementById('audioView').hidden)draw(results,results.at(-1)?.t||0,0)
   else globalThis.refreshDrive?.()
 }
 for(const header of document.querySelectorAll('.preview')){
  const title=header.querySelector('h3')
  header.tabIndex=0;header.setAttribute('role','button')
  header.setAttribute('aria-label',title.textContent+' 시나리오 선택')
  header.onkeydown=e=>{
   if(e.key==='Enter'||e.code==='Space'){e.preventDefault();e.stopPropagation();if(!e.repeat)header.click()}
  }
 }
})()
