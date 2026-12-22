from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def read(k):return (d/k).read_text()
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:60],s.count(a))
  s=s.replace(a,b)
 sub('</style>\n</head>',read('design.css')+'</style>\n</head>')
 sub('</main>', '</main>'+read('report.html'))
 sub('  <div class="lvbar"', read('bar.html')+'  <div class="lvbar"')
 sub('   <button id="quietRun"', '''   <button id="openReport" hidden aria-haspopup="dialog" title="주행 리포트">리포트</button>
   <button id="quietRun"''')
 i=s.index('</div>',s.index('<div class="toggles">'))+6
 arrow='<svg viewBox="0 0 28 18" aria-hidden="true"><path d="M2 9 12 1v5h14v6H12v5Z"/></svg>'
 s=s[:i]+'''<div class="indicators"><button data-indicate="-1" aria-label="왼쪽 방향지시등" aria-pressed="false">'''+arrow+'''</button>방향지시등<button data-indicate="1" aria-label="오른쪽 방향지시등" aria-pressed="false">'''+arrow.replace('<svg ','<svg style="transform:rotate(180deg)" ')+'''</button></div>'''+s[i:]
 sub('let inputRequest=null','let review=null\nlet inputRequest=null')
 sub('function stopAll() {','function stopAll() {\n  review?.reset()')
 sub("    show(cur, true, tNow);","    review.record(L,cur,tNow)\n    show(cur, true, tNow);")
 sub("driveStatus('완료',1);setDuck(false); $('msg').textContent = '도착했어요. 다른 차선이나 음악, 폰 방향도 바꿔 보세요.';", "driveStatus('완료',1);setDuck(false);$('msg').textContent='';review.end();")
 sub('  function kick() { if (livePaused', '  function kick() { if(review?.frozen){render(last.r,last.tv);return} if (livePaused')
 sub('idleRaf = 0; if (raf || liveRun','idleRaf = 0; if (review?.frozen||raf || liveRun')
 sub('if(a&&!phDet)phBanT=t','if(a&&!phDet)phBanT=t\n    if(a&&review?.active)phBanT=review.frame?.since??t')
 sub("put('phB1',typeof lv!=='undefined'&&lv.gM&&ducked?","put('phB1',(review?.active?review.frame?.duck:typeof lv!=='undefined'&&lv.gM&&ducked)?")
 sub("result:r,sir:!(typeof lv!=='undefined'&&lv.gS===0)", "result:r,signal:review?.turn||0,sir:(review?.active?!!review.frame?.siren:!(typeof lv!=='undefined'&&lv.gS===0))")
 sub('psi,result,sir,speed=60','psi,result,sir,signal=0,speed=60')
 sub(" const panel=document.querySelector('.card.live')",read('review.js').replace('const review=','review=')+"\n const panel=document.querySelector('.card.live')")
 sub('flare.needsUpdate=true','flare.needsUpdate=true\n'+read('lights.js'))
 sub('tailBlade.material.emissiveIntensity=live&&speed<1?4.3:1.42',read('plot.js'))
 sub('o.material.opacity=sir&&target&&Math.sin(t*18)*s>0?.92:0','o.material.opacity=sir&&target?(reduced?.32:.12+.78*Math.max(0,Math.sin(t*9)*s)):0')
 sub("target&&sir&&Math.cos(t*9)>0?", "target&&sir&&(reduced||Math.cos(t*9)>0)?")
 return s
if __name__=='__main__':(d/'ready.html').write_text(apply((d/'before.html').read_text()))
