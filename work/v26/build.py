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


import re
# Final dashboard: the stage owns the road and interactive phone; the third
# panel owns every live reading. At narrower widths those three stay in order.
block("@media(min-width:1100px){.hero{grid-template-columns:minmax(0,1fr) 294px}}", "\n.ph-ban{top:119px", """#demo{grid-template-columns:minmax(0,1fr) clamp(266px,22vw,316px);align-items:stretch;gap:16px}
#demo .stage:not(.focus){display:flex;flex-direction:row;align-items:stretch;height:auto;min-height:var(--driveHeight)}
#demo .stage:not(.focus)>.phone{display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:9px;width:min(232px,calc(var(--driveHeight)*.43));min-width:0}
#demo .stage:not(.focus)>.scene{flex:1;min-width:0;height:auto;min-height:var(--driveHeight)}
#demo .phone .ph-frame{flex:none}
#demo .phone .lvbar.inl{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:7px 4px;width:100%;max-height:none;margin:0;padding:8px;background:var(--card);border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow)}
#demo .phone .lvbar.inl>span,#demo .phone .lvbar.inl .lvsep,#demo .phone .lvbar.inl #stop{display:none}
#demo .phone .lvbar.inl [data-lv]{padding:0 1px 3px;font-size:11px;line-height:1.25}
#demo .phone .lvbar.inl [data-lv]::after{margin-top:5px}
#demo .phone .lvbar.inl #play,#demo .phone .lvbar.inl #rewind{grid-column:span 2;width:100%;height:40px;min-height:40px;font-size:13px;border-radius:10px}
#demo .phone .lvbar.inl #routeProgress{grid-column:span 2;width:100%;margin:0}
#demo .phone .lvbar.inl #runClock{grid-column:span 2;min-width:0}
#demo .card.live{min-height:0;height:max-content;min-width:0;gap:2px;padding:18px}
#demo .card.live .panelHeading{margin:0 0 10px;font-size:14px;color:var(--sub);font-weight:750}
#demo .card.live .dirbox{margin:10px auto 0}
#demo .card.live .radar{width:clamp(142px,15.2vw,194px)}
#demo .card.live .lvbar.inl{margin:12px 0 0;padding:12px 0 0;border:0;border-top:1px solid var(--line);order:7}
#demo .card.live .detailsLive{margin:8px 0 0;background:var(--fill);padding:9px 11px;border-radius:12px;box-shadow:none}
#demo .detailsLive summary{font-size:13px;gap:6px}
#demo .detailsLive .stats{grid-template-columns:repeat(2,minmax(0,1fr));gap:6px;margin:8px 0 0}
#demo .detailsLive .stat{padding:7px 8px}
#demo .detailsLive .stat b{font-size:14px}
#demo .detailsLive .stat small{overflow-wrap:anywhere}
#demo .detailsLive #dirNote{font-size:12px;margin:7px 0 0}
#driveFacts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:8px 0 0}
#driveFacts div{padding:7px 9px 8px;border-radius:10px;background:var(--fill)}
#driveFacts dt{font-size:11px;font-weight:650;color:var(--sub)}
#driveFacts dd{margin:2px 0 0;font-size:15px;font-weight:700;font-variant-numeric:tabular-nums}
#demo .panelCaution{margin:8px 0 0;font-size:11px;line-height:1.45;color:var(--sub)}
#demo #duck:empty{display:none}
#demo #msgPanel:not(:empty){margin:4px 0 0;overflow-wrap:anywhere}
@media(max-width:1023px){
 #demo{grid-template-columns:minmax(0,1fr)}
 #demo .stage:not(.focus){height:auto;min-height:0;flex-direction:column;gap:14px}
 #demo .stage:not(.focus)>.scene{width:100%;height:clamp(390px,61svh,540px);min-height:0;flex:none}
 #demo .stage:not(.focus)>.phone{width:min(236px,100%);align-self:center;margin-block:3px 5px}
 #demo .card.live{display:grid;grid-template-columns:minmax(0,1fr) min(29vw,138px);gap:4px 12px;padding:14px}
 #demo .card.live .panelHeading{grid-area:1/1/2/3;margin-bottom:5px}
 #demo .card.live .signalHead{grid-area:2/1/3/2}
 #demo .card.live .dirbox{grid-area:2/2/3/3;margin:0}
 #demo .card.live .radar{width:100%}
 #demo .card.live .dirtxt{display:none}
 #demo .card.live #state{font-size:21px;min-height:0}
 #demo .card.live #signalReadout{gap:5px;flex-wrap:wrap;padding-top:6px;margin-top:6px}
 #demo .card.live #signalReadout strong{font-size:14px}
 #demo .card.live .lvbar.inl,#demo .card.live .detailsLive,#demo .card.live .panelCaution,#demo #msgPanel,#demo #duck{grid-column:1/-1}
}
@media(max-width:420px){#demo #driveFacts{gap:4px}#demo #driveFacts div{padding:5px}#demo #driveFacts dd{font-size:13px}}
""")
s=s.replace("#trackReview + p{line-height:1.5}\n","")
sub('  <div class="card live">\n    <p class="kick">지금 상태</p>', """  <div class="card live" role="region" aria-labelledby="liveTitle">
    <h2 id="liveTitle" class="panelHeading">실시간 판단</h2>
    <div class="signalHead">
    <p class="kick">지금 상태</p>""")
signal='<div id="signalReadout"><strong id="liveDir">방향 대기</strong><div>감지 점수 <b id="liveScore">–</b></div></div>'
sub('    '+signal+'\n','')
sub('    <div class="dirbox">',"""    """+signal+"""
    <dl id="driveFacts">
      <div><dt>내 차 속도</dt><dd id="driveSpeed">–</dd></div>
      <div><dt>구급차 거리 · 시뮬</dt><dd id="driveRange">–</dd></div>
    </dl>
    </div>
    <div class="dirbox">""")
sub('    <div id="duck"></div>\n  </div>',"""    <details id="detailsLive" class="detailsLive"><summary><b>판단 세부</b></summary></details>
    <p id="msgPanel"></p>
    <div id="duck"></div>
    <p class="panelCaution">실차 미검증 · 주행 판단에 사용하지 마세요.</p>
  </div>""")
