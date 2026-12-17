import math
icons={
'car':'<path d="M4.5 10 6 5.5c.25-.8 1-1.5 2-1.5h8c1 0 1.75.7 2 1.5L19.5 10M3 10l-1.5-1M21 10l1.5-1M3 18v1.2M21 18v1.2"/><rect x="2.5" y="10" width="19" height="8" rx="2.6"/><path d="M6 14h2m8 0h2"/>',
'wheel':'<circle cx="12" cy="12" r="9.4"/><circle cx="12" cy="12" r="2.35"/><path d="M2.7 10.8Q6 9.3 10 11m4 0q4-1.7 7.3-.2M11 14l-1 7m3-7 1 7"/>',
'waves':'<path d="M2 10v4M6 7v10m4-14v18m4-13v8m4-11v14m4-9v4"/>',
'phone':'<rect x="5.5" y="2" width="13" height="20" rx="3"/><path d="M11 18.5h2"/>',
'settings':'<path d="M3 7h3m5 0h10M3 17h10m5 0h3"/><circle cx="8.5" cy="7" r="2.5"/><circle cx="15.5" cy="17" r="2.5"/>',
'close':'<path d="m5 5 14 14M19 5 5 19"/>',
'reset':'<path d="M3 10a9 9 0 1 1 2.5 8.2M3 4.5V10h5.5"/>',
'sound':'<path d="M3 9h4l5-4v14l-5-4H3ZM16 8.5a5 5 0 0 1 0 7m2.8-10a9 9 0 0 1 0 13"/>',
'mute':'<path d="M3 9h4l5-4v14l-5-4H3Zm13 1 5 5m-5 0 5-5"/>',
'arrow':'<path d="m9 5 7 7-7 7"/>',
'window':'<path d="M3 17c2.3-7.2 6.7-11 11-11h6a1 1 0 0 1 1 1v11H3zm2-4h16M14 6v7"/>',
'siren':'<path d="M5 18v-5a7 7 0 1 1 14 0v5M3 18h18v3H3zm9-16V1M2 6l2 1m16 0 2-1M9 13q0-2.4 2.4-3"/>',
'music':'<path d="M9 17V5l12-2v12M9 9l12-2"/><ellipse cx="6" cy="17.7" rx="3" ry="2.7"/><ellipse cx="18" cy="15.7" rx="3" ry="2.7"/>',
'down':'<path d="m5 9 7 7 7-7"/>',
'info':'<circle cx="12" cy="12" r="9.5"/><path d="M12 11v5m0-9v.3"/>',
'check':'<path d="m4 12.5 5 5 11-11"/>',
'mic':'<rect x="9" y="2" width="6" height="13" rx="3"/><path d="M5 11a7 7 0 1 0 14 0m-7 7v4"/>',
'load':'<path d="M12 16V3m-5 5 5-5 5 5M3 15v4q0 2 2 2h14q2 0 2-2v-4"/>',
'save':'<path d="M12 3v13m-5-5 5 5 5-5M3 15v4q0 2 2 2h14q2 0 2-2v-4"/>',
'compass':'<circle cx="12" cy="12" r="9.4"/><path d="m16 8-2.5 5.5L8 16l2.5-5.5Z"/>',
'route':'<circle cx="5" cy="17.5" r="2.5"/><circle cx="19" cy="6" r="2.5"/><path d="M8 17.5h8a3 3 0 0 0 0-6H8a2.75 2.75 0 0 1 0-5.5h8"/>',
'pulse':'<path d="M2 12h5l3-8 4 16 3-8h5"/>',
'road':'<path d="M8 3 3 21M16 3l5 18M12 4v3m0 4v3m0 4v3"/>',
'play':'<path fill="currentColor" stroke="none" d="M6 4a1.7 1.7 0 0 1 2.6-1.4l12 8a1.7 1.7 0 0 1 0 2.8l-12 8A1.7 1.7 0 0 1 6 20Z"/>',
'pause':'<path d="M8 5v14m8-14v14" stroke-width="4.7"/>',
}
def ico(key):
 return '<svg class="ic i-'+key+'" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+icons[key]+'</svg>'
