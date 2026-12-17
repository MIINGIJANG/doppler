from pathlib import Path
import re,hashlib,sys
from drawings import brand,ico as I,radar,thumbnail
D=Path(__file__).resolve().parent
def between(s,a,b):
 i=s.index(a);return s[i:s.index(b,i)]
def element(s,tag):
 return re.search('<'+tag+r'\b.*?</'+tag+'>',s,re.S)[0]
def segment(title,attr,options,on,tip=''):
 text=''.join(f'<button data-{attr}="{key}" aria-pressed="{str(on==key).lower()}">{val}</button>' for key,val in options)
 return f'<div class="field row"><p class="lab">{title}</p><div role="group" aria-label="{title}" class="seg">{text}</div>'+('<p class="help">'+tip+'</p>' if tip else '')+'</div>'
def shell(old):
 scene=between(old,'  <div class="scene">','  <div class="card live"')
 stats=between(old,'    <div class="stats judg"','    <details id="detailsLive"')
 credit=between(old,'      <details class="sourceCredits"','    </div>\n  </div>\n</section>').replace('레벨 참고: ','레벨은 ').replace(' · 평균값을 합성 설정에 반영',' 평균값을 합성에 반영')
 hidden=between(old,'<div id="pop"','</main>')
 groups=[('opp','반대 방향','맞은편에서 접근',[('opp3','3차선','반대 방향 3차선'),('opp2','2차선','반대 방향 2차선'),('oncoming','1차선','반대 방향 1차선')]),('cross','교차로','옆길에서 진입',[('crossL','왼쪽','교차로 왼쪽 옆길'),('crossR','오른쪽','교차로 오른쪽 옆길')]),('over','고가도로','위쪽 도로에서 접근',[('over','7m 위 도로','고가도로, 내 차 머리 위로 지나가요')]),('same','내 방향','뒤에서 접근',[('pass','1차선','내 방향 1차선'),('approach','2차선','내 방향 2차선, 내 차와 같은 차선'),('passR','3차선','내 방향 3차선')])]
 choices=''
 for code,title,desc,items in groups:
  buttons=''.join(f'<button class="rb-choice" data-s="{key}" aria-pressed="{str(key=="pass").lower()}" aria-label="{name}">{text}</button>' for key,text,name in items)
  choices+=f'''<div role="group" class="route" aria-label="{title}"><div class="preview"><div><h3>{title}</h3><p>{desc}</p></div>{thumbnail(code)}</div><div class="rb-choices">{buttons}</div></div>'''
 toggles=''.join(f'<button data-lv="{key}" aria-pressed="{str(key=="gS").lower()}">{I(icon)}<span>{title}</span><i class="switch"></i></button>' for key,icon,title in [('aL','window','운전석 창문'),('aR','window','조수석 창문'),('gM','music','음악'),('gS','siren','사이렌')])
 inside=segment('휴대폰 방향','p',[('fb','세로'),('lr','가로')],'fb')
 emergency=segment('긴급차량 속도 (km/h)','o',[(f'ev:{v}',v) for v in [40,60,80,100]],'ev:80')+segment('사이렌 유형','o',[('siren:wail','웨일'),('siren:yelp','옐프'),('siren:hilo','하이로')],'siren:wail')
 env=segment('방음벽','wall',[('L','왼쪽'),('R','오른쪽')],None)+segment('주변 환경','env',[('tunnel','터널'),('truck','옆 차선 트럭')],None,'터널은 직선 도로에서만 적용됩니다.')
 mix=segment('음악 처리','chk',[('optCancel:0','섞어 듣기'),('optCancel:1','빼고 듣기')],'optCancel:1','음악을 함께 들어도 감지는 도로 소리를 기준으로 합니다.')+segment('사이렌 감지 시','chk',[('optDuck:0','음량 유지'),('optDuck:1','음량 줄이기')],'optDuck:1','음량 줄이기를 켜면 음악이 15%로 줄어듭니다.')
 def dialog(name,title,content,cls=''):
  return f'''<dialog class="{cls}" id="{name}" aria-labelledby="{name}Title"><div class="dialogTop"><h2 id="{name}Title">{title}</h2><button class="iconbtn close" aria-label="닫기" data-close>{I('close')}</button></div>{content}</dialog>'''
 settings=dialog('settings','환경 설정',f'''
 <div class="scroller">
 <section class="vehicleInner"><h3>{I('phone')}차량 내부</h3>{inside}<p id="placeNow" class="help"></p><p class="help">내 차는 시속 60km로 출발합니다.</p></section>
 <section class="vehicleOuter"><h3>{I('siren')}긴급차량</h3>{emergency}<p id="sirenInfo" class="help"></p></section>
 <section><h3>{I('road')}도로 환경</h3>{env}</section>
 </div><div class="dialogEnd"><p>주행 조건을 바꾸면 처음부터 시작합니다.</p><button class="mainBtn" data-close>완료</button></div>''','drawer')
 mobile=dialog('phonePreview','휴대폰 미리보기',f'''<div id="phoneDock"></div><div class="phoneActions"><button data-run class="mainBtn">시작</button><button class="secondary" data-restart>처음으로</button></div>''','handset')
 details=dialog('inspector','판단 상세',f'''<div id="detailsLive" class="scroller"><p class="explainer" id="dirNote"></p>{stats}<p class="help">감지 점수는 신호의 특징을 종합한 값입니다. 실제 긴급차량이 있을 확률을 뜻하지 않습니다.</p></div>''','detail')
 return f'''<body>
<header class="top">
 <div class="barWidth">
 <div class="brand">{brand}<span>Doppler</span></div>
 <nav aria-label="주요 화면"><button data-page="drive" aria-current="page">{I('wheel')}주행 시뮬레이션</button><button data-page="audio">{I('waves')}소리 분석</button><button id="chooseScenario" aria-haspopup="dialog"><span id="quickLabel">내 방향 1차선</span>{I("down")}</button></nav>
 <div class="headTools"><button data-open="phonePreview" aria-label="휴대폰 미리보기" title="휴대폰 미리보기">{I('phone')}<span>휴대폰 미리보기</span></button><button data-open="settings" aria-label="환경 설정" title="환경 설정">{I('settings')}<span>환경 설정</span></button></div>
 </div>
</header>
<main class="dashboardWrap">
 <section class="hero" id="demo" aria-label="도로와 감지 상태">
  <div class="viewer">
  <div id="driveView">{scene}</div>
  <section id="audioView" hidden aria-labelledby="anaH">
   <div class="chartTitle"><h2 id="anaH">주파수와 음량</h2><button id="simSave" class="secondary">{I('save')}분석음 저장</button></div>
   <div class="legend"><span>사이렌</span><span>주변 소리</span><span>음량</span></div>
   <div class="chartwrap"><canvas id="tl" aria-label="시간에 따른 주파수와 음량" role="img"></canvas><div id="chartEmpty">주행을 시작하거나 녹음 파일을 열어 보세요.</div></div>
   <div class="inputs"><label class="secondary">{I('load')}녹음 파일 열기<input type="file" id="file" accept="audio/*,.zip,.wav"></label><button class="secondary" id="mic">마이크 켜기</button></div>
   <p class="help" id="audioHint">녹음과 마이크 입력은 이 기기 안에서 분석합니다.</p>
  </section>
  <div class="lvbar" role="group" aria-label="시뮬레이션 재생">
   <button id="play" class="mainBtn">시작</button><button hidden id="stop">일시정지</button>
   <button class="iconbtn" aria-label="처음으로" id="rewind" title="처음으로">{I('reset')}</button>
   <div class="timeline"><progress id="routeProgress" value="0" max="1" aria-label="시뮬레이션 진행률"></progress>
   <output id="runClock">대기</output></div>
   <button id="quietRun" class="iconbtn" aria-label="시뮬레이션 소리 음소거" title="음소거" aria-pressed="false">{I('sound')}{I('mute')}</button>
  </div>
  </div>
  <aside class="side">
   <section class="card live" aria-labelledby="liveTitle">
    <div class="cardHead"><h2 id="liveTitle">{I('pulse')}실시간 감지</h2><div id="state" aria-live="polite">대기 중</div></div>
    <div class="dial">{radar()}</div>
    <div id="signalReadout"><div>추정 방향<strong id="liveDir">–</strong></div><div>감지 점수<strong id="liveScore">–</strong></div></div>
    <button id="detailOpen" data-open="inspector"><span id="sub">주행 시작 전</span><b>상세 보기</b>{I('arrow')}</button>
   </section>
   <section class="card cabin" aria-label="실시간 제어">
    <dl id="driveFacts"><div><dt id="speedLabel">기본 속도</dt><dd id="driveSpeed">60 km/h</dd></div><div><dt id="rangeLabel">구급차 거리</dt><dd id="driveRange">–</dd></div></dl>
    <div class="toggles">{toggles}</div>
   </section>
  </aside>
 </section>
 <section class="routes" id="routes" aria-labelledby="routeHeading">
  <div class="sectionHead"><h2 id="routeHeading">주행 시나리오</h2><div class="condition"><button data-open="settings" aria-label="긴급차량 설정">{I('siren')}<span id="vehicleTxt">구급차</span><i></i><span id="vehicleSpeed">80 km/h</span><i></i><span id="tone">웨일</span>{I('arrow')}</button></div></div>
  <div class="routeBoard">{choices}</div>
  <p id="laneTxt" aria-live="polite">내 방향 1차선 · 뒤에서 와서 내 차 왼쪽으로 앞질러 가요</p>
 </section>
 <section class="mix" id="soundOptions" hidden><h2>소리 설정</h2><div class="mixGrid">{mix}</div>
 <p class="help">저장한 ZIP의 WAV 파일을 다른 기기에서 재생해 마이크 입력과 비교할 수 있습니다.</p>
 {credit}</section>
 <div class="panelCaution">{I('info')}실차 미검증 · 시뮬레이션 결과를 실제 주행 판단에 사용하지 마세요.</div>
</main>
<div id="feedback"><div role="status" id="msgPanel"></div><div id="duck"></div></div>
<div hidden><p id="msg"></p><span id="roadNote"></span><input type="checkbox" id="optMusic"><input type="checkbox" id="optTraffic" checked><input type="checkbox" id="optCancel" checked><input type="checkbox" id="optDuck" checked>{hidden}</div>
<dialog id="pickRoute" aria-label="주행 시나리오"><div class="dialogTop"><h2>주행 시나리오</h2><button class="iconbtn close" aria-label="닫기" data-close>{I('close')}</button></div><div id="routePlace" class="scroller"></div></dialog>
{mobile}
{details}
{settings}
'''
def render(old):
 js=old[old.index('<script>\n{'):]
 def sub(a,b):
  nonlocal js
  assert js.count(a)==1,(a[:60],js.count(a))
  js=js.replace(a,b)
 def block(a,b,v):
  nonlocal js
  i=js.index(a);j=js.index(b,i);js=js[:i]+v+js[j:]
 # Keep the actual rendering and the analysis inputs intact.
 sub('    st.appendChild(ph);',"    $('phoneDock').appendChild(ph);")
 block("    const jump=document.createElement('a');","    const ph = document.createElement('div');",'')
 block('// v19: the drive controls sit','\n}\n</script>\n<script type=module>',(D/'app.js').read_text())
 block("function draw(arr, tNow, span)", "// the time of the sound", (D/'chart.js').read_text()+'\n')
 sub("  const speed = L ? Math.max(0, Math.round(L.mySpd(t)*3.6))+' km/h' : '–';", """  const speed = L ? Math.max(0, Math.round(L.mySpd(t)*3.6))+' km/h' : mode==='sim'?opt.my+' km/h':'–';
  const speedLabel=L||mode!=='sim'?'내 차 속도':'기본 속도'
  if($('speedLabel').textContent!==speedLabel)$('speedLabel').textContent=speedLabel""")
 sub("    sub.textContent='상황을 선택하고 시작을 눌러 주세요.'","    sub.textContent='주행 시작 전'")
 sub("    $('sub').textContent='상황을 선택하고 시작을 눌러 주세요.';", "    $('sub').textContent='주행 시작 전';")
 sub("new ResizeObserver(() => { if (!raf && results.length) draw(results, dur, 0); }).observe($('tl'));","new ResizeObserver(() => { if (!raf) draw(results, results.at(-1)?.t||0, 0); }).observe($('tl'));")
 sub("    sub.textContent = r.motion === 'pass' && r.speed ? `도플러로 본 상대속도 약 ${Math.round(r.speed)}km/h (대략값)` : '긴급차량 사이렌으로 보여요';","""    sub.textContent = r.limited ? '교차 구간 · 방향 판단 보류' : '사이렌 신호 감지';""")
 sub("    const sc = document.querySelector('.scene'), r = sc.getBoundingClientRect()", "    if($('driveView').hidden||document.querySelector('dialog[open]'))return;\n    const sc = document.querySelector('.scene'), r = sc.getBoundingClientRect()")
 sub("  const st = $('state'), sub = $('sub');","""  const st = $('state'), sub = $('sub');
  document.querySelector('.live').dataset.detected=String(!!r?.detected)
  document.querySelector('.live').dataset.held=String(!!r?.limited)
  document.querySelector('.live').dataset.sectors=String(!!(r?.detected&&r?.dir))""")
 sub("  lv.gS = 1; syncLive();","  syncLive();")
 sub("aR: lv.aR, gS: 1, gT: 1", "aR: lv.aR, gS: lv.gS, gT: 1")
 sub('사이렌은 출발할 때마다 켜져요.', '사이렌을 끈 상태로 출발합니다.')
 sub('if (seen < r.height * 0.45) sc.scrollIntoView',"""if (seen < r.height * 0.96 && !livePaused) sc.scrollIntoView""")
 sub("    sub.textContent = r.limited ? '교차 구간 · 방향 판단 보류' : '사이렌 신호 감지';", """    sub.textContent = r.limited ? (simObj?.geo?.over?'고가도로':'교차로')+' · 방향 판단 보류' : r.score<.3?'신호가 약해져 재확인 중':'사이렌 신호 감지';""")
 sub("s==='running'?'일시정지':'시작'","s==='running'?'일시정지':'주행 시작'")
 sub("  const go = pl.onclick; pl.onclick = (e) => now() === 'running' ? st.onclick() : go(e);", """  const go = pl.onclick; pl.onclick = async (e) => {
    const play=now()==='running'?st.onclick():go(e)
    was='';tick()
    try{return await play}finally{was='';tick()}
  };""")
 sub("if (liveRun) { liveRun.pause();$('play').textContent='이어서';$('stop').textContent='종료'; $('msg').textContent = '멈췄어요. 출발을 누르면 멈춘 곳부터 이어서 달려요.';","if (liveRun) { liveRun.pause();$('play').textContent='이어서';$('stop').textContent='종료'; $('msg').textContent = '일시정지했습니다.';")
 sub("    $('msg').textContent = '상황을 바꿨어요. 시작을 누르면 처음부터 달려요.';", "    $('msg').textContent = '';")
 sub("  if($('runClock').textContent!==label)$('runClock').textContent=label;$('routeProgress').value=progress","""  if(label==='완료'){const end=Math.floor(total/60)+':'+String(total%60).padStart(2,'0');label=end+' / '+end}
  if(label==='대기')label='0:00'
  if($('runClock').textContent!==label)$('runClock').textContent=label;$('routeProgress').value=progress""")
 old_ph=between(old,'.ph-frame{','@media(max-width:899px){.stage')
 css=old_ph+(D/'style.css').read_text()
 html=old[:old.index('<style>')]+'<style>\n'+css+'\n</style>\n</head>\n'+shell(old)+js
 old_ids=set(re.findall(r'\bid="(\w+)"',old[:old.index('<script>\n{')]))
 new_ids=set(re.findall(r'\bid="(\w+)"',html[:html.index('<script>\n{')]))
 assert not old_ids-new_ids-set('vehicleSettingsTitle vehicleInnerTitle vehicleOuterTitle scenarioBoardLabel setH'.split()),old_ids-new_ids
 assert old.split('<script type=module>')[1]==html.split('<script type=module>')[1]
 assert old.split('<script>\n{')[1].split('const $ = (id)')[0]==html.split('<script>\n{')[1].split('const $ = (id)')[0]
 return html
if __name__=='__main__':
 src=(D/'baseline.html').read_text()
 (D/'Doppler-v24-3D.html').write_text(render(src))