i=s.index('<nav class="quickPick"');j=s.index('</nav>',i)+len('</nav>')
s=s[:i]+s[j:]
sub('<p id="msgPanel"></p>\n<details id="detailsLive" class="card detailsLive"><summary><b>실시간 분석</b> 방향 단서와 음량 변화</summary></details>\n<p class="cap"><span id="roadNote"></span> 도로 위 구급차는 시뮬레이션 속 실제 위치이고, 시스템이 추정한 방향은 칸별 확률로 보여 줘요.</p>', '<p id="roadNote" hidden></p>')
sub('<h2 id="setH">시뮬레이션 설정</h2>','<h2 id="setH">시뮬레이션 환경 설정</h2>')
sub('<div class="sech"><h2 id="anaH">소리 분석</h2><p>시간에 따라 들린 음과 음량</p></div>',"""<div class="sech soundHead"><div><h2 id="anaH">소리 분석</h2><p>시간에 따라 들린 음과 음량</p></div><button id="quietRun" aria-pressed="false" aria-label="시뮬레이션 소리 음소거">소리 출력</button></div>""")
block(" const lanes=document.querySelectorAll('[data-s]')"," $('quietRun').onclick=()=>{","")
s=re.sub(r"^[ \t]*[^\n{}]*\.quickPick[^\n]*\n","",s,flags=re.M)
sub(" .card.live #state,.card.live #sub,.card.live #signalReadout{min-width:0;overflow-wrap:anywhere}", """ .card.live #state,.card.live #sub,.card.live #signalReadout{min-width:0;overflow-wrap:anywhere}
""")
sub(".detailsLive{margin-top:18px}", """.soundHead{align-items:center;gap:12px}
#quietRun{flex:none;min-height:42px;padding:7px 12px;border:1px solid var(--line);border-radius:12px;background:var(--card);color:var(--ink);font-weight:650;cursor:pointer}
#quietRun[aria-pressed=true]{background:var(--blue-l);border-color:var(--blue);color:var(--blue-d)}
#driveTools button:focus-visible,#quietRun:focus-visible{outline:3px solid #47a2fd;outline-offset:2px}
.detailsLive{margin-top:18px}""")
block('<section class="sec" aria-labelledby="currentLimits">','<footer>',"")
sub("bar.classList.add('inl'); card.insertBefore(bar, card.firstChild);","bar.classList.add('inl'); (document.querySelector('#demo .phone') || card).appendChild(bar);")
# These used to mirror the same music/window switches in the bar. Retain the
# hidden music flag for the existing simulator, not another visible chooser.
begin='<div class="field row"><p class="lab">창문 열기</p>'
end='<div class="field row"><p class="lab">폰 방향</p>'
block(begin,end,'<input type="checkbox" id="optMusic" hidden>\n    ')
sub("ph.className = 'phone'; ph.setAttribute('aria-label',", "ph.className = 'phone'; ph.setAttribute('role', 'region'); ph.setAttribute('aria-label',")
sub("g.fillText(live?'주행 시뮬레이션':'3D 미리보기',W-18,29)", "g.fillText('리얼리티뷰',W-18,29)")
sub("function show(r, stereo, tView) {\n  const st", """function show(r, stereo, tView) {
  const t = Number.isFinite(tView) && tView >= 0 && mode === 'sim' && simObj?.live ? tView : null;
  const L = t == null ? null : simObj, path = L?.geo;
  const speed = L ? Math.max(0, Math.round(L.mySpd(t)*3.6))+' km/h' : '–';
  const range = path && $('play').textContent ? Math.round(simTruth(path,t).r)+' m' : '–';
  for (const [id,value] of [['driveSpeed',speed],['driveRange',range]]) {
    const e=$(id);if(e.textContent!==value)e.textContent=value;
  }
  const st""".replace("path && $('play').textContent","path"))


# Rendering is decoupled from acoustic occlusion. Shared street scenery stays
# the same; only instances occupying the at-grade cross-road footprint clear.
sub("for(let j=-4;j<28;j++){\nlet z=-j*8", "for(let j=-4;j<28;j++){\nconst rowStart=city.children.length;\nlet z=-j*8")
sub("}\n}\n}\nconst batches=new Map()", """}
for(let i=rowStart;i<city.children.length;i++){
 city.children[i].userData.streetZ=z;
 city.children[i].userData.streetHalf=j%2===0?7.63:1.4;
}
}
}
const batches=new Map()""")
block("city.clear()\nfor(const items of batches.values())","for(let j=-28;j<30;j++)for(let x of", """city.clear()
const streetTiles=[];
for(const items of batches.values()){
 const batch=new T.InstancedMesh(items[0].geometry,items[0].material,items.length*2);
 const records=[];
 items.forEach((obj,i)=>{
  obj.updateMatrix();
  const near=obj.matrix.clone(),far=near.clone();
  far.elements[14]-=256;
  batch.setMatrixAt(i,near);batch.setMatrixAt(i+items.length,far);
  records[i]={m:near,z:obj.userData.streetZ,half:obj.userData.streetHalf};
  records[i+items.length]={m:far,z:obj.userData.streetZ-256,half:obj.userData.streetHalf};
 });
 city.add(batch);const backRow=batch.clone();backRow.position.z=512;city.add(backRow);
 streetTiles.push({batch,records},{batch:backRow,records});
}
const streetMatrix=new T.Matrix4();
let lastStreetGap=Infinity;
function streetOpening(cross,rx){
 // Camera-relative crossing plus the recycled scenery origin leaves a fixed
 // local gap during a drive. Re-upload only changed instances, not the city.
 const gap=cross?Math.round((-rx-city.position.z)*20)/20:Infinity;
 if(gap===lastStreetGap)return;
 lastStreetGap=gap;
 for(const {batch,records} of streetTiles){
  const z=gap-batch.position.z;
  const hidden=batch.userData.hidden??=(new Uint8Array(records.length));
  let changed=false;
  records.forEach(({m,z:center,half},i)=>{
   const omit=+(Math.abs(center-z)<8.35+half);
   if(omit===hidden[i])return;
   hidden[i]=omit;
   if(omit){streetMatrix.copy(m);streetMatrix.elements[13]=-1000;batch.setMatrixAt(i,streetMatrix);}
   else batch.setMatrixAt(i,m);
   changed=true;
  });
  if(changed)batch.instanceMatrix.needsUpdate=true;
 }
}
""")
sub("city.visible=!tun&&(rx==null||!!over);tunnel.visible=!!tun", "city.visible=!tun;tunnel.visible=!!tun;streetOpening(junction.visible,rx)")
# Visual barriers retain their physical geometry and the acoustic model is not
# touched. Transparent objects must not write depth over the ambulance.
sub("let prev=null,sz=''", """const bridgeGlass=new T.MeshStandardMaterial({color:0x86bcd7,roughness:.24,metalness:.03,transparent:true,opacity:.23,depthWrite:false,depthTest:true});
const glassEdge=new T.MeshStandardMaterial({color:0x5a8198,roughness:.33,transparent:true,opacity:.53,depthWrite:false,depthTest:true});
let prev=null,sz=''""")
block("if(b.kind==='bld'&&Math.abs(x)>85)continue","if(b.kind==='pier'){","""if(b.kind==='bld')continue; // acoustic-only surfaces; use stable street art instead
let o=box(blocks,0x98acbe,x,b.z1+y/2,z,w,y,l);o.userData.wall=b.kind==='wall';o.userData.kind=b.kind;
o.receiveShadow=b.kind!=='para';
if(b.kind==='para'){
 o.material=bridgeGlass;o.renderOrder=6;
 const edge=box(blocks,0x748896,x,b.z2+.044,z,w,.085,l+.06);
 edge.material=glassEdge;edge.renderOrder=7;edge.userData.kind='paraEdge';
}
""")
sub("""if(b.kind==='para'){
box(blocks,0x748896,x,b.z2+.077,z,w,.145,l+.06)}
""","")
block("if(ws?.boxes?.some(b=>b.kind==='bld')){","blocks.position.z=rx!=null&&ws?ws.XI-rx:0","}\n")
# If hardware WebGL is unavailable, keep a stable seeded street in the 2D view
# too, and use the same local crossing gap and transparent railing.
sub("  function town(SC, dx, dy, X0, X1, objs, alpha, M) {","""  const fallbackStreet = Array.from({length:150},(_,i)=>{
    const n=(i>>1)-15,side=i%2?1:-1,x=n*16,y=side<0?-29:39;
    return {kind:'bld',x1:x-7.3,x2:x+7.3,y1:y-6,y2:y+6,z1:0,z2:12+6*Math.sin(2.48*n+side*5)};
  });
  function town(SC, dx, dy, X0, X1, objs, alpha, M, gap) {""")
