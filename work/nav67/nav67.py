from pathlib import Path
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a[:48]
  s=s.replace(a,b)
 sub(s[s.index('    const next=slowing?'):s.index('    const put=(id,s)',s.index('    const next=slowing?'))],"""    const road=G||frame.exit?.g
    const beneath=road?.over&&rx!=null&&Math.abs(rx)<=6
    const tunnel=navTunnel67(road)
    const nav=wait?['신호 대기','교차로 · 2차로']:
      beneath?['직진','고가 아래 통과 중']:
      atLight?[distance(Math.max(1,Math.ceil(remaining))),slowing?'정지선까지 · 감속 중':'교차로 정지선까지']:
      upcoming&&road?.over?[distance(Math.max(1,rx-6)),'고가 아래 직진']:
      frame.exit&&road?.cross&&!road.over&&rx>-12?['직진','녹색 신호 · 교차로 통과']:
      upcoming&&road?.cross?[distance(Math.max(1,rx)),'교차로 직진']:
      ['직진',tunnel?'터널 · 2차로':'2차로 유지']
""")
 sub(s[s.index("    put('tripTitle'"):s.index("    put('phSpd'")],"""    put('tripTitle',live?(sec?countdown+' 남음':'주행 완료'):'모의 주행')
    put('tripTime',wait?'신호 대기 중':live?(atLight?'정차까지 ':'남은 거리 ')+distance(meters):frame.exit?'일반 주행 복귀 중':'2차로 직진')
    $p('tripFill').style.transform='scaleX('+(live&&endT>0?Math.max(0,Math.min(1,t/endT)):0)+')'
""")
 c=next(l for l in s.splitlines() if 'const covered=!!(G?G.tunnel' in l)
 sub(c,'')
 sub("    const night=document.documentElement.dataset.appearance==='dark'","    const covered=navTunnel67(G),night=covered||$('driveView').dataset.light==='night'")
 sub('  function phone(r, tv) {',"""  function navTunnel67(G){return """+c.split('covered=')[1]+"""}
  function navSector67(r){return r?.detected&&!r.rechecking&&!r.limited&&!r.unresolved?r.displayDir:null}
  function phone(r, tv) {""")
 sub("const dir=r.limited?'방향 보류':r.displayDir==null?'방향 확인 중':secName[r.displayDir]+' 추정'\n","const dir=r.limited||r.unresolved?'방향 보류':r.displayDir==null?'방향 확인 중':secName[r.displayDir]+' 추정'\n")
 sub('sector=a&&!r.limited?r.displayDir:null','sector=a?navSector67(r):null')
 sub('sector=active&&!r.limited?r.displayDir:null','sector=active?navSector67(r):null')
 sub("      if(sector!=null)icon.style.setProperty('--turn',(-45*sector)+'deg')","""      if(sector!=null){
        const old=parseFloat(icon.style.getPropertyValue('--turn'))||0
        const angle=-45*sector
        icon.style.setProperty('--turn',(angle+360*Math.round((old-angle)/360))+'deg')
      }
      icon.classList.toggle('instant',!!review?.active)""")
 sub('transform:rotate(var(--turn))}',"""transform:rotate(var(--turn))}
@media(prefers-reduced-motion:no-preference){
.ph-screen #phBan.on .ph-appi[data-sector]:not([data-sector=hold]):not(.instant)::after{transition:transform 160ms ease-out}
}
.ph-screen #phT1{font-variant-numeric:tabular-nums}
.ph-screen .ph-turn.wait .ph-lanes svg{opacity:.38}
.ph-screen .ph-turn.wait .ph-lanes svg:nth-child(2){opacity:1;background:#ffd6da;color:#a51732}""")
 return s
if __name__=='__main__':
 d=Path(__file__).parent
 (d/'after.html').write_text(apply((d/'before.html').read_text()))
