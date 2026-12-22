from pathlib import Path
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 def span(a,b,v):
  nonlocal s
  i=s.index(a);j=s.index(b,i)
  s=s[:i]+v+s[j:]
 sub('</head>','''<style>
#signalReadout #liveScore{font-size:16px}
#liveScore+small{display:block;font-size:11px;color:#bccfe7;font-weight:500;line-height:1.3}
#detailHint59{display:flex;align-items:center;gap:8px;font-size:13px;color:var(--sub);padding:10px 0}
#detailHint59 button,#cancel59{background:#2261d9;color:white;border:0;border-radius:12px;padding:9px 14px;font-weight:650;cursor:pointer;margin-left:auto}
#prep59:not([hidden]){position:absolute;z-index:30;inset:0;display:grid;place-items:center;background:#12243966;backdrop-filter:blur(5px)}
#prep59>div{background:#102440ed;color:white;padding:18px 20px;border-radius:18px;max-width:92%;font-size:14px;display:flex;align-items:center;gap:14px}
#prep59 small{display:block;color:#c1d3f4;margin-top:5px}
#chart59,#win59{font-size:12px;line-height:1.6;color:var(--sub);font-weight:500}
#win59{display:block;margin-top:6px}
#tl{cursor:crosshair;touch-action:pan-y}
#probe59{position:absolute;top:0;bottom:30px;width:1px;background:#4b8cff;pointer-events:none}
#probe59 span{position:absolute;top:4px;left:6px;white-space:pre;background:#112542f5;color:white;font-size:12px;line-height:1.6;border-radius:10px;padding:8px 11px}
#probe59.right span{left:auto;right:6px}
.viewer #routeProgress{height:4px;cursor:default;pointer-events:none}
#reviewSeek{height:32px}
</style></head>''')
 sub('감지 점수<strong id="liveScore">–</strong>','신호 점수<strong id="liveScore">–</strong><small>확률 아님</small>')
 sub('사이렌 점수</span>','신호 점수</span>')
 sub("Math.round(r.score * 100) + '%'; $('sBar')","Math.round(r.score * 100) + ' / 100'; $('sBar')")
 sub('<b id="sWin">–</b>','<b id="sWin">–</b><small id="win59"></small>')
 sub('<div id="detailsLive" class="scroller">','''<div id="detailsLive" class="scroller"><div id="detailHint59"><span id="detailMode59"></span><button id="pause59" hidden>일시정지</button></div>''')
 span('function winTxt(r) {','// the four judgements',"""function winTxt(r){
 const w=r?.pw
 if(!r?.detected||!w)return '근거 부족'
 const closed=w[0],open=1-closed
 // Presentation guard only. These weights are not calibrated probabilities.
 if(Math.max(closed,open)<.65)return '불확실 · 열림과 닫힘이 비슷함'
 if(closed>=.65)return '닫힘 추정'
 const best=Math.max(...w.slice(1))
 if(best<.7*open)return '열림 추정 · 위치 불확실'
 return ['운전석','조수석','양쪽'][w.indexOf(best,1)-1]+' 열림 추정'
}
""")
 sub("if (!r) { paintDir(null);", """const setting59=review?.active?review.frame?.windowState:opt.win
  $('win59').textContent=mode==='sim'?'시나리오 설정 · '+({closed:'양쪽 닫힘',openL:'운전석 열림',openR:'조수석 열림',openB:'양쪽 열림'}[setting59]||'–'):'소리만으로 추정'
  if (!r) { paintDir(null);""")
 sub('const f={t:time,r,since,turn,','const f={t:time,r,since,turn,windowState:opt.win,')
 sub("if(cur?.detected&&!cur.limited&&cur.score<.3){","if(cur?.detected&&cur.score<.3){")
 span('      weakSince??=tNow','    const elapsed=Math.floor',"""      weakSince??=tNow
    }else if(!cur?.detected||cur.score>=.45)weakSince=null
    if(cur?.detected&&weakSince!=null&&tNow-weakSince>=.35)
      cur={...cur,displayDir:null,dir:null,unresolved:true,rechecking:true,heldSeconds:tNow-weakSince,motion:'unknown'}
""")
 sub("sub.textContent = r.limited ?", """sub.textContent = r.rechecking?'경고 유지 · 약한 신호 '+r.heldSeconds.toFixed(1)+'초':r.limited ?""")
 sub("r.score<.3?'신호가 약해져 재확인 중':'사이렌 신호 감지'","r.unresolved?'방향 보류 · 단서 부족':'사이렌 감지'")
 sub("if(r.limited){w('jFBw'", """if(r.rechecking){w('jFBw','약한 신호 · 경고 유지');w('jLRw','방향 재확인 중');w('jMotw','신호 회복 대기');return}
  if(r.limited){w('jFBw'""")
 sub("if(r.tracked){w('jFBw'", """if(r.unresolved){w('jFBw','방향 단서 부족');w('jLRw','방향 보류');return}
  if(r.tracked){w('jFBw'""")
 sub("first?'방향을 확인 중이거나 보류한 구간만 있어 일치율을 계산하지 않았습니다.'","first?'방향 표시 0초 · '+secs(hold)+' 보류 · '+(geo?.cross?'교차 구간에서는 방향을 표시하지 않아요.':'방향 단서가 부족했어요.')")
 sub('<div class="timeline"><progress','<div class="timeline" title="진행률 · 리포트의 다시보기에서 이동 가능"><progress')
 sub('<b>무음 복기</b>','<b>다시보기 · 무음</b>')
 sub('title="주행 리포트">리포트','title="결과와 다시보기">리포트')
 sub("const id=++prepID,key=simK();show(null)", """const id=++prepID,key=simK();show(null)
  $('prep59').hidden=false;$('prepPct59').textContent='0%'""")
 sub("driveStatus(Math.floor(100*step.value)+'%',step.value)","""$('prepPct59').textContent=Math.floor(100*step.value)+'%'
      driveStatus($('prepPct59').textContent,step.value)""")
 sub('prepID++;$(\'play\')','$(\'prep59\').hidden=true;prepID++;$(\'play\')')
 sub("finally{if(id===prepID){$('play')","finally{if(id===prepID){$('prep59').hidden=true;V3.kick();$('play')")
 sub('idleRaf = 0; if (review?.frozen','idleRaf = 0; if ($("play").disabled||review?.frozen')
 sub("  const tick = () => { const s = now();", """  $('driveView').insertAdjacentHTML('beforeend','<div id="prep59" hidden><div><div>주행 소리 준비 중 <b id="prepPct59"></b><small>준비가 끝나면 자동 출발해요</small></div><button id="cancel59">취소</button></div></div>')
  $('cancel59').onclick=()=>{stopAll();$('msg').textContent='준비를 취소했어요.';V3.kick()}
  $('pause59').onclick=()=>{if(liveRun||livePaused)pl.click()}
  const tick = () => { const s = now();
  if($('inspector').open){
    const playing=!!liveRun
    $('pause59').hidden=!playing&&!livePaused
    const text=review?.active?'무음 다시보기':playing?'실시간 주행 중':livePaused?'주행 일시정지':s==='preparing'?'주행 준비 중':s==='analyzing'?'실시간 분석 중':'주행 대기'
    if($('detailMode59').textContent!==text){$('detailMode59').textContent=text;$('pause59').textContent=playing?'일시정지':'이어서'}
  }
 """)
 sub('cur.score>=.45)weakSince','cur.score>=.45||weakSince!=null&&tNow-weakSince<.35)weakSince')
 sub('주파수와 음량</h2>','주파수와 신호 세기</h2>')
 sub('<span>사이렌</span><span>주변 소리</span><span>음량</span>','<span>경고 중 주파수</span><span>그 외 주파수</span><span>피크 세기</span>')
 sub('시간에 따른 주파수와 음량','시간별 주파수(Hz)와 피크 세기(상대 dB)')
 sub('녹음 파일을 열어 보세요.</div></div>','''녹음 파일을 열어 보세요.</div><div id="probe59" hidden><span></span></div></div>
 <div id="chart59">붉은 음영은 경고 유지 구간입니다. 빈 곳은 뚜렷한 음이 없고, 회색 영역은 재생 전입니다. 파란 선은 분석 피크의 상대 dB로 실제 음압과 다릅니다. 그래프를 짚어 수치를 확인하세요.</div>''')
 sub('function draw(arr,tNow,span){',"""function pointer59(ev){
 const cv=$('tl'),a=cv.measure59,p=$('probe59')
 if(!a?.vis.length||ev.type==='pointerleave'){p.hidden=true;return}
 const x=ev.clientX-cv.getBoundingClientRect().left,t=a.start+(x-a.x0)/(a.x1-a.x0)*(a.end-a.start)
 if(x<a.x0||x>a.x1||t>a.now){p.hidden=true;return}
 let lo=0,hi=a.vis.length-1
 while(lo<hi){const mid=(lo+hi+1)>>1;if(a.vis[mid].t<=t)lo=mid;else hi=mid-1}
 const f=a.vis[lo]
 p.hidden=false;p.style.left=x+'px';p.classList.toggle('right',x>cv.clientWidth*.54)
 p.firstElementChild.textContent=f.t.toFixed(2)+'초 · '+(f.detected?'경고':'미감지')+'\\n'+(f.tonal?Math.round(f.f)+' Hz · '+f.L.toFixed(1)+' dB':'뚜렷한 음 없음')+'\\n신호 점수 '+Math.round(f.score*100)+' / 100'
}
for(const type of ['pointerdown','pointermove','pointerleave'])$('tl').addEventListener(type,pointer59)
function draw(arr,tNow,span){""")
 sub("$('chartEmpty').hidden=!!arr.length","""$('chartEmpty').hidden=!!arr.length
 if(!arr.length||cv.measure59?.arr!==arr||cv.measure59?.start!== (span?Math.max(0,tNow-span):0)){$('probe59').hidden=true;cv.measure59=null}""")
 sub('const Y=f=>y1-Math.log(f/250)/Math.log(2200/250)*(y1-y0)','''const split=y0+(y1-y0)*.56
 const Y=f=>split-Math.log(f/250)/Math.log(2200/250)*(split-y0)
 const DB=v=>y1-(Math.max(-60,Math.min(60,v))+60)/120*(y1-split-23)''')
 sub('for(const f of [250,500,1000,1500,2000])','''for(const level of [-60,0,60]){
   const yy=DB(level)
   g.fillText(level+' dB',x0-5,yy)
   g.beginPath();g.moveTo(x0,yy);g.lineTo(x1,yy);g.stroke()
 }
 for(const f of [250,500,1000,2000])''')
 span(' let lo=Infinity,hi=-Infinity,prev=0',' g.beginPath();g.strokeStyle=\'#377af0\'',""" cv.measure59={arr,vis,start,end,x0,x1,now:tNow}
 g.fillStyle='#8696a51c';g.fillRect(X(tNow),y0,Math.max(0,x1-X(tNow)),y1-y0)
 let prev=null
 g.fillStyle='#ef445221'
 for(let i=0;i<vis.length;i++){
  const f=vis[i]
  if(f.detected)g.fillRect(X(f.t),y0,Math.max(.25,X(vis[i+1]?.t??tNow)-X(f.t)),y1-y0)
 }
""")
 sub('for(const f of vis)if(f.tonal){\n   const y=y1-5-(f.L-lo)/Math.max(1,hi-lo)*(y1-y0-10)','for(const f of vis){\n   if(!f.tonal){prev=null;continue}\n   const y=DB(f.L)')
 sub("g.fillStyle='#1c2b43';g.fillRect(X(tNow)","g.fillStyle=darkChart?'#cee3ff':'#1c2b43';g.fillRect(X(tNow)")
 # Fit stop bar to the three 3.5 m lanes and isolate the crossing from dashed marks.
 sub('-5.25+5*s,.035,10.76*s,10,.01,.3','-5.25+5.25*s,.035,10.83*s,10.34,.01,.36')
 sub('o.scale.z===8?11.5:9.325','o.scale.z===8?11.5:12.88')
 sub('const variety=Math.floor(local(1)*4)','const variety=(Math.floor(local(1)*4)+(j+44)/2)%4')
 sub('const rad=r0*growth;', 'const rad=r0*growth,aspect59=.85+.36*local(29);')
 sub('rad*(1+growth*.19),rad);','rad*(1+growth*.19)*aspect59,rad);')
 sub('let halo=new T.Sprite(mat);halo.position.set(.54*s,car===police?1.56:2.73,car===police?.09:.38);','''let halo=new T.Sprite(mat);halo.position.set(.54*s,car===police?1.56:2.73,car===police?.09:.38);
 if(car===amb){
  const obj=amb.getObjectByName('Beacon')
  if(obj){
   const b=new T.Box3().setFromObject(obj)
   b.getCenter(halo.position);halo.position.x+=s*(b.max.x-b.min.x)*.33
   halo.position.y+=.04
  }
 }''')
 sub('mats.get(0xfe3649).emissive.setHex','''visualMats.ambulanceBeacon.emissiveIntensity=amb.visible&&sir?(reduced?1.3:.45+2.8*Math.pow(Math.cos(t*9),4)):.09
mats.get(0xfe3649).emissive.setHex''')
 sub("if(r?.limited){set('jFB'", "if(r?.limited||r?.unresolved){set('jFB'")
 sub("if(r.limited){$('dirNote')", """if(r.rechecking)$('dirNote').textContent='경고는 유지 중입니다. 약한 신호가 이어져 방향을 다시 확인하고 있어요.'
  else if(r.unresolved)$('dirNote').textContent='여러 방향의 신호가 비슷해 방향 표시를 보류했어요.'
  if(r.limited){$('dirNote')""")
 sub("put($('rangeLabel'),type+' 거리')","put($('rangeLabel'),type+' 거리 · 설정 기준')")
 sub("const low58=5.15", "const lift59=lift58*lift58*(3-2*lift58)\n const low58=5.15")
 sub('tun?5.42:21.6+bridgeFrame*4','tun?5.42+16.18*lift59:21.6+bridgeFrame*4')
 sub('tun?-9:-10.7-bridgeFrame*3','tun?-9-1.7*lift59:-10.7-bridgeFrame*3')
 sub('moveCamera(viewMode,tun,eyeOffset','moveCamera(viewMode,tun&&!lift59,eyeOffset')
 sub("const tick = () => { const s = now();","""const tick = () => { const s = now();
  if(s==='preparing'&&$('driveView').hidden){$('audioView').prepend($('prep59'))}
  else if($('prep59').parentElement!==$('driveView'))$('driveView').append($('prep59'))""")
 sub('#prep59:not([hidden]){','#audioView{position:relative}#prep59:not([hidden]){')
 sub("if(s==='preparing'&&$('driveView').hidden){$('audioView').prepend($('prep59'))}","if(s==='preparing'&&$('driveView').hidden){if($('prep59').parentElement!==$('audioView'))$('audioView').prepend($('prep59'))}")
 sub('if(!a?.vis.length||ev.type===\'pointerleave\')','if(!a?.vis.length||ev.type===\'pointerleave\'&&ev.pointerType!==\'touch\')')
 sub("if($('inspector').open){\n    const playing", """if($('inspector').open){
    if(mode==='sim'&&!review?.active&&!liveRun){
     const desc='시나리오 설정 · '+({closed:'양쪽 닫힘',openL:'운전석 열림',openR:'조수석 열림',openB:'양쪽 열림'}[opt.win]||'–')
     if($('win59').textContent!==desc)$('win59').textContent=desc
    }
    const playing""")
 return s