sub("      if (b.kind !== 'bld') return;\n      const cutX", "      if (b.kind !== 'bld' || gap!=null && b.x1<gap+8.35 && b.x2>gap-8.35) return;\n      const cutX")
sub("if (SCg && !over && !quiet) town(SCg, sdx, my, X0, X1, objs, 1, M); // v24: every building of the town the sound is blocked and reflected by", "if (!tun && !quiet) town({boxes:fallbackStreet}, mx, my, X0, X1, objs, 1, M, cr&&!over?G.XI:null);")
sub("f.bias = b.kind === 'para' ? -0.4 : 0; F.push(f);","f.bias = b.kind === 'para' ? -0.4 : 0; if(b.kind==='para'){f.a=.27;f.col=[123,183,210];} F.push(f);")


# Leave the road canvas itself without badges, text, figures or controls.
block("  const tailView=new Image(),badge=", "  tailView.onload=", """  const tailView=new Image();
  globalThis.pearlFallback=()=>{globalThis.useGL=false;requestAnimationFrame(()=>globalThis.refreshDrive?.())};
""")
sub("내 차 뒤에서 본 도로: 내 차, 긴급차량, 다른 차와 추정 방향", "리얼리티뷰: 노을빛 도로와 차량")
s=re.sub(r'^[ \t]*[^\n{}]*#driveTools[^\n]*\n','',s,flags=re.M)
sub(" .stage>.scene #view3d{height:calc(100% - 56px)}", " .stage>.scene #view3d{height:100%}")
sub("    } else if (scene(r, tv)) mirror(r, tv);", "    } else scene(r, tv);")
sub("sub(0, 0, W0, h1, () => { if (scene(r, tv)) mirror(r, tv); });", "sub(0, 0, W0, h1, () => scene(r, tv));")
sub("    card(NOPOP ? null : ADV);\n","")
i=s.index("    if (ambAt && !M) {\n")
j=s.index("    return behind;",i)
s=s[:i]+s[j:]
block("    // where the system thinks the siren is: eight wedges","    // the things on the road, far ones first","")
sub("sky0: [246, 247, 249], sky1: [233, 235, 239], grd: [222, 225, 230]", "sky0: [141, 120, 173], sky1: [247, 192, 156], grd: [199, 176, 161]")
block("  const c = mk('div', 'mnv'", "  const sync = (attr, v)", "")
block("  if (bar.querySelectorAll) bar.querySelectorAll('[data-vm]')", "  const sir = document.querySelector", "")
sub("let inspect=false, dusk=false, lastDuskMode=null;", "let lastDuskMode=null;")
block("const sceneMode=document.getElementById?.('driveLight');","globalThis.dopplerGL=(", "")
block("const driveZoom=inspect?1:.865;", "roll(ego,paths?.ego?", """if(cam.zoom!==.865){cam.zoom=.865;cam.updateProjectionMatrix()}
cam.position.copy(eyeOffset);cam.lookAt(cameraAhead);
""")
sub("const useDusk=dusk&&!tun", "const useDusk=true; // fixed sunset; the tunnel still has its own practical lighting")
sub("ribbon.position.y=.042;route.add(ribbon)","ribbon.position.y=.042;ribbon.visible=false;route.add(ribbon)")
sub("o.rotation.x=-Math.PI/2;o.position.y=.062;scene.add(o);wedges.push(o)", "o.rotation.x=-Math.PI/2;o.position.y=.062;o.visible=false;scene.add(o);wedges.push(o)")
block("let d=result?.detected&&result.displayDir!=null?result.dir:null","r.render(scene,cam);","")
block("const label=inspect?'리얼리티뷰':'차량 확대'","}\nglobalThis.refreshDrive?.()","")


# Reframe only near the overpass. Looking a little higher and from farther back
# keeps both decks and the ambulance's roof in view without making the deck
# transparent or perturbing its simulated geometry.
sub("const back=over?8.9+compact*2.1:10.4+compact*2.55;", """const rise=over?Math.min(1,Math.max(0,(38-Math.abs(rx??38))/29)):0;
const bridgeFrame=rise*rise*(3-2*rise);
const back=10.4+compact*2.55+bridgeFrame*(10.3+compact*2.35);""")
sub("(over?5.0:7.8)+compact*.31", "7.8+compact*.31+bridgeFrame*(3.4+compact*.70)")
sub("cameraAhead.set(-Math.sin(yaw)*6.18,(over?.30:.53),-Math.cos(yaw)*6.18)", "cameraAhead.set(0,.53+bridgeFrame*2.45,-6.18-bridgeFrame*1.75)")


# On a bridge use the model's local contact patch only. It moves with the
# vehicle at the deck's height. A directional cast across both road levels
# produces the unrelated dark silhouette on the lower carriageway.
sub("o.rotation.x=-Math.PI/2;o.position.y=.047;p.add(o)", "o.rotation.x=-Math.PI/2;o.position.y=.047;o.userData.contactPatch=true;p.add(o)")
sub("place(ev,target[0],target[1]+my,h,target[2])", """place(ev,target[0],target[1]+my,h,target[2])
if(ev.userData.shadowOnDeck!==!!over){
 ev.userData.shadowOnDeck=!!over;
 ev.traverse(o=>{if(o.isMesh&&!o.material.transparent)o.castShadow=!over;});
}""")


