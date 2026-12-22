from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('for(let j=-4;j<28;j++){','for(let j=-4;j<40;j++){')
 for a,b in [('far.elements[14]-=256','far.elements[14]-=352'),('streetZ-256','streetZ-352'),('backRow.position.z=512','backRow.position.z=704'),('city.position.z=mx%256','city.position.z=mx%352'),('city repeats every 256','city repeats every 352')]:sub(a,b)
 sub('0xe4d6be,0xc3a994,0x9eb6c7,0xe6e6e2,0xa6b0b8,0xd3c4b1','0xe5d8c6,0xc7ac98,0x9eb7c4,0xe2e5e1,0xadb9bb,0xd6c9b9')
 sub('facades[(variety+(local(11)>.52?1:0))%facades.length]','facades[Math.floor(local(11)*facades.length)]')
 sub('[7.7,11.2,14.9,17.2][variety]+local(4)*[3,5.7,7.1,8.1][variety]','[7.6,10.6,13.9,16.2][variety]+local(4)*[3,5,6,8][variety]+3*(1+Math.sin(j*Math.PI/11+s))')
 sub('variety===3?3.28:variety===2?1.44:.62','variety===3?1.8+local(8)*1.9:variety===2?1.14:.48')
 sub('roughness:.86,metalness:.025','roughness:.76,metalness:.018')
 sub('useDusk?0x929cb3:0x949fad','useDusk?0x898fa7:0x909ca7')
 sub('const rowStart=city.children.length;\nlet z=-j*8','''const rowStart=city.children.length;
let z=-j*8
const pavement=box(city,0xd6d6d0,x+s*3.88,-.006,z,7.52,.244,7.985)
pavement.userData.paving=true''')
 sub('streetHalf=j%2===0?7.63:1.4','streetHalf=city.children[i].userData.paving?3.99:j%2===0?7.63:1.4')
 sub('box(city,0x8796a7,x+s*1.3,.28,z,.233,.55,.233)','')
 sub('x+s*.29,6.36,z,2.12,.09,.12','x+s*.34,6.36,z,2.01,.078,.104')
 sub('x-s*.63,6.31,z,.9,.11,.26','x-s*.63,6.31,z,.72,.095,.235')
 sub('box(junction,dark,x-s*5,5.4,s*9,1.75,.6,.36)','''box(junction,dark,x-s*5,5.4,s*9,1.75,.6,.36)
 for(const k of [-.5,0,.5])box(junction,0x202e3b,x-s*(5-k),5.62,s*9+.257,.43,.045,.23)
 box(junction,0x425361,x-s*5,5.19,s*9+.18,1.68,.035,.04)''')
 sub('for(let s of [-1,1]){\nconst corner=-5.25+s*11.6','''mats.get(0xff272c).emissive.setHex(0xff1926)
mats.get(0xff272c).emissiveIntensity=1.1
for(let s of [-1,1]){
const corner=-5.25+s*11.6''')
 sub('box(blocks,0x8797a7,x,y-.425,z,w+1.3,.84,l+3.82)','''box(blocks,0x8797a7,x,y-.425,z,w+1.3,.84,l+3.82)
box(blocks,0x657887,x,y-.89,z,w+.48,.13,l+1.1)''')
 sub('const rearPool=new Set();','const mirror46=new T.PerspectiveCamera(19,4,.15,290)\nconst rearPool=new Set();')
 sub('r.render(scene,cam);g.drawImage(r.domElement,0,0,W,H)','r.render(scene,cam);g.drawImage(r.domElement,0,0,W,H)\n'+(d/'mirror.js').read_text())
 return s
if __name__=='__main__':(d/'ready.html').write_text(apply((d/'before.html').read_text()))
