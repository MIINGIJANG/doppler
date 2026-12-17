from pathlib import Path as P
r=P('work/v26')
s=(r/'start.html').read_text()
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b,1)
def block(a,b,v):
 global s
 i=s.index(a);j=s.index(b,i);s=s[:i]+v+s[j:]
sub('class SirenAnalyzer {',(r/'sweep.js').read_text()+'\nclass SirenAnalyzer {')
sub('    score = Math.max(score, hilo);',"""    const ridge=this.geom?.length===2&&this.spd!=null&&DET.long?ridgeEvidence(this,t):null
    const acoustic=Math.max(score,hilo)
    score=Math.max(acoustic,ridge?.71:0)
    this.ridgeT=ridge?(this.ridgeT||0)+this.hop/this.sr:0""")
sub('if (!this.detected && this.onT >= 1)', 'if (!this.detected && (this.onT >= 1 || this.ridgeT>=.29))')
sub('return { tracked, displayDir,','return { tracked, displayDir, ridge, acoustic,')
sub('(sL / (this.kLo - 2)) / (sB / (this.kHi - this.kLo))','(sL / (this.kLo - 2)) / (1e-25 + sB / (this.kHi - this.kLo))')
sub('let tonDb = 10 * Math.log10(prom(km))','let tonDb = 10 * Math.log10(Math.max(1e-12,prom(km)||0))')

sub('    const acoustic=Math.max(score,hilo)',"""    // A slow engine run-up may cross the same frequency span without
    // the faster pitch movement or repeated reversals of a siren.
    let runUp=false
    if(ton.length>45 && frac>.7 && !ridge && hilo<.3){
      const a0=ton[0],end=ton.at(-1),dt=end.t-a0.t
      if(dt>1.25){
        const rate=(end.f-a0.f)/dt
        if(Math.abs(rate)<190){
          let aligned=0
          for(const h of ton)if(Math.abs(h.f-(a0.f+rate*(h.t-a0.t)))<31)aligned++
          runUp=aligned>.88*ton.length
        }
      }
    }
    const acoustic=runUp?0:Math.max(score,hilo)""")
sub('    score=Math.max(acoustic,ridge?.71:0)','    score=Math.max(acoustic,ridge ? .71 : 0)')
sub('    if (!this.detected && (this.onT',"""    if(score>=.3&&score<=.6){
      this.onT=Math.max(0,this.onT-dt*.55)
      this.offT=Math.max(0,this.offT-dt*.25)
    }
    if (!this.detected && (this.onT""")
sub('    return { tracked, displayDir, ridge,',"""    if(this.detected&&tracked){
      if(acoustic>.52)this.lastStrong=t
      if(t-(this.lastStrong??-100)>1.25&&!ridge){displayDir=null;motion='unknown';speed=null}
      else if(this.trackState?.move&&Math.max(...this.trackState.move)<.66){motion='unknown';speed=null}
    }
    return { tracked, displayDir, ridge,""")

sub('</style>',(r/'panel.css').read_text()+'</style>')
sub('    <div class="stats judg"',"""    <div id="signalReadout"><strong id="liveDir">방향 대기</strong><div>감지 점수 <b id="liveScore">–</b></div></div>
    <div class="stats judg" """)
sub('<p class="cap"><span id="roadNote">',"""<nav class="quickPick" aria-label="주행 상황 바로 선택">
<button data-preset="pass">왼쪽 추월</button><button data-preset="passR">오른쪽 추월</button><button data-preset="oncoming">맞은편</button><button data-preset="crossL">교차로 좌측</button><button data-preset="crossR">교차로 우측</button><button data-preset="over">고가도로</button><button data-preset="noise">도로 소음</button>
<button id="quietRun" aria-pressed="false">소리 출력</button><a href="#setH">상세 설정 ↓</a></nav>
<p id="msgPanel"></p>
<details id="detailsLive" class="card detailsLive"><summary><b>실시간 분석</b> 방향 단서와 음량 변화</summary></details>
<p class="cap"><span id="roadNote">""")
sub('\n}\n</script>\n<script type=module>',(r/'panel.js').read_text()+'\n}\n</script>\n<script type=module>')
sub('  const F = 64, chunk',"""  const speaker=a.createGain()
  speaker.gain.value=$('quietRun').getAttribute('aria-pressed')==='true'?0:1
  speaker.connect(a.destination);globalThis.driveOutput=speaker
  const F = 64, chunk""")