block('<header class="appbar">','<section class="hero"',"")
sub('<body>\n<div class="wrap">','<body>\n<div class="wrap dashboardWrap">')
sub(':root{--driveHeight:clamp(518px,calc(100svh - 150px),720px)}',':root{--driveHeight:clamp(518px,calc(100svh - 55px),720px)}\n.dashboardWrap{padding-top:10px}')


# Visual-only roadside wall. The acoustic surface is still the original 4 m
# full-height box. Keep each tree and raised planter outside its outer edge.
sub("let tx=x+s*2.14\nbox(city,", "const treeStart=city.children.length;\nlet tx=x+s*2.14\nbox(city,")
sub("})\n","})\n") if False else None
sub("""mesh(city,foliage,dy>3?(seed>0?0x7da840:0x509555):(seed>0?0x4f812e:0x286b45),tx+dx,dy+seed*.53,z+dz).scale.set(r0,r0*(1.12+seed*.19),r0)}
}else{""", """mesh(city,foliage,dy>3?(seed>0?0x7da840:0x509555):(seed>0?0x4f812e:0x286b45),tx+dx,dy+seed*.53,z+dz).scale.set(r0,r0*(1.12+seed*.19),r0)}
let treeInner=Infinity;
for(let k=treeStart;k<city.children.length;k++){
 const o=city.children[k],g=o.geometry;if(!g.boundingBox)g.computeBoundingBox();
 const edge=s>0?g.boundingBox.min.x:g.boundingBox.max.x;
 treeInner=Math.min(treeInner,s*(o.position.x+o.scale.x*edge));
}
const tree={side:s,inner:treeInner};
for(let k=treeStart;k<city.children.length;k++)city.children[k].userData.wallTree=tree;
}else{""")
sub("half:obj.userData.streetHalf};","half:obj.userData.streetHalf,tree:obj.userData.wallTree};")
sub("half:obj.userData.streetHalf};","half:obj.userData.streetHalf,tree:obj.userData.wallTree};")
sub("""let lastStreetGap=Infinity;
function streetOpening(cross,rx){""", """let lastStreetGap=Infinity, lastWallRight=null,lastWallLeft=null;
function streetOpening(cross,rx,scene){""")
sub(""" if(gap===lastStreetGap)return;
 lastStreetGap=gap;
 for(const {batch,records} of streetTiles){""", """ const right=scene?.boxes?.find(b=>b.kind==='wall'&&b.side==='R');
 const left=scene?.boxes?.find(b=>b.kind==='wall'&&b.side==='L');
 const rEdge=right?-right.y1:null,lEdge=left?left.y2:null;
 if(gap===lastStreetGap&&rEdge===lastWallRight&&lEdge===lastWallLeft)return;
 lastStreetGap=gap;lastWallRight=rEdge;lastWallLeft=lEdge;
 for(const {batch,records} of streetTiles){""")
sub("""  const hidden=batch.userData.hidden??=(new Uint8Array(records.length));
  let changed=false;
  records.forEach(({m,z:center,half},i)=>{
   const omit=+(Math.abs(center-z)<8.35+half);
   if(omit===hidden[i])return;
   hidden[i]=omit;
   if(omit){streetMatrix.copy(m);streetMatrix.elements[13]=-1000;batch.setMatrixAt(i,streetMatrix);}
   else batch.setMatrixAt(i,m);
   changed=true;
  });""", """  const hidden=batch.userData.hidden??=(new Uint8Array(records.length));
  const shift=batch.userData.shift??=(new Float32Array(records.length));
  let changed=false;
  records.forEach(({m,z:center,half,tree},i)=>{
   const omit=+(Math.abs(center-z)<8.35+half);
   const edge=tree?.side===1?rEdge:tree?.side===-1?lEdge:null;
   // Keep a clear margin beyond the furthest acrylic or mounting rail.
   const dx=edge==null?0:tree.side*Math.max(0,edge+.44-tree.inner);
   if(omit===hidden[i]&&Math.abs(dx-shift[i])<1e-6)return;
   hidden[i]=omit;shift[i]=dx;
   streetMatrix.copy(m);
   streetMatrix.elements[12]+=dx;
   if(omit)streetMatrix.elements[13]=-1000;
   batch.setMatrixAt(i,streetMatrix);
   changed=true;
  });""")
sub("streetOpening(junction.visible,rx)","streetOpening(junction.visible,rx,ws)")
sub("let prev=null,sz=''", """const highwayGlass=new T.MeshStandardMaterial({color:0x8ebccc,roughness:.2,metalness:.015,transparent:true,opacity:.31,depthWrite:false,depthTest:true});
const steelPost=new T.MeshStandardMaterial({color:0x667883,roughness:.44,metalness:.28});
const wallPosts=[];
const postM=new T.Matrix4(),postP=new T.Vector3(),postQ=new T.Quaternion(),postS=new T.Vector3(.16,3.26,.16);
function makeHighwayWall(x){
 const base=box(blocks,0xaeb2b1,x,.337,-10,.54,.674,490);
 base.userData.kind='wallConcrete';base.receiveShadow=true;
 box(blocks,0xd0d1ca,x,.673,-10,.60,.07,490);
 const panel=box(blocks,0x7faebf,x,2.316,-10,.085,3.22,490);
 panel.material=highwayGlass;panel.renderOrder=6;panel.userData.kind='wallAcrylic';
 for(const ht of [.728,3.947]){
  const beam=box(blocks,0x6c829b,x,ht,-10,.19,ht>3?.086:.061,490);
  beam.material=steelPost;beam.userData.kind='wallFrame';
 }
 const span=new T.InstancedMesh(cube,steelPost,123);
 for(let i=0;i<span.count;i++){
  postP.set(x,2.314,(i-61)*4-10);postM.compose(postP,postQ,postS);span.setMatrixAt(i,postM);
 }
 span.userData.kind='wallPosts';blocks.add(span);wallPosts.push(span);
}
let prev=null,sz=''""")
sub("blocks.clear();prev=ws\nfor(let b", "blocks.clear();wallPosts.length=0;prev=ws\nfor(let b")
sub("if(b.kind==='wall'){l=490;z=-10}","if(b.kind==='wall'){makeHighwayWall(x);continue;}")
sub("if(b.kind==='wall')for(let ht of [.5,3.85]){let rail=box(blocks,0x6c829b,x,ht,z,w+.08,.14,l);rail.userData.wall=true}\n","")
sub("blocks.position.z=rx!=null&&ws?ws.XI-rx:0", "blocks.position.z=rx!=null&&ws?ws.XI-rx:0;for(const posts of wallPosts)posts.position.z=mx%4")
# Match the lightweight renderer's glass, concrete and steel vocabulary.
sub("'rgba(160,190,215,.5)'","'rgba(142,188,204,.31)'")
sub("""[X1, Y(yi), 0.6], [X0, Y(yi), 0.6]], 'rgba(150,158,166,.95)'""", """[X1, Y(yi), 0.674], [X0, Y(yi), 0.674]], 'rgba(174,178,177,.95)'""")


