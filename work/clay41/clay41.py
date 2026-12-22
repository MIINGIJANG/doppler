from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('color:col,metalness:.11,roughness:.36','color:col,metalness:.035,roughness:.51,envMapIntensity:.83')
 sub('tones.push(floor,floor,floor)','''const shoulder=soften((y-.64)/.44)*(1-soften((y-1.1)/.39))
   const value=floor*(.93+.07*shoulder)
   tones.push(value*(.94+.06*low),value*(.97+.03*low),value)''')
 sub('shade(p,3.66,size*1.29);shade(p,2.83,size*1.18)','''shade(p,3.86,size*1.33);shade(p,2.79,size*1.19)
 if(type==='sedan'||type==='suv'){
  const lamp=p.getObjectByName('visual-ruby')
  if(lamp){lamp.material=lamp.material.clone();p.userData.brakeLamp=lamp.material}
 }''')
 sub('for(const w of ego.children.filter(o=>o.name===\'wheel\')){',"""const footprint=new T.PlaneGeometry(.64,1.06)
function tirePads(car){
for(const w of car.children.filter(o=>o.name==='wheel')){""")
 sub('new T.PlaneGeometry(.59,.97),sm','footprint,sm')
 sub('contactPatch=true;ego.add(pad)\n}',"""contactPatch=true;car.add(pad)
}
}
tirePads(ego)""")
 sub('crossover(shadeColor):car(shadeColor))','crossover(shadeColor):car(shadeColor));tirePads(obj)')
 sub('place(obj,x,q.y,q.h)',"""place(obj,x,q.y,q.h)
const lamp=obj.userData.brakeLamp
if(lamp){
 let brake=0
 if(live&&q.c?.pos&&t>.24&&junction.visible){
  const p=q.c.pos(t)[0],v=(p-q.c.pos(t-.12)[0])*q.s/.12
  const prev=(q.c.pos(t-.12)[0]-q.c.pos(t-.24)[0])*q.s/.12
  brake=Math.min(1,Math.max(0,(prev-v)*3,1-v))
 }
 lamp.emissiveIntensity=.68+3.6*brake
}""")
 sub('const span=12.3+local(7)*2.16','const span=14.8')
 sub('const depth=(variety===3?12.5:9.9)+local(6)*1.5','const depth=11.5')
 sub('13.48+depth/2-5.8+seed*1.2','7.3+depth/2')
 sub('box(ground,0xd3c8b8,x+s*6,-.18,-10,12,.32,490)','box(ground,0xc4cbd0,x+s*6,-.18,-10,12,.32,490)')
 sub('box(marks,0xf6f7fa,x,.065,-8*j,.26,.14,8)',"""{
 box(marks,0xdce1e5,x,.071,-8*j,.28,.15,8)
 box(marks,0x535e6b,x-s*.245,.007,-8*j,.21,.01,8)
}""")
 sub('for(let side of [-1,1]){box(blocks,white,x,b.z2',"""for(let side of [-1,1]){
 box(blocks,0x566576,x,b.z1+.08,z+side*(l/2-.04),w,.17,.16)
 box(blocks,0x788999,x,b.z1-.13,z+side*l*.32,w,.26,.35)
}
for(let side of [-1,1]){box(blocks,white,x,b.z2""")
 sub('(38-Math.abs(rx??38))/29','(56-Math.abs(rx??56))/46')
 sub('rise*rise*(3-2*rise)','rise*rise*rise*(10+rise*(6*rise-15))')
 sub('const u=Math.min(1,(now-moveStart)/480)\n const rest=(1-u)**3*(1+3*u)','const u=Math.min(1,(now-moveStart)/550)\n const rest=1-u*u*u*(10+u*(6*u-15))')
 sub('Math.abs(o.position.z+marks.position.z+rx)>10','Math.abs(o.position.z+marks.position.z+rx)>(o.scale.z===8?11.5:9.325)')
 sub('const bridgeGlass=', 'const deckGhost=new Map()\nconst bridgeGlass=')
 sub("if(b.kind==='deck'){","if(b.kind==='deck'){\nconst startDeck=blocks.children.length")
 sub('w,.025,.09)}','w,.025,.09)}\nfor(const part of blocks.children.slice(startDeck))part.userData.deckDetail=true')
 sub('const rearSet=new Set();',(d/'fade.js').read_text()+'const rearSet=new Set();')
 return s
if __name__=='__main__':(d/'ready.html').write_text(apply((d/'before.html').read_text()))