sub('sched, e, a.destination','sched, e, speaker')
sub('stop() { stopped = true; clearInterval(timer);','stop() { stopped = true; speaker.disconnect();if(globalThis.driveOutput===speaker)globalThis.driveOutput=null; clearInterval(timer);')
sub(" $('runClock').textContent=label;", """  const total=Math.ceil(dur||0)
  if(label.includes(':')&&total)label+=' / '+Math.floor(total/60)+':'+String(total%60).padStart(2,'0')
  if($('runClock').textContent!==label)$('runClock').textContent=label;""")
sub('아래에서 구급차 출발 차선을 고르고 출발을 눌러 보세요.','상황을 선택하고 시작을 눌러 주세요.')
sub('    $(\'sub\').textContent=\'\';',"""    $('sub').textContent='상황을 선택하고 시작을 눌러 주세요.';""")
sub("if (!r) { st.textContent = '대기 중';","""if (!r) {
    $('sBar').style.width='0%';for(const id of ['sScore','sSlope','sCenter','sSide'])$(id).textContent='–'
    sub.textContent='상황을 선택하고 시작을 눌러 주세요.'
    st.textContent = '대기 중';""")
sub('city.visible=!tun&&(rx==null||over)','city.visible=!tun&&(rx==null||!!over)')
sub('let inspect=false, dusk=true','let inspect=false, dusk=false')
sub("light.textContent='조명: 노을';light.setAttribute('aria-pressed','true')","light.textContent='조명: 주간';light.setAttribute('aria-pressed','false')")
sub('최종 목표와 지금 위치','개발 기록 · v24')
sub('방향 추적 평가','이전 방향 추적 평가 · v25')
sub('민기님이 정한 두 목표와 부가 목표','초기 설계 목표와 당시 시험 결과')
sub('도플러 · PEARL 3D','도플러 · 주행 시뮬레이터')
sub('사이렌으로 긴급차량을 알려주는 앱 · 프로토타입','긴급차량 감지 시뮬레이터')
sub('가장 가능성 높은 방향','표시 방향')
sub("st.textContent = r.score > 0.3 ? '확인 중…' : '사이렌 없음'", "st.textContent = r.score > 0.3 ? '확인 중…' : '사이렌 미감지'")
sub("let text='사이렌 감지   '+dir","let text='사이렌 감지   '+dir")

