from patch import *
s=patch((base/'original/index.html').read_text())
def read(n):return (base/n).read_text()
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b,1)
def block(a,b,v):
 global s
 i=s.index(a);j=s.index(b,i);s=s[:i]+v+s[j:]
sub('class SirenAnalyzer {', read('trace.js')+read('features.js')+read('track.js').replace('__MODEL__',read('t1.json'))+'\nclass SirenAnalyzer {')
sub('    return { windy, t, f:',read('hooks')+'    return { tracked, displayDir, windy, t, f:')
sub('dirWhy: dirNow ?', "dirWhy: tracked?'track':dirNow ?")
sub('function dirNoteTxt(why) {',"""function dirNoteTxt(why) {
  if(why==='track')return '최근 3.65초의 소리 변화와 마이크 간 시간차를 함께 봅니다. 같은 방향이 세 번 연속 우세할 때 주행 화면에 표시합니다.';""")
sub('  const why = r.dirWhy,',"""  if(r.tracked){w('jFBw','두 마이크의 시간차와 음색');w('jLRw','시간에 따른 방향 단서 변화');w('jMotw','음량과 주파수 변화 추정');return}
  const why = r.dirWhy,""")
sub("r.dir ? (() => { const b = topSec(r.dir);", "r.dir && r.displayDir==null ? '확인 중' : r.dir ? (() => { const b = r.displayDir;")
sub('const known = r.detected && stereo','const known = !r.dir && r.detected && stereo')
sub('if (r.detected && r.dir) {\n    const b = topSec(r.dir),','if (r.detected && r.dir && r.displayDir!=null) {\n    const b = r.displayDir,')
sub('let d=result?.detected&&result.dir','let d=result?.detected&&result.displayDir!=null?result.dir:null')
sub('o.visible=!!d&&d[i]>.09','o.visible=!!d&&i===result.displayDir')
sub('const best=d&&Math.max(...d),i=d?d.indexOf(best):-1','const i=result.displayDir??-1')
s=s.replace('d = r && r.detected && r.dir;', 'd = r && r.detected && r.displayDir!=null ? r.dir : null;')
sub('if (me && d) for (let kk = 0; kk < 8; kk++) {','if (me && d) for (let kk = 0; kk < 8; kk++) { if(kk!==r.displayDir)continue;')
sub("const G = mode === 'sim' && simObj && simObj.geo, live","const G = mode === 'sim' && simObj && (simObj.driveScene||simObj.geo), live")
sub('    if (det && !phDet)', '    if(!det)phDet=false;\n    if (det && !phDet)')
block('  function advise(r,','  // the blue band',"""  function advise(r) {
    if(!r?.detected)return null
    const dir=r.displayDir==null?'방향 확인 중':secName[r.displayDir]+' 추정'
    const motion={approach:'접근',recede:'멀어짐',pass:'통과',steady:'거리 유지'}[r.motion]
    return {k:'keep',t1:'사이렌 감지',t2:dir+(motion?' · '+motion:'')}
  }
  function hold(a){return a}
""")
block('    const d = r.dir, sTxt', "    $('popD')", """    const dir=r.displayDir==null?'방향 확인 중':secName[r.displayDir]+' 추정';
    $('popS').textContent=dir+' · '+m;
""")
s=s.replace('사이렌이 멀어졌어요','신호가 약해졌어요').replace('사이렌 확률','사이렌 점수').replace('id="benH">성능 평가','id="benH">이전 버전 평가 · v24')
sub('function simulate(kind, sr,',"""function simulate(...args){
  const iter=simulateSteps(...args)
  let step;do{step=iter.next()}while(!step.done)
  return step.value
}
function* simulateSteps(kind, sr,""")
sub('  for (let i0 = 0; i0 < n; i0 += B) {',"""  for (let i0 = 0; i0 < n; i0 += B) {
    if(o.live&&i0%(B*16)===0)yield i0/n""")
