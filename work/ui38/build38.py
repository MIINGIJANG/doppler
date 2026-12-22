from pathlib import Path
import re,math
d=Path(__file__).parent
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:70],s.count(a))
  s=s.replace(a,b)
 sub('</style>\n</head>',(d/'layout.css').read_text()+'</style>\n</head>')
 hook='\n}\n;(()=>{\n const reduce=matchMedia'
 sub(hook,'\n'+(d/'skin.js').read_text()+hook)
 h=s.index('<div class="headTools">')
 end=s.index('</div>',h)
 s=s[:end]+'''<button id="themeSwitch" aria-label="다크 모드" aria-pressed="false" title="어두운 화면으로 전환"><svg class="moon" viewBox="0 0 24 24"><path d="M20.8 14A9 9 0 0 1 10 3.2 9 9 0 1 0 20.8 14Z"/></svg><svg class="sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/></svg></button>'''+s[end:]
 a=s.index(' <circle r="111" fill="url(#pool)"')
 b=s.index('<g class="centerAuto">',a)
 def pos(r,t):return f'{r*math.sin(t):.2f} {-r*math.cos(t):.2f}'
 parts=['''<defs><radialGradient id="alertFan" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="110"><stop offset=".3" stop-color="#ec244c" stop-opacity=".06"/><stop offset="1" stop-color="#ff4465" stop-opacity=".95"/></radialGradient></defs><circle r="110" fill="url(#pool)"/><circle r="72" fill="none" stroke="#81bbe8" stroke-dasharray="2 5" opacity=".4"/><circle class="vehicleRing" r="44" fill="#122d52" stroke="#639cda" opacity=".65"/>''']
 for i,label in enumerate(['앞','좌전방','왼쪽','좌후방','뒤','우후방','오른쪽','우전방']):
  t=-i*math.pi/4;left=t-.356;right=t+.356
  x,y=pos(138 if i in [2,6] else 131,t).split()
  u,v=pos(80,t).split()
  arc=f'M{pos(107,left)} A107 107 0 0 1 {pos(107,right)}'
  parts.append(f'''<g class="dc"><path class="wf" id="dcf{i}" d="{arc} L{pos(47,right)} A47 47 0 0 0 {pos(47,left)}Z" style="opacity:0"/><path class="arc" d="{arc}"/><text class="rl" x="{x}" y="{y}" dy=".34em">{label}</text><text class="rp" id="dcp{i}" x="{u}" y="{v}" dy=".34em"></text></g>''')
 s=s[:a]+''.join(parts)+s[b:]
 sub("g.fillStyle='#64748b';g.lineWidth=1;g.strokeStyle='#e3e9f2'", """const darkChart=document.documentElement.dataset.appearance==='dark'
 g.fillStyle=darkChart?'#bfd2e8':'#64748b';g.lineWidth=1;g.strokeStyle=darkChart?'#2f425b':'#e3e9f2'""")
 sub("paintDir(r.detected&&!r.unresolved ? r.dir : null, r.dirWhy);","""paintDir(r.detected&&!r.unresolved ? r.dir : null, r.dirWhy);
  if(mode==='sim'&&r.detected&&r.dir)for(let i=0;i<8;i++)$('dcf'+i).parentNode.classList.toggle('hot',i===r.displayDir)""")
 i=s.index('  function navMap(')
 j=s.index('\n  }',i)
 road=s[i:j]
 palette={'eef0f3':'182538','dfe9f5':'233650','c5d0df':'33435b','dbe3ee':'26364b','bac7d7':'627796','cbd4e2':'313d52','fdfdff':'3c4d65','bdc9d9':'71839b','b4c0d0':'8294ad','77879a':'adbcce','a9b3bf':'556d8f','c2cad5':'536681','aab4c1':'8596af','134ebf':'1554cd','2387ff':'3d9cff'}
 for light,dark in palette.items():
  road=road.replace("'#"+light+"'", "(night?'#"+dark+"':'#"+light+"')")
 for a in ['0','1']:
  road=road.replace("'rgba(238,240,243,"+a+")'", "(night?'rgba(24,37,56,"+a+")':'rgba(238,240,243,"+a+")')")
 road=road.replace('    const cr =', "    const night=document.documentElement.dataset.appearance==='dark'\n    const cr =")
 s=s[:i]+road+s[j:]
 return s
if __name__=='__main__':
 (d/'ready.html').write_text(apply((d/'before.html').read_text()))