block(' for(const [name,tint,points,faces] of ','){\n  const geo=new T.BufferGeometry()', ' for(const [name,tint,points,faces] of '+(r/'shell.json').read_text())
sub('도플러 프로토타입 · 소리는 이 기기 밖으로 나가지 않아요','도플러 주행 시뮬레이터 · 실차 미검증<br>구급차 차체 형상 참고 모델 생성 · Tripo H2.5 / 표면 재구성 · Blender')
sub('new T.Fog(0xf7f8fa,38,210)','new T.Fog(0xf7f8fa,70,242)')
sub("fade.addColorStop(0,'rgba(248,250,253,.97)');fade.addColorStop(1,'rgba(248,250,253,0)')","fade.addColorStop(0,'rgba(248,250,253,.58)');fade.addColorStop(.58,'rgba(248,250,253,0)')")
sub("g.fillStyle='#17283c';g.textAlign='left'","""g.fillStyle='rgba(250,252,255,.89)';g.beginPath();g.roundRect(10,10,61,61,16);g.fill()
g.beginPath();g.roundRect(W-117,10,107,48,14);g.fill()
g.fillStyle='#17283c';g.textAlign='left'""")
sub('W<480?66:13','W<480?79:13')
sub('W<480?66:13','W<480?79:13')
sub('W<470?73:23','W<470?79:23')
sub('W-205','W-257');sub('W-205','W-257')
sub("const w=Math.min(356,W*.62,Math.max(125,W-257))","const w=W<480?Math.min(W*.71,252):Math.min(356,W*.62,Math.max(125,W-257))")
sub("Math.round(Math.min(356,W*.62,Math.max(125,W-257))*.24)","Math.round((W<480?Math.min(W*.71,252):Math.min(356,W*.62,Math.max(125,W-257)))*.24)")
sub('const driveZoom=inspect?1:.91','const driveZoom=inspect?1:.865')
sub("function pearl(){return clay('sedan',0xf5e9d8","function pearl(){return clay('sedan',0xf4f4f2")
sub('w*.902,b+h*.087','w*(tall?.94:.936),b+h*.087')
sub("X+=sg*smooth(.46,.94,u)*(.048*haunch*shoulder-.042*(1-haunch)-.07*belt)", "X+=sg*smooth(.46,.94,u)*(.023*haunch*shoulder-.008*(1-haunch)-.032*belt)")
sub('const shell=new T.Mesh(clayGeometry(type),finishes.get(col));',"""const geom=clayGeometry(type)
 if(!geom.attributes.color){
  const ps=geom.attributes.position,tones=[]
  const soften=x=>{let v=Math.max(0,Math.min(1,x));return v*v*(3-2*v)}
  for(let i=0;i<ps.count;i++){
   const x=Math.abs(ps.getX(i)),y=ps.getY(i),z=ps.getZ(i)
   const high=type==='sedan'?1.003:1.15, back=type==='sedan'?1.62:2.12
   const cap=(type==='suv'||type==='sedan')?soften((y-high)/.114)*soften((back-z)/.24)*soften((z+1.24)/.2):0
   const floor=.76+.24*soften((y-.16)/.6)
   tones.push(floor*(1-.41*cap),floor*(1-.32*cap),floor*(1-.245*cap))
  }
  geom.setAttribute('color',new T.Float32BufferAttribute(tones,3))
 }
 finishes.get(col).vertexColors=true
 const shell=new T.Mesh(geom,finishes.get(col));""")
sub("return { x, y, h: [s, 0] };","return { x, y, h:[s,0],s,travel:(v+vm)*idleS*s };")
sub('roll(obj,(q.x-', 'roll(obj,q.travel??(q.x-')
sub("const nav = rx != null && rx > 12 ?", "const nav = live&&G.cross&&!G.over&&Math.abs(G.myX(t+.1)-mx)<.025?['신호 대기','교차로 정지선 앞']:rx != null && rx > 12 ?")
sub("keep: '<path d=\"M12 20V5M7 10l5-5 5 5\"/><path d=\"M8 20h8\"/>'","""keep: '<path d="M5 17v-5a7 7 0 1 1 14 0v5M3 19h18M12 1v1M2 5l2 2M22 5l-2 2"/>'""")
sub('    const show = live && det && t-phBanT<5;', '    const show = live && det && t-phBanT<3.6;')
sub('    const d = new Date(); $p(\'phClock\').textContent = d.getHours()',"""    const d = new Date(); $p('phClock').textContent = String(d.getHours()).padStart(2,'0')""")
sub('  const g = mode === \'sim\' && simObj && simObj.geo, els = document.querySelectorAll(\'.dash\');',"""  if(globalThis.dopplerGL&&globalThis.useGL!==false)return
  const g = mode === 'sim' && simObj && simObj.geo, els = document.querySelectorAll('.dash');""")
sub('    show(cur, true, tNow); paintRoad(Math.max(0, tNow)); draw(results, Math.max(0, tNow), 0);',"""    show(cur, true, tNow); paintRoad(Math.max(0,tNow));
    if(tNow-lastChart>.15||tNow>=dur){lastChart=tNow;draw(results,Math.max(0,tNow),0)}""")
sub('  pump(); timer = setInterval(pump, 50);\n  const step',"""  pump(); timer = setInterval(pump, 50);
  let lastChart=-1
  const step""")
sub("  $('sSide').textContent = r.dir", "  $('sSide').textContent = !r.detected?'–':r.dir")
sub("    const q = $('pop')", "    const q = $('pop')") if "    const q = $('pop')" in s else None
sub('</style>',"""
.ph-ban{top:119px;transform:translateY(-7px);opacity:0;pointer-events:none}
.ph-ban.on{opacity:1;transform:none}
.ph-turn.keep{background:#be3045}
.ph-turn.keep .ph-ti{background:rgba(255,255,255,.14)}
.ph-tt{word-break:keep-all}
.ph-bt span{font-size:11px}
.cta:has(#msg){position:static;display:none}
#msgPanel{color:var(--ink)}
#demo .card.live .radar .hot .rl,#demo .card.live .radar .hot .rp{fill:var(--ink)}
#demo .radar .hot .wf{fill:#659cf0}
@media(max-width:470px){#driveTools button{font-size:11px;min-height:35px;padding:6px 9px}}
</style>""")

