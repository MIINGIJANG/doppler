"""개발판 102 · 그래픽 단계: LEVEL 0~9 스위치, 1/60초씩 흐르는 그림 시계, 단계별 효과를 끼우는 자리."""
from pathlib import Path
import base64
r=Path(__file__).parent
def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(s.count(a),a[:110]);s=s.replace(a,b)
    # 시계는 감지 코드 바로 뒤, 화면 코드보다 앞에 둔다. 감지 코드(core.sha256)는 그대로다
    R("const $ = (id) => document.getElementById(id);\n","const $ = (id) => document.getElementById(id);\n"+(r/'clock.js').read_text())
    # 3D 장면만 따로 떼어 돌리는 검사에는 시계가 없으므로 실제 시간을 대신 쓴다
    R("const senseMarker=group(scene)\n","const clock102=globalThis.clock102??{tick:0,hold:false,quiet:false,now:()=>performance.now(),next:f=>requestAnimationFrame(f)}\nconst senseMarker=group(scene)\n")
    # 그림에 쓰는 시각은 모두 그림 시계에서 읽는다
    R("const on = Math.floor(performance.now() / 300) % 2;","const on = Math.floor(clock102.now() / 300) % 2;")
    R(" const now=performance.now()\n\n if(cameraMotion.matches"," const now=clock102.now()\n\n if(cameraMotion.matches")
    R(" function adapt66(tun,exit,reduced){\n  const now=performance.now()"," function adapt66(tun,exit,reduced){\n  const now=clock102.now()")
    R("if(u<1&&!redraw)redraw=requestAnimationFrame(","if(u<1&&!redraw)redraw=clock102.next(")
    R("cancelAnimationFrame(raf)","clock102.cancel(raf)",2)
    R("raf = requestAnimationFrame(step)","raf = clock102.next(step)",9)
    # 대기 화면: 지난 시간만큼 한 칸씩 나아간다
    R("idleRaf = requestAnimationFrame(idle)","idleRaf = clock102.next(idle)",2)
    R("cancelAnimationFrame(idleRaf)","clock102.cancel(idleRaf)")
    R("if (idleT != null && ts != null) { const dt = Math.min(0.1, (ts - idleT) / 1000); if(exit58){","if (idleT != null && ts != null) for (let left = Math.min(6, Math.round((ts - idleT) * clock102.rate / 1000)); left > 0; left--) { const dt = 1 / clock102.rate; if(exit58){")
    # 다시보기
    R("cancelAnimationFrame(task)","clock102.cancel(task)")
    R("task=requestAnimationFrame(step)","task=clock102.next(step)",2)
    R("then=performance.now();task=","then=clock102.now();task=")
    # 녹음 파일
    R("""  const p0 = performance.now();
  const step = () => {
    const tNow = useAudio ? heardT(a) - t0 : (performance.now() - p0) / 1000;""","""  const p0 = clock102.now(), ahead = clock102.follow(); let tick = 0;
  const step = () => {
    tick += ahead((useAudio ? heardT(a) - t0 : (clock102.now() - p0) / 1000) * clock102.rate - tick);
    const tNow = tick / clock102.rate;""")
    # 주행: 소리를 만들고 분석하고 경고를 정하는 일을 1/60초 칸마다 차례로 한다. 화면이 느려 여러 칸을 한꺼번에 건너도 순서와 결과가 같다
    R("  let p0 = performance.now(), tPause = 0;\n","  if (clock102.hold) useAudio = false;\n  let p0 = clock102.now(), tPause = 0, tick = 0, made = 0;\n  const ahead = clock102.follow();\n  const lastTick = Math.ceil(dur * clock102.rate), shown = () => Math.min(dur, tick / clock102.rate);\n")
    a=s.index("  const pump = () => {\n    if (stopped) return;");b=s.index("  liveRun = {\n    key: simK(),")
    s=s[:a]+"""  // 소리는 0.1초 묶음으로 만든다. 묶음을 만드는 때를 재생 장치의 시계가 아니라 칸이 정하므로 음악 음량을 줄이는 순간이 늘 같다
  const make = (t) => {
    const want = Math.min(n, Math.ceil((t + lead) * sr));
    while (made < want) {
      const e = Math.min(n, made + chunk), e2 = Math.min(n, e + F); mix.render(e2);
      // Playback is still raw in mixed mode and reference-cleaned in the
      // default mode. The analyzed audio can be downloaded independently.
      if (canc && e2 > cDone) { for (let k = 0; k < 2; k++) nl[k](mix.MIC[k], mix.RP, cDone, e2, CL[k]); cDone = e2; }
      made = e;
    }
  };
  const pump = () => {
    if (stopped) return;
    make(shown());
    // 화면이 멈칫하거나 다른 탭에 있어 소리가 끊기기 직전이면 칸을 기다리지 않고 이어 만든다
    const tA = useAudio ? a.currentTime - t0 : 0;
    if (useAudio && made < n && made / sr - tA < 0.12) make(tA);
    const S = canc ? CL : mix.MIC; heardSig = S;
    while (sched < made) {
      const e = Math.min(made, sched + chunk);
      if (useAudio) { try { block([S[0], S[1]], sched, e, speaker); } catch (er) { useAudio = false; } }
      sched = e;
    }
  };
"""+s[b:]
    R("      tPause = Math.min(dur, Math.max(0, useAudio ? heardT(a) - t0 : (performance.now() - p0) / 1000));\n","      tPause = shown();\n")
    R("      p0 = performance.now() - tPause * 1000; sched =","      p0 = clock102.now() - tPause * 1000; sched =")
    R("  let lastChart=-1,visualTime=0,held71=null\n","  let lastChart=-1,held71=null,cur=null\n")
    a=s.index("  const step = () => {\n    if (stopped) return;\n    pump();\n");b=s.index("    const elapsed=Math.floor(Math.max(0,tNow))\n    driveStatus(")
    s=s[:a]+"""  const advance = () => {
    pump();
    const tNow = shown();
    const upto = Math.min(mix.done, Math.floor(tNow * sr));
    if (canc && upto > cDone) { for (let k = 0; k < 2; k++) nl[k](mix.MIC[k], mix.RP, cDone, upto, CL[k]); cDone = upto; }
    const S = canc ? CL : mix.CH;
    for (let g = 0; fs + N <= upto && g < 400; g++) {
      fl.set(S[0].subarray(fs, fs + N)); fr.set(S[1].subarray(fs, fs + N));
      const tm = (fs + N / 2) / sr, res = A.frame(fl, fr, null, L.yawAt ? L.yawAt(tm) : null, L.spdAt ? L.spdAt(tm) : null);
      res.t = (fs + N) / sr; held71=gate71(res); results.push(res); fs += hop;
    }
    const current = tNow > 0 && results.length ? results[results.length - 1] : null;
    // Road context only limits the UI. Estimates and recordings remain unaltered.
    cur=presentDrive(current,L.geo);
    if(cur?.detected&&held71!=null)
      cur={...cur,displayDir:null,dir:null,unresolved:true,rechecking:true,heldSeconds:held71,motion:'unknown'}
    if(cur)setDuck(cur.detected,cur);
    if (ducked !== duckIn) { duckIn = ducked; ctl.set(mix.done / sr, 'gM', lv.gM * (duckIn ? 0.15 : 1)); }
    review.record(L,cur,tNow)
  };
  const step = () => {
    if (stopped) return;
    const heard = (useAudio ? heardT(a) - t0 : (clock102.now() - p0) / 1000) * clock102.rate;
    const goal = Math.min(lastTick, tick + ahead(heard - tick));
    do { if (tick < goal) tick++; advance(); } while (tick < goal && !stopped);
    if (stopped) return;
    const tNow = shown();
"""+s[b:]
    R("    if(cur)setDuck(cur.detected,cur);\n    review.record(L,cur,tNow)\n    show(cur, true, tNow);","    show(cur, true, tNow);")
    R("lastChart=tNow;draw(results,Math.max(0,tNow),0)}\n    if (ducked !== duckIn) { duckIn = ducked; ctl.set(mix.done / sr, 'gM', lv.gM * (duckIn ? 0.15 : 1)); }\n","lastChart=tNow;draw(results,Math.max(0,tNow),0)}\n")
    # 사진 도구에서는 시계 글자도 멈춘다
    R("const d=new Date();put('phClock',","const d=clock102.hold?new Date(2026,0,1,9,41):new Date();put('phClock',")
    # 내 차의 기울기는 바로 앞 장에서 정한 굽은 정도를 썼다. 앞 장이 언제였는지에 따라 달라지므로, 늘 한 칸(1/60초) 전 자리에서 직접 구한다
    R("{const x76=paths?.key?.myX,","{const back102=live&&paths?.key?.myX?paths.key.myX(Math.max(0,t-1/60)):mx-speed/216,shape102=document.getElementById('driveView').dataset.roadshape\n const lean102=shape102==='flat'||tun&&!exit?0:(tun?1-level66:1)*.00138*Math.cos(back102/132)\n const x76=paths?.key?.myX,")
    R("m.rotation.z=reduced?0:curve61.value.x*5.5;","m.rotation.z=reduced?0:lean102*5.5;")
    # 멈춰 찍는 사진의 거울은 늘 그 순간의 것이다(달릴 때는 두 장에 한 번)
    R("fresh80=!live||mirror80.width!==sw80","fresh80=!live||clock102.hold||mirror80.width!==sw80")
    # 단계 자리: 장면을 그리기 직전, 색을 바꾸기 직전
    R("  end.uniforms.picture.value=t.texture;","  const front102=small?null:level102.front(w,h)\n  end.uniforms.picture.value=small||!level102.now?t.texture:level102.hdr(t,w,h,cam);")
    R("  view(end,null)\n }\n","  if(front102){endFront.uniforms.front102.value=front102;view(endFront,null)}else view(end,null)\n }\n")
    R(" const fit=(t,w,h)=>{if(t.width!==w||t.height!==h)t.setSize(w,h)}\n const view=",""" // 붙박이 물건이 있을 때만 쓰는 마지막 그림. 도로의 틈새 그늘이 끝난 뒤에 겹쳐서 그늘이 묻지 않는다
 const endFront=new T.ShaderMaterial({uniforms:{...end.uniforms,front102:{value:null}},vertexShader:vert,depthTest:false,depthWrite:false,fragmentShader:end.fragmentShader.replace('uniform sampler2D picture','uniform sampler2D front102,picture').replace('gl_FragColor=vec4(c,1.);','{vec4 f=texture2D(front102,at);c=c*(1.-f.a)+f.rgb;}\\n   gl_FragColor=vec4(c,1.);')})
 const fit=(t,w,h)=>{if(t.width!==w||t.height!==h)t.setSize(w,h)}\n const view=""")
    R("if(warm96.step!==1&&!tun&&city.visible)strip77(look77)\ndraw84(scene,cam)\n","if(warm96.step!==1)level102.before()\nif(warm96.step!==1&&!tun&&city.visible){const q=clock102.quiet;clock102.quiet=false;strip77(look77);clock102.quiet=q;}\nif(level102.now)level102.frame({t,live,tick:clock102.tick,meters:mx,speed,night:night47,dusk:useDusk,rain:rain77,tunnel:!!tun})\ndraw84(scene,cam)\n")
    # 단계용 반사 띠를 찍은 뒤에는 나무와 건물의 배치(멀고 가까운 모양)를 찍기 전 그대로 돌려놓는다. 다시 계산하면 몇 그루가 다른 모양으로 바뀐다
    R(" const target=new T.WebGLRenderTarget(2048,384,"," const kept102=level102.now?streetTiles.flatMap(({batch})=>[batch,...(batch.userData.lite?[batch.userData.lite]:[])]).map(b=>[b,b.count,b.instanceMatrix.array.slice(),b.instanceColor?.array.slice()]):null,street102=lastStreet75\n const target=new T.WebGLRenderTarget(2048,384,")
    R(" lastStreet75='';strips77.set(kind,target)"," if(kept102){lastStreet75=street102;for(const [b,n,m,c] of kept102){b.count=n;b.instanceMatrix.array.set(m);b.instanceMatrix.needsUpdate=true;if(c){b.instanceColor.array.set(c);b.instanceColor.needsUpdate=true}}}else lastStreet75='';strips77.set(kind,target)")
    R(" const kind=look+mood79.v\n"," const kind=look+mood79.v+(level102.now?'·':'')\n")
    R("draw84(scene,cam)\ng.drawImage(r.domElement,0,0,W,H)\nif(pace77.level<3)bloom76(","draw84(scene,cam)\nif(!clock102.quiet)g.drawImage(r.domElement,0,0,W,H)\nif(!clock102.quiet&&pace77.level<3&&!level102.lens)bloom76(")
    R("\nfinish77(g,W,H)\nif(behind","\nif(!clock102.quiet)finish77(g,W,H)\nif(behind")
    parts=''.join(p.read_text().rstrip('\n')+'\n' for p in sorted((r/'levels').glob('[1-9]*.js')))
    # 하늘 그림은 sky/bake.mjs가 구운 것. 게임은 단계를 켤 때만 푼다
    pics=','.join(f'{p.stem}:"data:image/webp;base64,{base64.b64encode(p.read_bytes()).decode()}"' for p in sorted((r/'sky').glob('*.webp')))
    R("// 개발판 96: 그림 준비를 뒤에서 하고","const sky102={"+pics+"}\n"+(r/'level.js').read_text()+parts+"if(clock102.hold)await level102.load()\n// 개발판 96: 그림 준비를 뒤에서 하고")
    # 2단계부터는 틈새 그늘을 단계 쪽에서 더 넓게 구하므로 옛 그늘은 쉰다
    R("rich=!small&&pace77.level<2;fit(t,w,h)","rich=!small&&pace77.level<2&&!level102.shaded;fit(t,w,h)")
    # 단추와 알림
    s=s.replace('</style></head>','</style><style>'+(r/'level.css').read_text()+'</style></head>',1)
    R('<div id="load96" class="load96" role="status">','<div id="note102" role="status"></div><div id="load96" class="load96" role="status">')
    # 휴대폰에는 숫자 키가 없으므로 환경 설정 맨 위에서도 고를 수 있게 한다
    seg=''.join(f'<button data-level="{n}" aria-pressed="{"true" if n==0 else "false"}">{n}</button>' for n in range(10))
    R(' <section class="vehicleInner" id="inside43">',' <section id="level43"><h3><svg class="ic" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3 9 5-9 5-9-5zM3 12.5l9 5 9-5M3 17l9 5 9-5"/></svg>그래픽 단계</h3><div class="seg" role="group" aria-label="그래픽 단계">'+seg+'</div><p class="help">0은 처음 모습이에요. 3을 고르면 1, 2, 3단계가 함께 켜지고, 주행은 멈추지 않아요.</p></section>\n <section class="vehicleInner" id="inside43">')
    i=s.index('<script type=module');j=s.rindex('</script>',0,i);return s[:j]+'\n'+(r/'keys.js').read_text()+s[j:]