# A single spacing token defines outer padding and inter-panel gaps. In the
# desktop grid only the natural phone-plus-controls height drives the row.
sub(".dashboardWrap{padding-top:10px}", """.dashboardWrap{--dashboard-space:16px;width:100%;max-width:none;padding:var(--dashboard-space)}
.dashboardWrap>.sec{margin-block-start:var(--dashboard-space)}""")
sub("#demo{grid-template-columns:minmax(0,1fr) clamp(266px,22vw,316px);align-items:stretch;gap:16px}", "#demo{grid-template-columns:minmax(0,1fr) clamp(266px,22vw,316px);align-items:stretch;gap:var(--dashboard-space)}")
sub("#demo .stage:not(.focus){display:flex;flex-direction:row;align-items:stretch;height:auto;min-height:var(--driveHeight)}", "#demo .stage:not(.focus){display:grid;grid-template-columns:minmax(0,1fr) clamp(208px,17vw,232px);align-items:stretch;gap:var(--dashboard-space);height:auto;min-height:0}")
sub("#demo .stage:not(.focus)>.phone{display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:9px;width:min(232px,calc(var(--driveHeight)*.43));min-width:0}", "#demo .stage:not(.focus)>.phone{display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:var(--dashboard-space);width:100%;min-width:0}")
sub("#demo .stage:not(.focus)>.scene{flex:1;min-width:0;height:auto;min-height:var(--driveHeight)}", "#demo .stage:not(.focus)>.scene{min-width:0;height:auto;min-height:0}")
sub("#demo .card.live{min-height:0;height:max-content;min-width:0;gap:2px;padding:18px}", "#demo .card.live{height:0;min-height:100%;min-width:0;gap:2px;padding:var(--dashboard-space);overflow:auto;align-self:stretch}")
sub("#demo .panelCaution{margin:8px 0 0;", "#demo .panelCaution{margin:auto 0 0;padding-top:8px;")
sub("#demo .stage:not(.focus){height:auto;min-height:0;flex-direction:column;gap:14px}", "#demo .stage:not(.focus){height:auto;min-height:0;grid-template-columns:minmax(0,1fr)}")
sub("#demo .stage:not(.focus)>.phone{width:min(236px,100%);align-self:center;margin-block:3px 5px}", "#demo .stage:not(.focus)>.phone{width:min(236px,100%);justify-self:center;align-self:start;margin:0}")
sub("#demo .card.live{display:grid;grid-template-columns:minmax(0,1fr) min(29vw,138px);gap:4px 12px;padding:14px}", "#demo .card.live{height:auto;min-height:0;overflow:visible;display:grid;grid-template-columns:minmax(0,1fr) min(29vw,138px);gap:4px 12px;padding:var(--dashboard-space)}")


# Narrow-but-usable widths: road spans both columns; the actual phone including
# the single drive controls sits to the left of the live readout.
sub(" .stage>.scene #view3d{height:100%}", " .stage>.scene #view3d{height:100%}")
a='</style><script>new MutationObserver'
i=s.index(a)
s=s[:i]+"""@media (min-width:390px) and (max-width:1023px){
 #demo{grid-template-columns:clamp(160px,43%,236px) minmax(0,1fr)}
 #demo .stage:not(.focus){display:contents}
 #demo .stage:not(.focus)>.scene{grid-column:1/-1;grid-row:1}
 #demo .stage:not(.focus)>.phone{grid-column:1;grid-row:2;width:100%;justify-self:stretch;align-self:start}
 #demo .card.live{display:flex;grid-column:2;grid-row:2;align-self:stretch;min-width:0;overflow-wrap:anywhere}
 #demo .card.live .dirbox{min-width:0;width:min(100%,170px);margin:8px auto 0}
 #demo .card.live #sub{min-height:0}
}
@media (min-width:390px) and (max-width:479px){
 #demo .phone .lvbar.inl{grid-template-columns:repeat(2,minmax(0,1fr))}
 #demo .phone .lvbar.inl [data-lv]{min-height:44px}
 #demo .phone .lvbar.inl #play,#demo .phone .lvbar.inl #rewind,#demo .phone .lvbar.inl #routeProgress,#demo .phone .lvbar.inl #runClock{grid-column:auto;min-width:0}
 #demo .phone .lvbar.inl #play,#demo .phone .lvbar.inl #rewind{min-height:44px}
 #demo .phone .lvbar.inl #runClock{font-size:10px;white-space:nowrap}
 #demo .card.live{padding:12px}
 #demo .card.live .panelHeading{font-size:14px}
 #demo .card.live #signalReadout{font-size:12px}
 #demo .phone .ph-frame{padding:6px;border-radius:29px}
 #demo .phone .ph-screen{border-radius:23px}
 #demo .phone .ph-status{height:30px;font-size:10px}
 #demo .phone .ph-island{top:6px;height:14px;width:28%}
 #demo .phone .ph-icons{gap:4px;transform:scale(.74);transform-origin:right center}
 #demo .phone .ph-turn{top:32px;left:6px;right:6px;gap:5px;padding:6px;border-radius:11px}
 #demo .phone .ph-ti{flex-basis:25px;height:25px;border-radius:7px}
 #demo .phone .ph-ti svg{width:17px;height:17px}
 #demo .phone .ph-tt b,#demo .phone .ph-bt b{font-size:11px}
 #demo .phone .ph-tt span,#demo .phone .ph-bt span{font-size:10px}
 #demo .phone .ph-ban{top:98px;left:6px;right:6px;gap:5px;padding:5px;border-radius:11px}
 #demo .phone .ph-ban small{font-size:9px}
 #demo .phone .ph-appi{flex-basis:20px;height:20px;border-radius:6px}
 #demo .phone .ph-bot{bottom:18px}
 #demo .phone .ph-spd{flex-basis:43px;height:43px}
 #demo .phone .ph-spd b{font-size:15px}
 #demo .phone .ph-home{width:66px;height:4px}
}
"""+s[i:]