sub('    const ridge=this.geom?.length===2&&this.spd!=null&&DET.long?ridgeEvidence(this,t):null',"""    const sweep=this.geom?.length===2&&this.spd!=null&&DET.long?ridgeEvidence(this,t):null
    // Require independent tonal support. One brief swept peak in broadband
    // traffic or a horn transient alone must not latch the advisory.
    const ridge=frac>.165&&ton.length>=20?sweep:null""")
sub('if(t-(this.lastStrong??-100)>1.25&&!ridge)', 'if(t-(this.lastStrong??-100)>1.55&&!ridge)')
sub("Math.max(...this.trackState.move)<.66","Math.max(...this.trackState.move)<.59")
sub('    return { tracked, displayDir, ridge,',"""    if(tracked&&displayDir!=null&&dirNow[displayDir]<.53)displayDir=null
    return { tracked, displayDir, ridge,""")


# v26 continuation. Keep acoustic captures intact and mask only the live estimate.
sub("const $ = (id) => document.getElementById(id);", """function driveReading(reading, geo) {
  if (!reading?.detected || !geo?.cross) return reading;
  // Suppress both the arrow and raw sector probabilities, including on narrow screens.
  return {...reading, dir:null, displayDir:null, limited:true};
}
const $ = (id) => document.getElementById(id);""")
sub("const cur=current&&current.detected&&L.geo?.cross?{...current,displayDir:null,limited:true}:current;", "const cur=driveReading(current,L.geo);")
sub('교차로나 고가도로에서는 방향 오차가 커서 화살표를 숨깁니다. 아래 수치는 분석용입니다.', '교차로와 고가도로에서는 방향 오차가 커서 방향 표시를 보류해요.')
sub("const known = !r.dir && r.detected", "const known = !r.limited && !r.dir && r.detected")
sub("q.textContent = known ?", "q.textContent = r.limited ? '방향 판단 보류' : known ?")
sub("crumb.textContent=(label==='–'||!label)?'방향 대기':label", """crumb.textContent=(label==='–'||!label)?'방향 대기':label
  const radar=liveCard.querySelector('.radar')
  if(radar)radar.setAttribute('aria-label','사이렌 방향: '+crumb.textContent)""")
# The 12 m truck must stop before the near stop bar (10.76 m from the centre).
# Its position here is shared by the sound, occlusion model and visible truck.
sub("x0: cross ? 4 : 18 + 10 * rnd()", "x0: cross ? (cross.z ? 4 : -4) : 18 + 10 * rnd()")
# Selecting a different scenario invalidates the old stream immediately. Handle
# both the quick presets and the detailed lane controls through their owner.
sub("  document.querySelectorAll('[data-s]').forEach(x =>", """  if (scenario !== b.dataset.s || mode !== 'sim') {
    $('rewind').click();
    $('msg').textContent = '상황을 바꿨어요. 시작을 누르면 처음부터 달려요.';
  }
  document.querySelectorAll('[data-s]').forEach(x =>""")
sub("  if(livePaused) $('rewind').click()\n","")
sub("  $('rewind').onclick=()=>{\n    stopAll();show(null);setDuck(false);draw([],0,0)", """  $('rewind').onclick=()=>{
    stopAll();results=[];show(null);setDuck(false);draw([],0,0)""")