sub('<button id="stop">정지</button>', '''<button id="stop">일시정지</button><button id="rewind">처음으로</button><progress id="routeProgress" value="0" max="1" aria-label="시뮬레이션 진행률"></progress><output id="runClock">대기</output>''')
sub('</style>',""" 
.lvbar #runClock{font-size:12px;font-weight:650;font-variant-numeric:tabular-nums;color:var(--mute);text-align:center}
.lvbar #routeProgress{display:block;width:56px;accent-color:#2275ea;height:5px}
.lvbar button:disabled{opacity:.5;cursor:default}
.lvbar button:focus-visible{outline:3px solid #599ff9;outline-offset:2px}
.lvbar #rewind{height:32px;font-size:12px}
@media(max-height:620px){.lvbar button{min-height:32px;height:38px}.lvbar{gap:4px}}
</style>""")
sub('function stopAll() {',"""let prepID=0
function driveStatus(label,progress=0){
 $('runClock').textContent=label;$('routeProgress').value=progress
}
function stopAll() {
  prepID++;$('play').disabled=false;$('play').textContent='출발';$('stop').textContent='일시정지';driveStatus('대기')
""")
block('async function prepareSim() {','function playLoaded()',"""async function prepareSim() {
  const id=++prepID,key=simK()
  mode='sim';srNow=22050
  $('play').disabled=true;$('stop').textContent='취소'
  $('msg').textContent='도로와 소리를 준비하고 있어요.'
  driveStatus('준비 중')
  try{
    const iter=simulateSteps(scenario,srNow,place,{...opt,music:true,live:true})
    while(true){
      await new Promise(z=>setTimeout(z,4))
      if(id!==prepID)return false
      if(simK()!==key){$('msg').textContent='설정이 바뀌어 준비를 취소했어요.';return false}
      const until=performance.now()+14
      let step
      do{step=iter.next()}while(!step.done&&performance.now()<until)
      if(step.done){
        simObj=step.value;simObj.kind=key;simKey=key;chans=null;stereoNow=true;dur=simObj.n/srNow
        $('msg').textContent='';return true
      }
      driveStatus(Math.floor(100*step.value)+'%',step.value)
    }
  }catch(err){console.error(err);$('msg').textContent='준비하지 못했어요. 설정을 확인해 주세요.';return false}
  finally{if(id===prepID){$('play').disabled=false;$('stop').textContent='일시정지';driveStatus('대기')}}
}
""")
sub('await prepareSim();','{if(!await prepareSim())return;}')
sub("    show(cur, true, tNow);", """    const elapsed=Math.floor(Math.max(0,tNow))
    driveStatus(Math.floor(elapsed/60)+':'+String(elapsed%60).padStart(2,'0'),Math.max(0,tNow)/dur)
    show(cur, true, tNow);""")
sub('    if (liveRun) { liveRun.pause();',"""    if (liveRun) { liveRun.pause();$('play').textContent='이어서';$('stop').textContent='종료';""")
sub("    if (livePaused && mode === 'sim'", """    if(liveRun)return;
    $('play').textContent='출발';$('stop').textContent='일시정지'
    if (livePaused && mode === 'sim'""")
sub("  const go = $('play').onclick;", """  $('rewind').onclick=()=>{
    stopAll();show(null);setDuck(false);draw([],0,0)
    $('sub').textContent='';$('sBar').style.width='0%';
    for(const id of ['sScore','sSlope','sCenter','sSide'])$(id).textContent='–'
    $('msg').textContent='처음으로 돌아왔어요.'
  }
  const go = $('play').onclick;""")
sub("if (liveRun) { liveRun.stop(); liveRun = null; } setDuck(false);", "if (liveRun) { liveRun.stop(); liveRun = null; } driveStatus('완료',1);setDuck(false);")
(base/'candidate.html').write_text(s)
sub("    const cur = tNow > 0 && results.length ? results[results.length - 1] : null;","""    const current = tNow > 0 && results.length ? results[results.length - 1] : null;
    // Road context only limits the UI. Estimates and recordings remain unaltered.
    const cur=current&&current.detected&&L.geo?.cross?{...current,displayDir:null,limited:true}:current;""")
sub("  if (!d) { set('jFB'", "  if(r?.limited){set('jFB','판단 보류',true);set('jLR','판단 보류',true)}else if (!d) { set('jFB'")
sub("  if(r.tracked){w('jFBw'", "  if(r.limited){w('jFBw','교차 구간에서 오차가 큼');w('jLRw','방향 표시 보류');w('jMotw','음량과 주파수 변화 추정');return}\n  if(r.tracked){w('jFBw'")
sub("paintDir(r.detected ? r.dir : null, r.dirWhy);", """paintDir(r.detected ? r.dir : null, r.dirWhy);
  if(r.limited){$('dirNote').textContent='교차로나 고가도로에서는 방향 오차가 커서 화살표를 숨깁니다. 아래 수치는 분석용입니다.';$('sSide').textContent='판단 보류'}""")