brand='''<svg width="39" height="36" viewBox="0 0 39 36" aria-hidden="true"><g fill="none" stroke="#2668f5" stroke-width="4.8" stroke-linecap="round"><path d="M4 14v8m7-15v22m7-26v30"/><path d="M26 5q9 4 9 13t-9 13m0-18q4 5 0 10" stroke-width="4.2"/></g></svg>'''
def radar():
 def pt(t,r):
  return '%.2f %.2f'%(math.sin(t)*r,-math.cos(t)*r)
 svg=['''<svg role="img" aria-label="사이렌 방향" class="radar" viewBox="-163 -146 326 292">
 <defs>
 <radialGradient id="pool"><stop stop-color="#2065BE" stop-opacity=".55"/><stop offset=".6" stop-color="#17427A" stop-opacity=".26"/><stop offset="1" stop-color="#203455" stop-opacity=".35"/></radialGradient>
 <linearGradient id="silver"><stop stop-color="#7997bc"/><stop offset=".12" stop-color="#e8f3ff"/><stop offset=".5" stop-color="white"/><stop offset=".87" stop-color="#dbeafd"/><stop offset="1" stop-color="#91a7c6"/></linearGradient>
 <linearGradient id="wind" x2="1" y2=".7"><stop stop-color="#173153"/><stop offset="1" stop-color="#496589"/></linearGradient>
 <radialGradient id="echo"><stop stop-color="#71c5ff" stop-opacity=".08"/><stop offset="1" stop-color="#419eff" stop-opacity=".95"/></radialGradient>
 </defs>
 <circle r="111" fill="url(#pool)"/>
 <g fill="none" stroke="#719aca" stroke-width=".9"><circle r="111" opacity=".47"/><circle r="79" opacity=".33"/><circle r="47" opacity=".42"/></g>''']
 for i in range(120):
  t=i*math.pi/60
  if i%15==0:
   svg.append('<path d="M%s L%s" stroke="#7ba9da" stroke-width=".75" opacity=".4" stroke-dasharray="3 4"/>'%(pt(t,42),pt(t,109)))
  svg.append('<path d="M%s L%s" stroke="#8db9e4" opacity="%s" stroke-width="1.4"/>'%(pt(t,103 if i%5==0 else 107.8),pt(t,111),'.85' if i%5==0 else '.43'))
 for i,label in enumerate(['앞','좌전방','왼쪽','좌후방','뒤','우후방','오른쪽','우전방']):
  a=-i*math.pi/4;l=a-.39;h=a+.39
  x,y=pt(a,135 if i%2 else (139 if i in [2,6] else 129)).split()
  u,v=pt(a,79).split()
  svg.append(f'''<g class="dc"><path class="wf" id="dcf{i}" d="M {pt(l,40)} L{pt(l,110)} A110 110 0 0 1 {pt(h,110)} L{pt(h,40)} A40 40 0 0 0 {pt(l,40)}" fill="url(#echo)" style="opacity:0"/><text class="rl" x="{x}" y="{y}" dy=".34em">{label}</text><text class="rp" id="dcp{i}" x="{u}" y="{v}" dy=".34em"></text></g>''')
 svg.append('''<g class="centerAuto"><path fill="#65b4ff" d="M-5-42 0-49 5-42Z"/>
 <path fill="#b9d1ed" d="M-14-15q-7 1-7 5l8-1h26l8 1q0-4-7-5Z"/>
 <rect x="-15.5" y="-32" width="31" height="64" rx="10.5" fill="url(#silver)" stroke="#e7f4ff"/>
 <path d="M-13-16 Q0-22 13-16L10-6Q0-9-10-6Z M-10 13Q0 16 10 13L12 24Q0 27-12 24Z M-13.5-11 -11-5 -11 13 -13.5 19Z M13.5-11 11-5 11 13 13.5 19Z" fill="url(#wind)"/>
 <path d="M-9-5Q0-7 9-5L9 12 Q0 14-9 12Z" fill="#f7fbff"/>
 <path d="M-12 26Q-11 29-6 29 M12 26Q11 29 6 29" fill="none" stroke-linecap="round" stroke="#fc5b61" stroke-width="2.3"/>
 <path d="M-12-26Q-11-29-6-29 M12-26Q11-29 6-29" fill="none" stroke-linecap="round" stroke="white" stroke-width="2.5"/></g></svg>''')
 return ''.join(svg)
def thumbnail(k):
 # Small road plans with the siren source in coral and the receiver in blue.
 def vehicle(x,y,angle,ego=False):
  body='''<rect x="-6.5" y="-11.5" width="13" height="23" rx="4.5" fill="#3978fa" stroke="#1657dc" stroke-width=".7"/>
   <path d="M-5-6Q0-8 5-6L3.7-2H-3.7ZM-4 5H4L5 8H-5Z" fill="#133c95"/><path d="M-5-8h3m4 0h3" stroke="white" stroke-width="1.5"/>''' if ego else '''<rect x="-7" y="-12.5" width="14" height="25" rx="4" fill="#fff" stroke="#fc7767" stroke-width=".8"/><path d="M-5-8q5-1.5 10 0v3H-5" fill="#525e75"/><path d="M-6-3h12M-3.5 4h7M0 .5v7" stroke="#ed5142" stroke-width="2.4"/>'''
  return f'<g transform="translate({x} {y}) rotate({angle})" class="smallcar">{body}</g>'
 svg=['<svg class="plan" aria-hidden="true" viewBox="0 0 128 82" fill="none">']
 svg.append('<path d="M27-6h74v94H27Z" fill="#d9e0ec"/><path d="M52-5v94M76-5v94" stroke="white" stroke-width="2" stroke-dasharray="7 6"/>')
 if k in ('cross','over'):
  if k=='over':svg.append('<path d="M-8 16h150v34H-8Z" fill="#8595af" opacity=".38"/>')
  svg.append('<path d="M-10 11h152v33H-10Z" fill="#d9e0ec"/><path d="M-10 27h150" stroke="white" stroke-width="1.9" stroke-dasharray="7 6"/>')
  if k=='over':svg.append('<path d="M-5 10h140M-5 44h140" stroke="#a0aec6" stroke-width="4"/>')
  else:svg.append('<path d="M30 49h68M30 6h68" stroke="#fff" stroke-width="6" stroke-dasharray="3 3"/>')
  svg.append('<path d="M37 31h51m-5-5 5 5-5 5" stroke="#ed594f" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
  svg.extend([vehicle(35,31,90),vehicle(64,67,0,True)])
 else:
  if k=='opp':
   svg.append('<path d="M52 0v86" stroke="#f5bd59" stroke-width="2.4"/><path d="M39 25v36m-5-6 5 6 5-6" stroke="#ed594f" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
   svg.extend([vehicle(39,21,180),vehicle(65,60,0,True)])
  else:
   svg.append('<path d="M39 53V16m-5 6 5-6 5 6" stroke="#ed594f" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
   svg.extend([vehicle(39,60,0),vehicle(64,27,0,True)])
 svg.append('</svg>')
 return ''.join(svg)
