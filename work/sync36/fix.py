from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def rep(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:70],s.count(a))
  s=s.replace(a,b)
 def splice(a,b,r):
  nonlocal s
  i=s.index(a);j=s.index(b,i)
  s=s[:i]+r+s[j:]
 rep('function playLive() {',(d/'guard.js').read_text()+'function playLive() {')
 rep('const cur=driveReading(current,L.geo);','const cur=presentDrive(current,L.geo);')
 rep('Math.floor(tNow * sr)) + hop','Math.floor(tNow * sr))')
 rep('let lastChart=-1','let lastChart=-1,visualTime=0')
 rep('    pump();\n    const tNow = useAudio ? heardT(a) - t0 : (performance.now() - p0) / 1000;',"""    pump();
    const tNow=visualTime=Math.min(dur,Math.max(visualTime,useAudio?heardT(a)-t0:(performance.now()-p0)/1000));""")
 rep("paintEnv(r ? (tView != null ? tView : r.t) : null)","paintEnv(tView ?? r?.t ?? null)")
 rep('    show(cur, true, tNow);','    if(cur)setDuck(cur.detected,cur);\n    show(cur, true, tNow);')
 rep('    if (cur) setDuck(cur.detected, cur);\n    if (ducked !== duckIn)', '    if (ducked !== duckIn)')
 rep("String(!!(r?.detected&&r?.dir))","String(!!(r?.detected&&r?.dir&&!r.unresolved))")
 rep("!r.detected?'–':r.dir && r.displayDir==null", "!r.detected?'–':r.unresolved?'확인 중':r.dir && r.displayDir==null")
 rep('paintDir(r.detected ? r.dir : null, r.dirWhy);','paintDir(r.detected&&!r.unresolved ? r.dir : null, r.dirWhy);')
 rep('  let roadPending=true;',"""  let roadPending=true,frame=null
  function driveFrame(tv){
    const G=mode==='sim'&&tv!=null&&simObj?(simObj.driveScene||simObj.geo):null
    const t=G?Math.max(0,tv):0,mx=G?G.myX(t):idleX
    const rx=G?.cross?G.XI-mx:null
    const list=VM==='quiet'?[]:G?(G.cars?carsAt(G,t,G.cross&&!G.over):[]):tv==null?idleCars():[]
    const speed=G?Math.max(0,simObj.mySpd(t)*3.6):opt.my
    const remaining=G&&dur>0?Math.max(0,G.myX(dur)-mx):Infinity
    return {G,t,mx,rx,list,speed,remaining}
  }""")
 rep('    if (VM === \'map\') { TOP',"""    frame=driveFrame(tv)
    if (VM === 'map') { TOP""")
 splice('    const G0 = mode ===',', v0 = live ?',"""    const {G,t,mx}=frame
    const live=!!G""")
 rep('const cr = G && G.cross, over = cr && G.over, rx = cr ? G.XI - mx : null;','const cr=G&&G.cross,over=cr&&G.over,rx=frame.rx;')
 splice('        const list=quiet?','        const paths=live?', '        const list=frame.list;\n')
 rep('speed:live?Math.max(0,(G.myX(t+.05)-mx)*72):opt.my','speed:frame.speed,remaining:frame.remaining')
 rep('speed=60,traffic=null,paths=null','speed=60,remaining=Infinity,traffic=null,paths=null')
 splice('    const G = mode === \'sim\' && simObj && (simObj.driveScene','    const g = pc.getContext',"""    const {G,t,mx,rx,speed}=frame,live=!!G,det=!!r?.detected
""")
 rep('navMap(g, w, h, live ? G : null, mx, r);','navMap(g,w,h,G,mx,r);')
 rep('    const rx = live && G.cross ? G.XI - mx : null;','')
 rep("put('phSpd',String(live?Math.round(Math.max(0,(G.myX(t+.05)-mx)*72)):opt.my||0))","put('phSpd',String(Math.round(speed)))")
 rep('rx>0&&rx<32&&Math.abs(G.myX(t+.1)-mx)<.025','rx>0&&rx<32&&Math.round(speed)===0')
 rep('D0 = 75, k0 = w * 0.36 / 21','D0 = h<340?29:22, k0 = Math.min(w*.53/21,h*.018)')
 splice('    const hash = (n) => { const v = Math.sin(n * 127.1','    g.fillStyle = ','')
 splice('    // city blocks with side streets','    // the route: travelled',(d/'road.js').read_text())
 rep('const x=n*70+35','if(covered||n%5!==0)continue;const x=n*16')
 rep('const p = P(XI - 11, RD.yR - 2.5)','const p = P(XI - 9, RD.yR - 1.25)')
 rep("ribbon.position.y=.042;ribbon.visible=false","ribbon.position.y=.042;ribbon.visible=true")
 rep('.019,.254,.96,.87*(1-v)**1.55','.019,.254,.96,.56*(1-v)**1.35')
 rep('route.scale.z=junction.visible&&rx>0?Math.max(.01,Math.min(68,rx-11.08)):68','route.scale.z=Math.max(.01,Math.min(68,remaining));ribbon.visible=remaining>2.4')
 rep("    if(!live||phRun!==G||t<.05){phRun=live?G:null;phDet=false}","""    if(!live||phRun!==G||t<.05){phRun=live?G:null;phDet=false;PH.ban.classList.remove('small')}""")
 rep("PH.ban.classList.toggle('small',!!a&&t-phBanT>=3.6)","if(a)PH.ban.classList.toggle('small',t-phBanT>=3.6)")
 rep("const dir=r.limited?'방향 보류':r.displayDir==null?'방향 확인 중':secName[r.displayDir]+' 추정'\n", """const dir=r.limited?'방향 보류':r.displayDir==null?'방향 확인 중':secName[r.displayDir]+' 추정'
""")
 rep('    try { phone(r, tv); } catch (e) {}','    phone(r,tv);')
 rep("    if (me && d) for", """    if(me&&d){
      const angle=-r.displayDir*Math.PI/4
      g.save();g.translate(...me);g.rotate(angle)
      g.fillStyle='#d31b40';g.strokeStyle='white';g.lineWidth=1.4
      g.beginPath();g.moveTo(0,-35);g.lineTo(-6,-24);g.lineTo(6,-24);g.closePath();g.fill();g.stroke();g.restore()
    }
    if (me && d) for""")
 rep('</style>\n</head>',"""@media(prefers-reduced-motion:no-preference){
 .ph-screen .ph-ban,#navLive .ph-ban{transform:translateY(-5px) scale(.98);transition:opacity .14s,transform .2s var(--out),visibility 0s .2s}
 .ph-screen .ph-ban.on,#navLive .ph-ban.on{transform:none;transition:opacity .09s,transform .25s var(--out),padding .25s var(--out),border-radius .25s var(--out)}
 .ph-screen .ph-ban.on .ph-bt,#navLive .ph-ban.on .ph-bt{animation:none}
 .ph-screen .ph-ban .ph-bt b{transition:max-height .25s var(--out),opacity .13s}
 .ph-turn{transition:background-color .2s var(--out)}
}
.ph-screen .ph-ban .ph-bt span{font-variant-numeric:tabular-nums}
</style>
</head>""")
 from polish import polish
 from finish import finish
 return finish(polish(s))
if __name__=='__main__':
 (d/'ready.html').write_text(apply((d/'before.html').read_text()))
