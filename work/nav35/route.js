    const endT=live?Math.max(0,dur):0
    const goal=live?G.myX(endT):null
    const meters=live?Math.max(0,Math.round(goal-mx)):0
    const sec=live?Math.max(0,Math.ceil(endT-t)):0
    const atLight=live&&G.cross&&!G.over&&goal<G.XI
    const wait=live&&G.cross&&!G.over&&rx>0&&rx<32&&Math.abs(G.myX(t+.1)-mx)<.025
    const upcoming=rx!=null&&rx>0
    const distance=m=>m>=1000?(m/1000).toFixed(1)+' km':Math.round(m)+' m'
    const next=atLight?'중앙사거리 정지선':upcoming?(G.over?'고가도로 아래':'중앙사거리'):live?'한빛광장':'중앙대로'
    const nav=wait?['신호 대기','중앙사거리 직진']:live&&sec===0?['도착','주행 종료']:[live?distance(upcoming&&!atLight?rx:meters):'직진',atLight?next:live?next+(!upcoming?' 방면 직진':' · 직진'):'중앙대로']
    const put=(id,s)=>{const el=$p(id);if(el.textContent!==s)el.textContent=s}
    const state=wait?'wait':'normal'
    if(phK!==state){
      phK=state;PH.turn.className='ph-turn '+state
      $p('phTI').innerHTML='<svg viewBox="0 0 24 24" width="25" height="25" fill="none" stroke="white" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">'+(wait?'<path d="M8 6v12M16 6v12"/>':'<path d="M12 21V4M5 11l7-7 7 7"/>')+'</svg>'
    }
    put('phT1',nav[0]);put('phT2',nav[1])
    put('tripTitle',atLight?(wait?'신호 대기 중':'정지선까지 '+distance(meters)):live?sec?'한빛광장 · '+distance(meters):'주행 완료':'모의 주행')
    put('tripTime',atLight?(sec?'모의 주행 '+sec+'초 남음':'모의 주행 종료'):live?sec?(sec>=60?Math.floor(sec/60)+'분 ':'')+sec%60+'초 후 도착':'목적지 도착':'중앙대로 · 2차로')
    $p('tripFill').style.transform='scaleX('+(live?Math.min(1,Math.max(0,(mx-G.myX(0))/Math.max(1,goal-G.myX(0)))):0)+')'
    put('phSpd',String(live?Math.round(Math.max(0,(G.myX(t+.05)-mx)*72)):opt.my||0))
    if(!live||phRun!==G||t<.05){phRun=live?G:null;phDet=false}
    if(a&&!phDet)phBanT=t
    phDet=!!a
    if(a){
      put('phB1','도플러 · 사이렌 감지')
      put('phB2',a.t2+(typeof lv!=='undefined'&&lv.gM&&ducked?' · 음악 음량 낮춤':''))
    }
    PH.ban.classList.toggle('small',!!a&&t-phBanT>=3.6)
    PH.ban.classList.toggle('on',!!a)
