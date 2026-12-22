from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('>노을</button>','>노을</button><button data-light="night" aria-pressed="false">야간</button>')
 sub('roughness:.51,envMapIntensity:.83','roughness:.44,envMapIntensity:.78')
 sub('clearcoat:.58,clearcoatRoughness:.13,envMapIntensity:1.16','clearcoat:.65,clearcoatRoughness:.22,envMapIntensity:.98')
 sub('color:0x242b35,opacity:.56','color:0x192736,opacity:.49')
 sub('tirePads(ego);tirePads(amb)','''const pad47=sm.clone();pad47.opacity=.75
tirePads(ego);tirePads(amb)''')
 sub('new T.Mesh(footprint,sm)','new T.Mesh(footprint,pad47)')
 sub('sun.shadow.radius=3','sun.shadow.radius=2.25')
 sub('if(cam.zoom!==.865){cam.zoom=.865;cam.updateProjectionMatrix()}','')
 sub('let shownMode=null','let zoomFrom47=.865,shownMode=null')
 sub('if(cameraMotion.matches||','const zoom=mode==="wide"?.84:mode==="clay"?.89:.85\n if(cameraMotion.matches||')
 sub('eyeDelta.subVectors(shownEye,eye);','zoomFrom47=cam.zoom;eyeDelta.subVectors(shownEye,eye);')
 sub('const u=Math.min(1,(now-moveStart)/550)','const u=Math.min(1,(now-moveStart)/620)')
 sub('shownEye.copy(eye)',"""const next=zoom+(zoomFrom47-zoom)*rest
 if(cam.zoom!==next){cam.zoom=next;cam.updateProjectionMatrix()}
 shownEye.copy(eye)""")
 sub('Math.min(57,44+Math.max(0,1-a)*15)','Math.min(55,43+Math.max(0,1-a)*14)')
 sub('(56-Math.abs(rx??56))/46','(65-Math.abs(rx??65))/55')
 sub('const useDusk=document.getElementById(\'driveView\').dataset.light===\'dusk\'','')
 sub('for(const {sign,splash} of spill39){',"""const light47=document.getElementById('driveView').dataset.light||'day'
const night47=light47==='night',useDusk=light47==='dusk'
for(const {sign,splash} of spill39){""")
 sub('splash.material.opacity=reduced?.23:.12+.56*Math.max(0,sign*Math.sin(t*9))',"""const pulse=reduced?.48:Math.max(0,sign*Math.sin(t*9))
 splash.material.opacity=(night47||tun?.94:useDusk?.72:.48)*(.17+.83*pulse)
 splash.scale.set(1+.2*pulse,night47||tun?1.48:1,1)""")
 a=s.index('if(lastDuskMode!==useDusk)')
 b=s.index('for(const [o,s] of beacons)',a)
 s=s[:a]+(d/'lighting.js').read_text()+s[b:]
 sub('r.render(scene,mirror46)','''r.shadowMap.autoUpdate=false
  r.render(scene,mirror46)''')
 sub('r.setScissorTest(false);r.setViewport','r.shadowMap.autoUpdate=true;r.setScissorTest(false);r.setViewport')
 return s
if __name__=='__main__':(d/'ready.html').write_text(apply((d/'before.html').read_text()))
