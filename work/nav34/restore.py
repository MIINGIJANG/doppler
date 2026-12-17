from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('</style>\n</head>',(d/'nav.css').read_text()+'</style>\n</head>')
 sub('<section id="audioView"', '''<section id="navLive" aria-label="내비게이션 시뮬레이션"><button id="navExpand" data-open="phonePreview">내비게이션 <span>휴대폰으로 보기 ↗</span></button></section>
  <section id="audioView"''')
 sub("$('phoneDock').appendChild(ph);","$('navLive').appendChild(ph);")
 sub("     d.showModal()", """     if(d.id==='phonePreview')$('phoneDock').append(document.querySelector('#navLive .phone'))
     d.showModal()""")
 sub(" const phoneBtn=document.querySelector('[data-run]')",""" $('phonePreview').addEventListener('close',()=>{
    const phone=document.querySelector('#phoneDock .phone')
    if(phone)$('navLive').append(phone)
    globalThis.refreshDrive?.()
 })
 const phoneBtn=document.querySelector('[data-run]')""")
 sub("const $p = (id) => $(id), a = det ? ADV : null, who = WHO[VT];","const $p = (id) => $(id), a = live && det ? advise(r) : null;")
 sub("    if (show) { $p('phB1').textContent = who + ' 사이렌이 들려요'; $p('phB2').textContent = (ADV ? ADV.t2 : '방향을 살피는 중이에요') + (typeof lv !== 'undefined' && lv.gM && ducked ? ' · 음악 소리를 줄였어요' : ''); }","""    if (show) {
      const title='도플러 · 사이렌 감지'
      const description=nav.join(' · ')+(typeof lv!=='undefined'&&lv.gM&&ducked?' · 음악 음량 낮춤':'')
      if($p('phB1').textContent!==title)$p('phB1').textContent=title
      if($p('phB2').textContent!==description)$p('phB2').textContent=description
    }""")
 sub('class="ph-ban" id="phBan"','class="ph-ban" id="phBan" role="status"')
 sub('const show = live && det && t-phBanT<3.6;', 'const show = live && det && t-phBanT<3.6;')
 sub("const sc = document.querySelector('.scene'), r = sc.getBoundingClientRect()", "const sc = document.querySelector('.viewer'), r = sc.getBoundingClientRect()")
 return s
if __name__=='__main__':
 (d/'ready.html').write_text(apply((d/'previous.html').read_text()))
