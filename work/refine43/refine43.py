from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('</head>','<style>\n'+(d/'ui.css').read_text()+'</style>\n</head>')
 sub(' <section class="vehicleInner">',' <section class="vehicleInner" id="inside43">')
 sub(' <section class="vehicleOuter">',' <section class="vehicleOuter" id="emergency43">')
 a=s.index('<div class="scroller">',s.index('<dialog class="drawer" id="settings"'))
 s=s[:a]+"""<div class="jump43" role="group" aria-label="설정 바로가기"><button aria-controls="inside43">차량 내부</button><button aria-controls="emergency43">긴급차량</button><button aria-controls="road43">도로 환경</button></div>"""+s[a:].replace('<section><h3>','<section id="road43"><h3>',1)
 sub('주행 조건을 바꾸면 처음부터 시작합니다.','조건 변경 시 주행이 초기화됩니다.')
 sub('최초 감지 거리<strong','감지 거리<strong')
 sub("const strip=$('bands');strip.replaceChildren()", """const strip=$('bands');strip.replaceChildren()
   if(first&&end>0){
     const marker=document.createElement('b')
     marker.style.left=Math.min(99.5,100*first.t/end)+'%'
     marker.title='최초 감지 '+secs(first.t)
     strip.append(marker)
   }""")
 sub("if(!report.open)report.showModal()", """if(!report.open)report.showModal()
   report.querySelector('.scroller').scrollTop=0""")
 sub("const view=$('driveView'), viewer=view.parentElement", (d/'ui.js').read_text()+"\n const view=$('driveView'), viewer=view.parentElement")
 sub('x.onclick=()=>d.close()', 'x.onclick=()=>close43(d)')
 sub("e.clientY>=r.bottom))d.close()", "e.clientY>=r.bottom))close43(d)")
 sub("for(const d of queryAll('dialog')){","""function close43(d){
   if(d.id!=='settings'||matchMedia('(prefers-reduced-motion:reduce)').matches)return d.close()
   if(d.dataset.leaving)return
   d.dataset.leaving='1'
   const anim=d.animate([{transform:'none'},{transform:'translateX(100%)'}],{duration:165,easing:'ease-in'})
   anim.onfinish=anim.oncancel=()=>{delete d.dataset.leaving;if(d.open)d.close()}
 }
 $('settings').addEventListener('cancel',e=>{e.preventDefault();close43($('settings'))})
 for(const d of queryAll('dialog')){""")
 return s
if __name__=='__main__':(d/'ready.html').write_text(apply((d/'before.html').read_text()))