# Presentation only. Stack labels using actual inner card width, not the
# viewport alone. Buttons grow and wrap; body clipping does not hide controls.
i=s.index('</style><script>new MutationObserver')
s=s[:i]+"""
.dashboardWrap{--dash-card-radius:20px;--dash-inner:16px}
.dashboardWrap .card,.dashboardWrap .scene{border-radius:var(--dash-card-radius)}
.dashboardWrap>.sec>.sech{margin:0 0 10px;align-items:center;gap:5px var(--dashboard-space)}
.dashboardWrap>.sec .sech h2{font-size:clamp(19px,2.2vw,24px);line-height:1.3}
.dashboardWrap>.sec .sech p{font-size:13px;line-height:1.45;color:var(--sub);overflow-wrap:anywhere}
.dashboardWrap>.sec .cols,.dashboardWrap>.sec .ana{display:grid;gap:var(--dashboard-space);align-items:start}
.dashboardWrap>.sec .cols>.card,.dashboardWrap>.sec .ana{padding:var(--dash-inner);min-inline-size:0;max-inline-size:100%}
.dashboardWrap>.sec .cols>.card,.dashboardWrap .ana>div:last-child{container-type:inline-size}
.dashboardWrap>.sec h3{min-inline-size:0;margin:0 0 14px;padding:0;font-size:17px;gap:8px;overflow-wrap:anywhere}
.dashboardWrap>.sec h3 .ico{width:30px;height:30px}
.dashboardWrap>.sec .field.row{grid-template-columns:minmax(0,100px) minmax(0,1fr);gap:7px 12px}
.dashboardWrap>.sec .field+.field,.dashboardWrap>.sec .field.row+.field.row,.dashboardWrap>.sec input[hidden]+.field{margin-top:var(--dashboard-space)}
.dashboardWrap>.sec .field.row>.lab{min-inline-size:0;font-size:13px;margin:0;text-align:left;word-break:keep-all;overflow-wrap:anywhere}
.dashboardWrap>.sec .field .help,.dashboardWrap #placeNow{margin:0;font-size:12px;color:var(--sub);line-height:1.5;word-break:keep-all;overflow-wrap:anywhere}
.dashboardWrap>.sec .field>.seg{min-inline-size:0;max-inline-size:100%;display:grid;grid-auto-flow:row;grid-template-columns:repeat(auto-fit,minmax(min(62px,100%),1fr));gap:4px;padding:4px}
.dashboardWrap>.sec .field .seg button,.dashboardWrap>.sec .field .src>*{white-space:normal;overflow:visible;overflow-wrap:anywhere;word-break:keep-all;height:auto;min-height:44px;padding:6px;font-size:13px;line-height:1.3;text-align:center}
.dashboardWrap>.sec .field .src{min-inline-size:0;max-inline-size:100%;grid-template-columns:repeat(auto-fit,minmax(min(92px,100%),1fr));margin:0}
.dashboardWrap>.sec .chartwrap{border-radius:14px;margin:0;padding:10px}
.dashboardWrap #tl{width:100%;height:clamp(177px,33vh,255px)}
.dashboardWrap .legend{margin:8px 0 0;column-gap:11px;overflow-wrap:anywhere}
.dashboardWrap footer{padding:var(--dashboard-space) 0 0;line-height:1.65;overflow-wrap:anywhere}
#demo .panelCaution{display:block;align-self:stretch;min-inline-size:0;width:100%;padding:8px 0 0;line-height:1.5;white-space:normal;overflow-wrap:anywhere;word-break:keep-all}
.dashboardWrap .lp-x>button,.dashboardWrap .lp-over,.dashboardWrap .ln{white-space:normal;overflow-wrap:anywhere;word-break:keep-all}
@container (max-width:355px){
 .dashboardWrap>.sec .field.row{grid-template-columns:minmax(0,1fr);align-items:start}
 .dashboardWrap>.sec .field.row>.lab .unit{display:inline;margin:0 0 0 4px}
}
@media (max-width:420px){
 .dashboardWrap>.sec .field.row{grid-template-columns:minmax(0,1fr);align-items:start}
 .dashboardWrap>.sec .field.row>.lab .unit{display:inline;margin:0 0 0 4px}
 .dashboardWrap>.sec .sech p{font-size:12px}
}
"""+s[i:]
sub("창문·음악은 달리는 중에도 바로 바뀌고, 나머지는 다음 출발부터 적용돼요", "창문과 음악은 휴대폰 아래에서 주행 중에도 바꿀 수 있어요.")
sub("빼고 들으면 폰이 아는 음악 신호를 지워 사이렌만 남겨요.", "시뮬레이터에서 재생한 음악을 분석에서 빼요.")
sub("줄이고 알림을 고르면 음악을 15%로 줄이고 팝업을 띄워요.", "사이렌을 감지하면 음악을 15%로 줄여요.")
sub('달리며 들린 소리가 곧 엔진이 판단한 소리예요. 저장한 ZIP을 풀어 WAV를 다른 기기 스피커로 틀고 이 폰에서 마이크를 켜면, 시작 신호에 맞춰 시뮬 판단과 비교해 보여줘요.', 'ZIP 안의 WAV를 다른 기기에서 틀고 마이크를 켜면 판단을 비교할 수 있어요.')


# Keep both intentional listening modes. In the mixed playback variant the app
# now judges the exact same virtual microphone samples as the music-off drive.
# The ambient bus includes all road audio, not labels/ground truth. Same 50 Hz
# microphone chain and same sample limiter as raw playback. The default NLMS
# input, detector, real microphone, imported files and audio output stay intact.
sub("CH[k][i] = hpRun(hcf, hsC[k], v);","CH[k][i] = clip(hpRun(hcf, hsC[k], v));")
sub("get sig() { return canc ? CL : mix.MIC; }","get sig() { return canc ? CL : mix.CH; }")
sub("    const S = canc ? CL : mix.MIC;\n    for (let g = 0;", "    const S = canc ? CL : mix.CH;\n    for (let g = 0;")
block("      // v15: the speaker plays exactly","      if (canc && e2 > cDone)", """      // Playback is still raw in mixed mode and reference-cleaned in the
      // default mode. The analyzed audio can be downloaded independently.
""")
sub("시뮬레이터에서 재생한 음악을 분석에서 빼요.","‘섞어 듣기’에는 음악이 들려요. 감지는 음악이 섞이기 전 도로 소리로 해요.")
sub("ZIP 안의 WAV를 다른 기기에서 틀고 마이크를 켜면 판단을 비교할 수 있어요.", "판단에 쓰인 소리를 저장해요. ZIP 안의 WAV를 다른 기기에서 틀고 마이크로 비교할 수 있어요.")
sub("typeof lv !== 'undefined' && lv.gM ? ' · 음악 소리를 줄였어요'", "typeof lv !== 'undefined' && lv.gM && ducked ? ' · 음악 소리를 줄였어요'")


# The tunnel ceiling's underside is 7.06 m. The normal elevated chase camera
# sat outside the tunnel and rendered a large, featureless roof. Lower only
# the view inside the tunnel and preserve all road/vehicle/audio geometry.
sub("eyeOffset.set(Math.sin(yaw)*back,7.8+compact*.31+bridgeFrame*(3.4+compact*.70),Math.cos(yaw)*back).add(worldCenter);", """const cameraHeight=tun?5.15+Math.min(.38,compact*.22):7.8+compact*.31+bridgeFrame*(3.4+compact*.70);
eyeOffset.set(Math.sin(yaw)*back,cameraHeight,Math.cos(yaw)*back).add(worldCenter);""")

