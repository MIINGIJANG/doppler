from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def rep(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 rep('</style>\n</head>',(d/'display.css').read_text()+'</style>\n</head>')
 arrow='<svg viewBox="0 0 14 24"><path d="M7 21V4m-5 6 5-6 5 6"/></svg>'
 rep('id="phT2">사이렌을 듣고 있어요</span></div></div>', 'id="phT2"></span></div><div class="ph-lanes" aria-label="직진 2차로">'+3*arrow+'</div></div>')
 rep('<div class="ph-appi"></div>', '<div class="ph-appi"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M5 18v-5a7 7 0 0 1 14 0v5M3 19h18M12 1v2M3 4l2 2m16-2-2 2M9 13q0-3 3-3"/></svg></div>')
 rep('<small>지금</small>','')
 rep('id="phSpd">0</b><small>km/h</small></div></div>', 'id="phSpd">0</b><small>km/h</small></div><div class="tripInfo"><b id="tripTitle"></b><span id="tripTime"></span></div><div class="tripLine"><i id="tripFill"></i></div></div>')
 i=s.index('    const nav = live&&G.cross')
 j=s.index('    const d = new Date();',i)
 s=s[:i]+(d/'route.js').read_text()+s[j:]
 rep('h * 0.76 - hz','h * (h<340?.68:h<450?.69:.705) - hz')
 rep('    // where the system thinks the siren is,',(d/'map.js').read_text()+'    // where the system thinks the siren is,')
 rep('const me = P(mx, 0), d = r && r.detected','const me = P(mx, 0), d = G && r && !r.limited && r.detected')
 rep("route(mx, xF, 1.7, '#3182f6');","route(mx, xF, 1.93, '#134ebf');route(mx, xF, 1.54, '#2387ff');")
 rep("hv < 0.18 ? '#dcebdc' : '#f7f8fa'","hv < 0.18 ? '#bcdfc9' : '#f8fbff'")
 rep("'#e4e8ee' : '#e9ecf1'","'#d0dce8' : '#dce4ee'")
 rep('>내비게이션 <span>휴대폰으로 보기 ↗','>내비게이션 · 모의 주행 <span>휴대폰 보기 ↗')
 rep('route(mx, xF, 2.3,', 'const to=G&&dur>0?Math.max(mx,Math.min(xF,G.myX(dur))):xF;route(mx, to, 2.3,')
 rep('route(mx, xF, 1.93','route(mx, to, 1.93')
 rep('route(mx, xF, 1.54','route(mx, to, 1.54')
 rep('x < mx + 240; x += 22','x < Math.min(mx + 240,to); x += 22')
 return s
if __name__=='__main__':
 (d/'ready.html').write_text(apply((d/'before.html').read_text()))
