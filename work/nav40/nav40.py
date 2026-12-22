from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('</head>','<style>\n'+(d/'style.css').read_text()+'</style>\n</head>')
 sub('const lane=5.25+s*5','const lane=5.25-s*5')
 sub('      if(cr&&Math.abs(x-XI)<=10)continue','      if(cr&&Math.abs(x-XI)<9.325)continue')
 sub('    const route = (x0, x1, hw, fs) => '+s.split('    const route = (x0, x1, hw, fs) => ')[1].split('    if (ov)')[0],(d/'path.js').read_text())
 sub('const {G,t,mx,rx,speed}=frame','const {G,t,mx,rx,speed,remaining}=frame')
 sub('const goal=live?G.myX(endT):null','const goal=live&&Number.isFinite(remaining)?mx+remaining:live?mx:null')
 sub("const next=atLight?'중앙사거리 정지선'","const next=atLight?'교차로 · 2차로 직진'")
 sub("wait?['신호 대기','중앙사거리 직진']","wait?['신호 대기','교차로 · 2차로']")
 sub("'정지선까지 '+distance(meters)","'정차까지 '+distance(meters)")
 sub("put('phT1',nav[0])","""PH.turn.classList.toggle('nearJunction',!!atLight&&rx<=115)
    PH.turn.querySelector('.ph-lanes').setAttribute('aria-label',wait?'2차로 신호 대기':'현재 2차로 직진')
    put('phT1',nav[0])""")
 sub("put('phB2',a.t2)","""if(phDet&&PH.ban.classList.contains('on')&&$p('phB2').textContent!==a.t2&&!review?.active&&!matchMedia('(prefers-reduced-motion: reduce)').matches)
        $p('phB2').animate([{opacity:.72,transform:'translateY(2px)'},{opacity:1,transform:'none'}],{duration:170,easing:'ease-out'})
      put('phB2',a.t2)""")
 sub('    PH.ban.classList.toggle(\'on\',!!a)',"""    PH.ban.classList.toggle('on',!!a)
    PH.ban.setAttribute('aria-hidden',String(!a))""")
 sub('P(XI - 9, RD.yR - 1.25)','P(XI - 9, RD.yR - 1.1)')
 a=s.index("    put('tripTitle',atLight?")
 b=s.index("    $p('tripFill')",a)
 s=s[:a]+"""    const countdown=(sec>=60?Math.floor(sec/60)+'분 ':'')+sec%60+'초'
    put('tripTitle',!live?'모의 주행':!sec?'주행 완료':atLight?countdown+' 남음':countdown+' 후 도착')
    put('tripTime',!live?'중앙대로 · 2차로':atLight?(wait?'교차로 정차 중':'교차로 정차 예정'):!sec?'목적지 도착':upcoming?'한빛광장 · '+distance(meters):'한빛광장 방면')
"""+s[b:]
 sub('h<340?.68:h<450?.69:.705','h<340?.675:h<450?.69:.705')
 return s
if __name__=='__main__':(d/'ready.html').write_text(apply((d/'before.html').read_text()))