# Reuse the existing tunnel impulse tail for road sound and horns when the
# tunnel is active even without a siren; never enable tunnel sound at a crossing.
sub("if (o.tunnel && lane) for (const arr of PST", "if (o.tunnel && (lane || kind === 'horn' || kind === 'noise')) for (const arr of PST")


# Canvas fallback only: close the tunnel above the existing sidewalls.
# The WebGL branch returns before this block; acoustics are not affected.
sub("""    if (tun) { sideWall(RD.yR - 0.6, 6.5, 'rgba(120,130,142,.92)'); sideWall(RD.yL + 0.6, 6.5, 'rgba(120,130,142,.92)');""",
"""    if (tun) {
      const tunnelRoof = TUN.h + .06;
      sideWall(RD.yR - 0.6, tunnelRoof, 'rgba(108,117,132,.97)');
      sideWall(RD.yL + 0.6, tunnelRoof, 'rgba(108,117,132,.97)');
      if (!TOP) {
        const lo=Y(RD.yR-1.2), hi=Y(RD.yL+1.2);
        poly([[X0,lo,tunnelRoof],[X1,lo,tunnelRoof],[X1,hi,tunnelRoof],[X0,hi,tunnelRoof]],'rgba(72,75,89,1)');
        for (let x=X0-ph;x<X1;x+=14) for (const y of [RD.yR+3.7,RD.yL-3.7]) {
          const len=Math.min(x+5.8,X1),z=tunnelRoof-.035;
          poly([[x,Y(y-.115),z],[len,Y(y-.115),z],[len,Y(y+.115),z],[x,Y(y+.115),z]],'rgba(247,233,198,.95)');
        }
      }""")


# Replay validated private Site v13–v29 edits, preserving the native font link.
import json as _json, re as _re, hashlib as _hashlib
def _sha(x): return _hashlib.sha256(x.encode()).hexdigest()
_rev=_json.loads((r/'reconnect-v17'/'site-v29-edits.json').read_text())
_font=_re.search(r'<link rel="stylesheet" href="https://cdn[.]jsdelivr[.]net/[^"]+">',s)
assert _font, "Native stylesheet link missing"
_before=s[:_font.start()]
_clean=s[:_font.start()]+s[_font.end():]
assert _sha(_clean)==_rev['base'], "Pre-v17 source changed; regenerate the checked delta rather than applying it blindly"
_lines=_clean.splitlines(keepends=True)
for _a,_b,_new in reversed(_rev['edits']):
    _lines[_a:_b]=[_new]
_clean=''.join(_lines)
assert _sha(_clean)==_rev['output'] and _clean.startswith(_before)
s=_clean[:len(_before)]+_font.group()+_clean[len(_before):]