sub("const wasPlaying = raf && mode === 'sim'; place = next;", "const wasPlaying = place && hasDrive(); place = next;")
sub("if (wasPlaying) { stopAll();", "if (wasPlaying) { $('rewind').click();")
sub("function stopAll() {", """function hasDrive() {
  return mode === 'sim' && (raf || livePaused || $('play').disabled || results.length);
}
function stopAll() {""")
sub("  const [k, v] = b.dataset.o.split(':');", "  const before = simK();\n  const [k, v] = b.dataset.o.split(':');")
sub("  paintDir(null);\n  document.querySelectorAll(", "  if(before !== simK()) paintDir(null);\n  document.querySelectorAll(")
reset="if (raf && mode === 'sim') { stopAll(); setDuck(false); show(null); $('msg').textContent = '설정이 바뀌어서 멈췄어요. 다시 출발해 보세요.'; }"
replacement="if (hasDrive()) { $('rewind').click(); $('msg').textContent = '설정이 바뀌었어요. 시작을 누르면 처음부터 달려요.'; }"
assert s.count(reset)==3,s.count(reset)
sub(reset,replacement.replace('hasDrive()', 'before !== simK() && hasDrive()'))
s=s.replace(reset,replacement)
sub('<button data-preset="noise">도로 소음</button>', '<button data-preset="horn">경적만</button><button data-preset="noise">도로 소음</button>')
sub("@media(max-width:470px){#driveTools button{font-size:11px;min-height:35px;padding:6px 9px}}", """@media(max-width:799px){
 .stage>.scene #view3d{height:calc(100% - 56px)}
 #driveTools{bottom:9px;gap:4px;align-items:center;flex-wrap:nowrap}
 #driveTools button{padding:6px 8px;min-height:38px}
}
@media(max-width:470px){
 #driveTools button{font-size:11px;min-height:36px;padding:6px 8px}
 .quickPick{display:grid;grid-template-columns:repeat(2,minmax(0,1fr))}
 .quickPick button,.quickPick a{min-height:42px;justify-content:center;text-align:center;align-content:center}
 .card.live #state,.card.live #sub,.card.live #signalReadout{min-width:0;overflow-wrap:anywhere}
}
@media(max-width:375px){
 #driveTools button{padding:5px 4px;min-height:38px;white-space:normal;line-height:1.1}
}""")
sub("prepID++;$('play').disabled=false;$('play').textContent='출발';", "prepID++;$('play').disabled=false;$('play').textContent='시작';")
sub("  $('sScore').textContent = Math.round(r.score", """  if (!r.detected && mode === 'sim' && simObj?.geo?.over && r.since == null)
    sub.textContent='고가도로에서는 소리가 가려져 사이렌을 놓칠 수 있어요.';
  $('sScore').textContent = Math.round(r.score""")
sub("function setRoadSpeed() {", """$('optCancel').onchange=()=>{
  if(hasDrive()){
    $('rewind').click();
    $('msg').textContent='음악 처리 방식이 바뀌었어요. 시작을 누르면 처음부터 달려요.';
  }
};
function setRoadSpeed() {""")
sub('<section class="sec" aria-labelledby="trackReview">',"""<section class="sec" aria-labelledby="driveChecks">
 <div class="sech"><h2 id="driveChecks">사이렌 감지 점검 · v26</h2><p>저장한 합성 음원 240건 재분석</p></div>
 <div class="card">
 <div class="trackStats">
 <div>일반 도로 감지<strong>80 / 80</strong></div>
 <div>교차로 감지<strong>50 / 50</strong></div>
 <div>고가도로 감지<strong>26 / 50</strong></div>
 <div>경적·도로 소음 오경보<strong>0 / 60</strong></div>
 </div>
 <p class="note">사이렌이 있는 180건 중 156건에서 한 번 이상 감지했어요. 고가도로에서는 50건 중 24건을 놓쳤어요. 교차로와 고가도로에서는 방향을 표시하지 않아요.</p>
 <details><summary>집계 기준과 한계</summary>
 <p>같은 합성 음원을 다시 재생해 감지 여부를 건별로 셌어요. 경적만 있는 30건과 도로 소음만 있는 30건을 오경보 검사에 썼어요. 방향 정확도나 감지까지 걸린 시간은 이 수치에 포함되지 않아요.</p>
 <p>개발 중 사용한 사례를 포함한 회귀 점검이에요. 실제 도로에서의 성능이나 안전성을 입증하는 수치가 아니에요.</p>
 </details></div></section>
<section class="sec" aria-labelledby="trackReview">""")

