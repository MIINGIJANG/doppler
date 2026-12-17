from pathlib import Path
d=Path(__file__).parent
def polish(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:45],s.count(a))
  s=s.replace(a,b)
 sub('const worldCenter=new T.Vector3()',(d/'signals.js').read_text()+'const worldCenter=new T.Vector3()')
 sub('roll(ego,paths?.ego?',"""senseMarker.visible=!!(live&&result?.detected&&!result.limited&&result.displayDir!=null)
if(senseMarker.visible){
 const theta=result.displayDir*Math.PI/4
 senseMarker.rotation.y=theta
 const radius=1.59+1.18*Math.abs(Math.cos(theta))
 for(const part of senseMarker.children)part.position.z=-radius
}
roll(ego,paths?.ego?""")
 sub('depthWrite:false}))\n m.rotation.x=', 'depthWrite:false,transparent:true}))\n m.rotation.x=')
 sub('const nav=wait?',"""const beneath=G?.over&&Math.abs(rx)<=6
    const nav=beneath?['고가 아래','중앙대로 직진']:wait?""")
 sub('distance(upcoming&&!atLight?rx:meters)', 'distance(upcoming&&!atLight?Math.max(1,rx-(G.over?6:0)):meters)')
 sub("const state=wait?'wait':'normal'","const state=wait?'wait':beneath?'bridge':upcoming?'approach':'normal'")
 sub('phK=state;PH.turn.className=',"""if(phK&&live&&!matchMedia('(prefers-reduced-motion: reduce)').matches)
        PH.turn.querySelector('.ph-tt').animate?.([{transform:'translateY(3px)',opacity:.68},{transform:'none',opacity:1}],{duration:190,easing:'cubic-bezier(.22,1,.36,1)'})
      phK=state;PH.turn.className=""")
 sub("const i=((n%6)+6)%6,side=i%2?1:-1","const i=(((n/5)%6)+6)%6,side=i%2?1:-1")
 sub("const y=p[1],alpha=Math.min(1,(y-(short?101:144))/27,(h-64-y)/26)", "const y=p[1],alpha=Math.min(1,(y-(short?142:169))/25,(h-66-y)/24)")
 sub("if(!live||phRun!==G||t<.05){phRun=live?G:null;phDet=false;PH.ban.classList.remove('small')}","""if(phRun!==(live?G:null)){
      phRun=live?G:null;phDet=false
      PH.ban.classList.remove('small','on')
    }""")
 sub("      put('phB2',a.t2+(typeof lv!=='undefined'&&lv.gM&&ducked?' · 음악 음량 낮춤':''))","""      put('phB2',a.t2)
      put('phB1',typeof lv!=='undefined'&&lv.gM&&ducked?'사이렌 감지 · 음악 음량 낮춤':'도플러 · 사이렌 감지')""")
 sub("      put('phB1','도플러 · 사이렌 감지')\n","")
 sub(""".small .ph-bt span:before{content:"사이렌 · "}""",""".ph-bt span:before{content:"사이렌 · ";display:inline-block;vertical-align:bottom;white-space:pre;overflow:hidden;max-width:0;opacity:0;transition:opacity .15s,max-width .25s var(--out)}
.small .ph-bt span:before{max-width:4.2em;opacity:1}
.ph-screen .ph-ban.small .ph-bt span{font-size:11.8px}
.ph-screen .ph-ban .ph-bt span{line-height:1.5}
.ph-tt b,#phSpd,.tripInfo b{font-variant-numeric:tabular-nums}
.ph-screen .ph-turn.bridge .ph-ti{background:#126d87}""")
 return s