# Local simulator interface, after the preserved v29 rendering and engine.
import sys as _sys
_sys.path.insert(0, str(r.parent.joinpath('design30').resolve()))
from compose import render as _compose_interface
s=_compose_interface(s)
_sys.path.insert(0,str(r.parent.joinpath('design31').resolve()))
from upgrade import render as _upgrade_view
s=_upgrade_view(s)
_sys.path.insert(0,str(r.parent.joinpath('motion32').resolve()))
from install import apply as _motion
s=_motion(s)
_sys.path.insert(0,str(r.parent.joinpath('nav34').resolve()))
from restore import apply as _nav
s=_nav(s)
_sys.path.insert(0,str(r.parent.joinpath('nav35').resolve()))
from build_nav import apply as _navigation
s=_navigation(s)
_sys.path.insert(0,str(r.parent.joinpath('sync36').resolve()))
from fix import apply as _sync_view
s=_sync_view(s)
_sys.path.insert(0,str(r.parent.joinpath('polish37').resolve()))
from build_view import apply as _finish_ui
s=_finish_ui(s)
_sys.path.insert(0,str(r.parent.joinpath('ui38').resolve()))
from build38 import apply as _dashboard
s=_dashboard(s)
_sys.path.insert(0,str(r.parent.joinpath('review39').resolve()))
from build39 import apply as _replay39
s=_replay39(s)
_sys.path.insert(0,str(r.parent.joinpath('nav40').resolve()))
from nav40 import apply as _navigation40
s=_navigation40(s)
_sys.path.insert(0,str(r.parent.joinpath('clay41').resolve()))
from clay41 import apply as _clay41
s=_clay41(s)
_sys.path.insert(0,str(r.parent.joinpath('final42').resolve()))
from final42 import apply as _final42
s=_final42(s)
_sys.path.insert(0,str(r.parent.joinpath('refine43').resolve()))
from refine43 import apply as _refine43
s=_refine43(s)
_sys.path.insert(0,str(r.parent.joinpath('nav44').resolve()))
from nav44 import apply as _nav44
s=_nav44(s)
_sys.path.insert(0,str(r.parent.joinpath('auto45').resolve()))
from auto45 import apply as _auto45
s=_auto45(s)
_sys.path.insert(0,str(r.parent.joinpath('city46').resolve()))
from city46 import apply as _city46
s=_city46(s)
_sys.path.insert(0,str(r.parent.joinpath('light47').resolve()))
from light47 import apply as _light47
s=_light47(s)
_sys.path.insert(0,str(r.parent.joinpath('qa48').resolve()))
from qa48 import apply as _qa48
s=_qa48(s)
_sys.path.insert(0,str(r.parent.joinpath('weak49').resolve()))
from weak49 import apply as _weak49
s=_weak49(s)
_sys.path.insert(0,str(r.parent.joinpath('weak50').resolve()))
from weak50 import apply as _weak50
s=_weak50(s)
_sys.path.insert(0,str(r.parent.joinpath('extract52').resolve()))
from extract52 import apply as _extract52
s=_extract52(s)
_sys.path.insert(0,str(r.parent.joinpath('bridge55').resolve()))
from bridge55 import apply as _bridge55
s=_bridge55(s)
_sys.path.insert(0,str(r.parent.joinpath('yelp53').resolve()))
from yelp53 import apply as _yelp53
s=_yelp53(s)
_sys.path.insert(0,str(r.parent.joinpath('all56').resolve()))
from all56 import apply as _all56
s=_all56(s)
_sys.path.insert(0,str(r.parent.joinpath("corner57").resolve()))
from corner57 import apply as _corner57
s=_corner57(s)
_sys.path.insert(0,str(r.parent.joinpath("return58").resolve()))
from return58 import apply as _return58
s=_return58(s)
_sys.path.insert(0,str(r.parent.joinpath("review59").resolve()))
from review59 import apply as _review59
s=_review59(s)
_sys.path.insert(0,str(r.parent.joinpath("arch60").resolve()))
from arch60 import apply as _arch60
s=_arch60(s)
_sys.path.insert(0,str(r.parent.joinpath("scene61").resolve()))
from scene61 import apply as _scene61
s=_scene61(s)
_sys.path.insert(0,str(r.parent.joinpath("light62").resolve()))
from light62 import apply as _light62
s=_light62(s)
_sys.path.insert(0,str(r.parent.joinpath("speed63").resolve()))
from speed63 import apply as _speed63
s=_speed63(s)
_sys.path.insert(0,str(r.parent.joinpath("motion64").resolve()))
from motion64 import apply as _motion64
s=_motion64(s)
_sys.path.insert(0,str(r.parent.joinpath("camera65").resolve()))
from camera65 import apply as _camera65
s=_camera65(s)
_sys.path.insert(0,str(r.parent.joinpath("light66").resolve()))
from light66 import apply as _light66
s=_light66(s)
_sys.path.insert(0,str(r.parent.joinpath("nav67").resolve()))
from nav67 import apply as _nav67
s=_nav67(s)
_sys.path.insert(0,str(r.parent.joinpath("city68").resolve()))
from city68 import apply as _city68
s=_city68(s)
_sys.path.insert(0,str(r.parent.joinpath("flow69").resolve()))
from flow69 import apply as _flow69
s=_flow69(s)
_sys.path.insert(0,str(r.parent.joinpath("yield70").resolve()))
from yield70 import apply as _yield70
s=_yield70(s)
_sys.path.insert(0,str(r.parent.joinpath("stable71").resolve()))
from stable71 import apply as _stable71
s=_stable71(s)
_sys.path.insert(0,str(r.parent.joinpath("ui72").resolve()))
from ui72 import apply as _ui72
s=_ui72(s)
_sys.path.insert(0,str(r.parent.joinpath("return74").resolve()))
from return74 import apply as _return74
s=_return74(s)
_sys.path.insert(0,str(r.parent.joinpath("model75").resolve()))
from model75 import apply as _model75
s=_model75(s)
_sys.path.insert(0,str(r.parent.joinpath("ui75").resolve()))
from ui75 import apply as _ui75
s=_ui75(s)
_sys.path.insert(0,str(r.parent.joinpath("scene76").resolve()))
from scene76 import apply as _scene76
s=_scene76(s)
_sys.path.insert(0,str(r.parent.joinpath("ui76").resolve()))
from ui76 import apply as _ui76
s=_ui76(s)
_sys.path.insert(0,str(r.parent.joinpath("real77").resolve()))
from real77 import apply as _real77
s=_real77(s)
_sys.path.insert(0,str(r.parent.joinpath("real78").resolve()))
from real78 import apply as _real78
s=_real78(s)
_sys.path.insert(0,str(r.parent.joinpath("daegu79").resolve()))
from daegu79 import apply as _daegu79
s=_daegu79(s)
_sys.path.insert(0,str(r.parent.joinpath("street80").resolve()))
from street80 import apply as _street80
s=_street80(s)
_sys.path.insert(0,str(r.parent.joinpath("cars81").resolve()))
from cars81 import apply as _cars81
s=_cars81(s)
_sys.path.insert(0,str(r.parent.joinpath("scene82").resolve()))
from scene82 import apply as _scene82
s=_scene82(s)
_sys.path.insert(0,str(r.parent.joinpath("ui83").resolve()))
from ui83 import apply as _ui83
s=_ui83(s)
_sys.path.insert(0,str(r.parent.joinpath("light84").resolve()))
from light84 import apply as _light84
s=_light84(s)
_sys.path.insert(0,str(r.parent.joinpath("ui85").resolve()))
from ui85 import apply as _ui85
s=_ui85(s)
_sys.path.insert(0,str(r.parent.joinpath("scene86").resolve()))
from scene86 import apply as _scene86
s=_scene86(s)
_sys.path.insert(0,str(r.parent.joinpath("shops87").resolve()))
from shops87 import apply as _shops87
s=_shops87(s)
_sys.path.insert(0,str(r.parent.joinpath("ui88").resolve()))
from ui88 import apply as _ui88
s=_ui88(s)
_sys.path.insert(0,str(r.parent.joinpath("folk89").resolve()))
from folk89 import apply as _folk89
s=_folk89(s)
_sys.path.insert(0,str(r.parent.joinpath("dusk90").resolve()))
from dusk90 import apply as _dusk90
s=_dusk90(s)
_sys.path.insert(0,str(r.parent.joinpath("town91").resolve()))
from town91 import apply as _town91
s=_town91(s)
_sys.path.insert(0,str(r.parent.joinpath("cast92").resolve()))
from cast92 import apply as _cast92
s=_cast92(s)
_sys.path.insert(0,str(r.parent.joinpath("wet93").resolve()))
from wet93 import apply as _wet93
s=_wet93(s)
_sys.path.insert(0,str(r.parent.joinpath("replay95").resolve()))
from replay95 import apply as _replay95
s=_replay95(s)
_sys.path.insert(0,str(r.parent.joinpath("load96").resolve()))
from load96 import apply as _load96
s=_load96(s)
_sys.path.insert(0,str(r.parent.joinpath("cross97").resolve()))
from cross97 import apply as _cross97
s=_cross97(s)
_sys.path.insert(0,str(r.parent.joinpath("shade98").resolve()))
from shade98 import apply as _shade98
s=_shade98(s)
_sys.path.insert(0,str(r.parent.joinpath("wet99").resolve()))
from wet99 import apply as _wet99
s=_wet99(s)
_sys.path.insert(0,str(r.parent.joinpath("fit100").resolve()))
from fit100 import apply as _fit100
s=_fit100(s)
_sys.path.insert(0,str(r.parent.joinpath("flat101").resolve()))
from flat101 import apply as _flat101
s=_flat101(s)
_sys.path.insert(0,str(r.parent.joinpath("level102").resolve()))
from level102 import apply as _level102
s=_level102(s)
_sys.path.insert(0,str(r.parent.joinpath("dusk103").resolve()))
from dusk103 import apply as _dusk103
s=_dusk103(s)
_sys.path.insert(0,str(r.parent.joinpath("sound105").resolve()))
from sound105 import apply as _sound105
s=_sound105(s)
_sys.path.insert(0,str(r.parent.joinpath("load104").resolve()))
from load104 import apply as _load104,pack as _pack104
s=_load104(s)
# 검사용: 큰 자료를 떼어 내기 전의 글. 3D 코드를 통째로 돌려 보는 검사가 읽는다
(r/'plain.html').write_text(s)
s=_pack104(s)
(r/'v26.html').write_text(s)
