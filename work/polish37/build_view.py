from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:60],s.count(a))
  s=s.replace(a,b)
 sub('</style>\n</head>',(d/'style.css').read_text()+'</style>\n</head>')
 sub('</script>\n<script type=module>',(d/'control.js').read_text()+'</script>\n<script type=module>')
 sub('id="driveSpeed">60 km/h','id="driveSpeed">60<span class="unit"> km/h</span>')
 sub('    const e=$(id);if(e.textContent!==value)e.textContent=value;',"""    const e=$(id)
    if(e.textContent!==value){
      const [amount,unit]=value.split(' ')
      if(!unit)e.textContent=amount
      else if(e.lastElementChild?.textContent===' '+unit)e.firstChild.nodeValue=amount
      else{
        const suffix=document.createElement('span');suffix.className='unit';suffix.textContent=' '+unit
        e.replaceChildren(document.createTextNode(amount),suffix)
      }
    }""")
 sub('id="routeHeading">주행 시나리오</h2>', '''id="routeHeading">주행 시나리오</h2><div class="keyHints" aria-label="주행 단축키"><span><kbd>Space</kbd>재생·정지</span><span><kbd>R</kbd>처음으로</span><span><kbd>M</kbd>음소거</span><span><kbd>F</kbd>확대</span></div>'''.replace('재생·정지','재생·일시정지'))
 sub('도로 환경</h3>', '''도로 환경</h3><div class="seg" role="group" aria-label="도시 조명" style="margin-bottom:14px"><button data-light="day" aria-pressed="true">주간</button><button data-light="dusk" aria-pressed="false">노을</button></div>''')
 sub('리얼리티뷰: 노을빛 도로와 차량','리얼리티뷰 주행 도로와 차량')
 sub("$('dcp' + s).textContent = d ? Math.round(p * 100) + '%' : '–';","const pct=$('dcp'+s),label=d&&Math.round(p*100)>0?Math.round(p*100)+'%':''; if(pct.textContent!==label)pct.textContent=label;")
 sub("  if(b.matches('[data-s],.seg button'))anim(b,[{scale:'.94'},{scale:'1.025',offset:.56},{scale:'1'}],260)","  if(b.matches('[data-s],.seg button'))anim(b,[{scale:'.965'},{scale:'1.012',offset:.56},{scale:'1'}],220)")
 sub("const useDusk=true; // fixed sunset; the tunnel still has its own practical lighting","const useDusk=document.getElementById('driveView').dataset.light==='dusk'")
 sub("const base=getDayEnv();scene.background=useDusk?duskSky:new T.Color(0x79bdf2)","const base=getDayEnv();scene.background=useDusk?duskSky:new T.Color(0xd4e4f2)")
 sub(' asphalt.material=useDusk?duskRoad:oldRoad',''' asphalt.material=duskRoad
 duskRoad.color.setHex(useDusk?0x929cb3:0x949fad)''')
 sub('crossingPavement.material=useDusk?crossingPavement.userData.night:oldRoad','crossingPavement.material=crossingPavement.userData.night;crossingPavement.material.color.copy(duskRoad.color)')
 sub('useDusk?0xe3a582:0xc0e2f8','useDusk?0xe3a582:0xd7e5f1')
 sub('useDusk?0x997676:0xcdbba4','useDusk?0x997676:0xb1bdca')
 sub('useDusk?2.32:1.88;ambient.intensity=useDusk?1.89:2.12','useDusk?2.32:1.76;ambient.intensity=useDusk?1.89:2.02')
 sub('0xf1d7ad,0xc89071,0x8caabc,0xefe8d8,0xb8afa0,0xdcb697','0xe4d6be,0xc3a994,0x9eb6c7,0xe6e6e2,0xa6b0b8,0xd3c4b1')
 sub('pane.roughness=.23;pane.metalness=.35','pane.roughness=.32;pane.metalness=.23')
 sub('color:col,metalness:.13,roughness:.39','color:col,metalness:.11,roughness:.36')
 sub('bumpScale:.011,roughness:.78,metalness:.05','bumpScale:.006,roughness:.86,metalness:.025')
 sub('color:0x2a2630,opacity:.62','color:0x242b35,opacity:.56')
 sub('yellow?0xe8b447:white,x,.018,-8*j,.125','yellow?0xe9b23f:0xf4f7fa,x,.018,-8*j,.142')
 sub('const worldCenter=new T.Vector3()', (d/'camera.js').read_text()+'const worldCenter=new T.Vector3()')
 sub('cam.position.copy(eyeOffset);cam.lookAt(cameraAhead);','moveCamera(viewMode,tun,eyeOffset,cameraAhead,live);')
 return s
if __name__=='__main__':
 (d/'ready.html').write_text(apply((d/'before.html').read_text()))