sub("const dir=i>=0?", "const dir=result.limited?'방향 보류':i>=0?")
sub("const dir=r.displayDir==null?'방향 확인 중':secName[r.displayDir]+' 추정'", "const dir=r.limited?'방향 보류':r.displayDir==null?'방향 확인 중':secName[r.displayDir]+' 추정'")
s=s.replace("const dir=r.displayDir==null?'방향 확인 중':secName[r.displayDir]+' 추정'", "const dir=r.limited?'방향 보류':r.displayDir==null?'방향 확인 중':secName[r.displayDir]+' 추정'")
sub("  const now = () => (typeof liveRun", "  const now = () => pl.disabled?'preparing':(typeof liveRun")
sub("bar.classList.remove('idle', 'running', 'paused')","bar.classList.remove('idle', 'running', 'paused','preparing')")
sub("s === 'running' ? '일시정지' : '시작'", "s==='preparing'?'준비 중':s==='paused'?'이어서':s==='running'?'일시정지':'시작'")
sub('runBtn.onclick=()=>document.getElementById(\'play\')?.click()',"""runBtn.onclick=()=>$( $('play').disabled?'rewind':'play').click()""")
sub("runBtn.textContent=p.textContent.trim()||'시작';runBtn.disabled=p.disabled","runBtn.textContent=p.disabled?'준비 취소':p.textContent.trim()||'시작';runBtn.disabled=false")
sub('  const until=performance.now()+14','  const until=performance.now()+18')
sub("  const id=++prepID,key=simK()", "  const id=++prepID,key=simK();show(null)")
sub("const G0 = mode === 'sim' && simObj &&", "const G0 = mode === 'sim' && tv!=null && simObj &&")
sub("if (det && !phDet) { phBanT = Date.now();", "if (det && !phDet) { phBanT = t;")
sub("live && det && Date.now() - phBanT < 5000", "live && det && t-phBanT<5")
sub('지난 버전과 지금','v23과 v24 비교')
sub('<section class="sec bench"',"""<section class="sec" aria-labelledby="trackReview">
 <div class="sech"><h2 id="trackReview">방향 추적 평가</h2><p>합성 시나리오 100건 · 마이크 2개 · 음악 끔</p></div>
 <div class="card">
 <div class="trackStats">
 <div>사이렌 감지<strong>71 / 80</strong></div>
 <div>8방향 일치율<strong>69.8%</strong></div>
 <div>접근·이탈 일치율<strong>96.5%</strong></div>
 <div>사이렌 없는 환경 오경보<strong>0 / 20</strong></div>
 </div>
 <p class="note">같은 감지 구간에서 추적 전후의 8방향 일치율은 40.7%에서 69.8%로 올랐습니다. 접근·이탈은 거리 변화가 초당 2m를 넘는 표본 중 판단을 내린 92.6%에서 채점했습니다.</p>
 <details><summary>도로별 결과와 한계</summary>
 <p>직선도로에서 52건 중 50건을 감지했습니다. 감지 구간의 77.4%에서 화살표 표시 조건을 충족했고 그중 88.2%가 실제 방향과 일치했습니다.</p>
 <p>교차로는 16건 중 16건, 고가도로는 12건 중 5건을 감지했습니다. 8방향 일치율이 각각 32.3%, 37.3%여서 두 환경에서는 화살표를 표시하지 않습니다.</p>
 <p>학습에 사용하지 않은 합성 신호를 약 93ms 간격으로 분석한 결과입니다. 긴 감지 구간일수록 표본이 많습니다. 실차 성능과 실제 주행 안전성을 검증한 수치가 아닙니다.</p>
 </details></div></section>
<section class="sec bench" """)
sub('</style>',"""
.trackStats{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;color:var(--sub);font-size:13px;font-weight:600}
.trackStats strong{display:block;font-size:clamp(22px,3vw,32px);letter-spacing:-.04em;color:var(--ink);font-variant-numeric:tabular-nums;margin:4px 0}
#trackReview + p{line-height:1.5}
.lvbar.inl #routeProgress{flex:1 1 65%;height:6px;border:0;border-radius:6px;overflow:hidden}
.lvbar.inl #runClock{min-width:42px}
.lvbar.inl #rewind{flex:0 1 88px;min-height:44px;border-radius:15px;background:#edf2fa;color:#324659}
#driveTools{flex-wrap:wrap}
#driveTools button{white-space:nowrap}
@media(max-width:680px){.trackStats{grid-template-columns:repeat(2,1fr)}#driveTools{gap:4px;left:7px;right:7px}#driveTools button{padding:7px 8px;font-size:11px}}
</style>""")
(base/'candidate.html').write_text(s)
sub('function emergency(kind){',"""function rescueVan(){
 const van=group(scene)
 for(const [name,tint,points,faces] of """+read('shell.json')+"""){
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.Float32BufferAttribute(points,3))
  geo.setIndex(faces);geo.computeVertexNormals()
  const part=new T.Mesh(geo,new T.MeshStandardMaterial({color:tint,roughness:.74}))
  part.name=name;van.add(part)
 }
 shade(van,4.2,8.9);shade(van,3.17,7.3)
 return rig(van,[-2.14,1.48],.43,.99)
}
function emergency(kind){
 if(kind==='amb')return rescueVan()""")
block(' if(!police&&!fire){',' return p\n}', '')
sub('if(!tracked&&dirNow&&this.detected){','if(!tracked&&dirNow&&this.detected&&this.traceStep==null){')
sub('if (!M && !quiet && d) for (let k = 0; k < 8; k++) {','if (!M && !quiet && d) for (let k = 0; k < 8; k++) { if(k!==r.displayDir)continue;')
(base/'candidate.html').write_text(s)
