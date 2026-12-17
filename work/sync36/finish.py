def finish(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:45],s.count(a))
  s=s.replace(a,b)
 sub(' const radius=1.59+1.18*Math.abs(Math.cos(theta))',""" const radius=1.76+1.13*Math.abs(Math.cos(theta))+(Math.cos(theta)>.9?1.48:0)""")
 sub('for(const part of senseMarker.children)part.position.z=-radius',"""for(const part of senseMarker.children){
  part.position.z=-radius
  part.position.y=(Math.cos(theta)>.1?1.19:.16)+(part.renderOrder-4)*.012
 }""")
 sub('</style>\n</head>',"""@container(max-width:635px){
 .viewer:has(#driveView:not([hidden])) .cameraBar{left:10px;transform:none;bottom:10px}
 .viewer:has(#driveView:not([hidden])) .cameraBar button{padding-inline:8px}
}
@container(max-width:450px){
 .viewer:has(#driveView:not([hidden])) .cameraBar{left:8px;bottom:8px}
 .viewer:has(#driveView:not([hidden])) .cameraBar button{font-size:0;gap:0;width:36px;height:36px;padding:0}
}
</style>
</head>""")
 for k,n in [('drive','주행'),('clay','차량'),('wide','광역')]:
  sub('data-cam="'+k+'" aria-pressed=', 'data-cam="'+k+'" aria-label="'+n+'" aria-pressed=')
 sub('    return {G,t,mx,rx,list,speed,remaining}',"""    const emergency=G?.pos?G.pos(t):null
    return {G,t,mx,rx,list,speed,remaining,emergency}""")
 sub('const p=live&&G.pos?G.pos(t):null, h=p?', 'const p=frame.emergency, h=p?')

 sub("    const m = motionTxt[r.motion] || motionTxt.unknown;", "    const m = r.rechecking?['신호 재확인 중','var(--red)']:motionTxt[r.motion] || motionTxt.unknown;")
 sub("    if(!r?.detected)return null\n    const dir=r.limited", """    if(!r?.detected)return null
    if(r.rechecking)return {k:'keep',t1:'사이렌 감지',t2:'신호 재확인 중'}
    const dir=r.limited""")
 sub('let lastChart=-1,visualTime=0','let lastChart=-1,visualTime=0,weakSince=null')
 sub('    const cur=presentDrive(current,L.geo);',"""    let cur=presentDrive(current,L.geo);
    if(cur?.detected&&!cur.limited&&cur.score<.3){
      weakSince??=tNow
      if(tNow-weakSince>.35)cur={...cur,displayDir:null,unresolved:true,rechecking:true,motion:'unknown'}
    }else weakSince=null""")
 # Keep the destination flag, omit map labels on both displays.
 start=s.index('    // Labels are anchored',s.index('function navMap('))
 end=s.index('    if(G&&dur>0&&!(cr&&G.myX(dur)<XI)){',start)
 s=s[:start]+'    g.save()\n    const short=h<340\n'+s[end:]
 return s