# Keep the phone simulation visible when the document becomes narrow. On small
# screens the status and drive controls stay near the road, before the phone.
sub("@media(min-width:800px) and (max-width:1099px){.hero{grid-template-columns:minmax(0,1fr) 274px}.stage:not(.focus) .phone{display:none}.card.live{padding:15px}}", """@media(max-width:1099px){
 .hero{grid-template-columns:minmax(0,1fr)}
 .stage:not(.focus){--stage-height:clamp(462px,61svh,540px);height:var(--stage-height);flex-direction:row}
 .stage:not(.focus)>.phone{min-width:0;width:min(228px,calc(var(--stage-height)*.46))}
 .card.live{min-height:0;padding:15px}
}
@media(max-width:669px){
 .stage:not(.focus){display:contents}
 .stage:not(.focus)>.scene{grid-row:1;height:clamp(390px,61svh,540px);width:100%}
 .hero:has(>.stage:not(.focus))>.card.live{grid-row:2}
 .stage:not(.focus)>.phone{grid-row:3;justify-self:center;align-self:start;width:min(236px,100%);margin-block:4px 8px}
}""")
sub(" .stage:not(.focus) .phone{display:none}\n .stage:not(.focus){height:clamp(390px,61svh,540px)}\n", "")
sub(" .stage:not(.focus)>.scene{width:100%;flex:1 1 auto}\n", "")
sub("  if (typeof ResizeObserver !== 'undefined') new ResizeObserver(() => render(last.r, last.tv)).observe(cv);", """  if (typeof ResizeObserver !== 'undefined') {
    const onResize = new ResizeObserver(() => { if (!raf) render(last.r, last.tv); });
    onResize.observe(cv);
    if (PH?.cv) onResize.observe(PH.cv);
  }""")


# Presentation cleanup. Archive past comparisons and references separately;
# keep current synthesized evidence and limitations visible.
cut_a='<section class="sec" aria-labelledby="goalH">'
cut_b='<section class="sec" aria-labelledby="driveChecks">'
block(cut_a,'<footer>',"""<section class="sec" aria-labelledby="currentLimits">
  <div class="sech"><h2 id="currentLimits">현재 한계</h2></div>
  <div class="card">
    <ul class="lims">
      <li><b>고가도로</b>상판과 난간이 사이렌을 가려요. 합성 시험에서도 사이렌을 놓친 사례가 있었어요. 소리가 위에서 오는지 옆에서 오는지는 구분하지 않아요.</li>
      <li><b>교차로와 방향 추정</b>건물 반사와 가림으로 방향이 실제와 다르게 보일 수 있어 교차로·고가도로에서는 방향 표시를 보류해요. 일반 도로에서도 단서가 약하면 표시하지 않아요.</li>
      <li><b>휴대폰 거치와 창문</b>세로 거치한 2마이크는 좌우 구분이 약하고, 정차하면 차의 회전을 단서로 쓰기 어려워요. 열린 창문과 차 안 소음도 감지와 방향 추정에 영향을 줘요.</li>
      <li><b>기기·스피커에 따른 차이</b>마이크가 하나이거나 위치를 알 수 없는 기기, 스피커로 다시 들려주는 시험에서는 방향을 판단하지 않아요. 재생 음량과 주변 소음에 따라 감지가 늦거나 빠질 수 있어요.</li>
      <li><b>실차 미검증</b>차 안 소음은 실측 자료의 음량 수준만 참고해 합성했어요. 아직 실제 차에서 녹음해 성능이나 안전성을 검증하지 않았으므로 주행 판단에 쓰지 마세요.</li>
    </ul>
  </div>
</section>
""")
sub('표면 재구성 · Blender</footer>','표면 재구성 · Blender<br>차내 합성 소음 레벨 참고: <a href="https://doi.org/10.5281/zenodo.13594242">CAVEMOVE (Nikolaos Stefanakis 외)</a> · 평균값을 합성 설정에 반영 · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></footer>')
block('// ----- evaluation table -----','// ----- lane picker caption -----',"")
block("""$('benchRun').onclick = async () => {""",'// on/off choices are drawn',"")
block('// ----- Evaluation bench:','function simTruth(g, t)',"")
block('function summarize(rows) {','// v23: which mics a real device gives us',"")
# BENCH data, layout and interactive measurement are no longer public. Keep the
# exact old HTML in the project backup for archived evaluation reproduction.
(r/'v26.html').write_text(s)
