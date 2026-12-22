from pathlib import Path
d=Path(__file__).parent
def apply(s,block=False):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 # Compute the opening in bridge coordinates, including the full depth of all street props.
 sub('const halfGap=deck?(deck.x2-deck.x1)*.5+1.0:8.35;', 'const halfGap=deck?(deck.x2-deck.x1)*.5+4.5:8.35;')
 sub('const omit=+(Math.abs(center-z)<halfGap+half);','const omit=+(Math.abs(center-z)<halfGap+half && !(deck&&half===3.99));')
 sub('let o=box(blocks,0x98acbe,x,b.z1+y/2,z,w,y,l);',"""// Visual clear span. Preserve the scene used for sound propagation.
if(over&&b.kind==='pier'){
 if(Math.abs(x+5.25)<1)continue
 x=-5.25+Math.sign(x+5.25)*13.25
 w=1.22;l=3.2
}
let o=box(blocks,0x98acbe,x,b.z1+y/2,z,w,y,l);""")
 sub('place(ev,target[0],target[1]+my,h,target[2])','''place(ev,target[0],target[1]+my,h,target[2])
if(over)ev.visible=Math.abs(target[0])<230&&Math.abs(target[1]+my)<100''')
 sub('const fade=Math.min(1,Math.max(0,(12-rx)/5),Math.max(0,(rx+31)/7))','''// Intersect the original camera-to-roof ray with the 7 m deck.
 const intercept=cam.position.z*Math.min(1,Math.max(0,(7-1.5)/Math.max(.01,cam.position.y-1.5)))
 const dist=Math.abs(rx+intercept)
 const fade=cam.position.y>5.85?Math.min(1,Math.max(0,(10-dist)/3.5)):0''')
 sub('const alpha=1-.84*fade','const alpha=1-.92*fade')
 sub('if(alpha<1)part.material.opacity=alpha','if(alpha<1)part.material.opacity=alpha*base.opacity')
 sub('ev.traverse(o=>{if(o.isMesh&&!o.material.transparent)o.castShadow=!over;});','''ev.traverse(o=>{
   if(o.isMesh)o.castShadow=!over&&!o.material.transparent&&!o.userData.cosmeticShell
   if(o.userData.contactPatch)o.visible=!over
 });''')
 sub('const startDeck=blocks.children.length','''const startDeck=blocks.children.length
 o.material=deckSurface55
 for(const side of [-1,1]){
  box(blocks,0xced6df,x,b.z2-.28,z+side*5.99,w,.51,.09)
  box(blocks,0x485969,x,b.z2-.6,z+side*5.97,w,.12,.11)
 }''')
 sub('const bridgeGlass=new T.MeshStandardMaterial',"""const deckSurface55=new T.MeshStandardMaterial({color:0x687581,roughness:.87})
const bridgeGlass=new T.MeshStandardMaterial""")
 if block:
  sub('r.render(scene,cam);g.drawImage',"""if(over){
  if(!scene.userData.grey55){
   const matte=new T.MeshStandardMaterial({color:0xa2a6ab,roughness:1})
   scene.userData.grey55=matte
   for(const o of city.children)o.material=matte
   for(const o of blocks.children)if(o.material!==bridgeGlass)o.material=matte
   bridgeGlass.opacity=0
  }
 }
r.render(scene,cam);g.drawImage""")
 else:
  sub("if(b.kind==='para'){\n o.material=bridgeGlass;",(d/'wall.js').read_text().rstrip())
  sub('color:0x86bcd7,roughness:.24,metalness:.03,transparent:true,opacity:.23','color:0x92cfe0,roughness:.31,metalness:.04,transparent:true,opacity:.15')
  sub('x,b.z2+.044,z,w,.085,l+.06','x,b.z1+2.03,railZ,w,.058,.088')
  sub("edge.userData.kind='paraEdge';","edge.userData.kind='paraEdge';edge.userData.deckDetail=true;")
 return s
if __name__=='__main__':
 import sys
 block='block' in sys.argv
 (d/('block.html' if block else 'ready.html')).write_text(apply((d/'before.html').read_text(),block))
