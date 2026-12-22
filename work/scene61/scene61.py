from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 def before(a,b):sub(a,b+'\n'+a)
 before('<div class="seg" role="group" aria-label="도시 조명"', '''<div class="field row"><p class="lab">날씨</p><div class="seg" role="group" aria-label="날씨"><button data-weather="dry" aria-pressed="true">맑음</button><button data-weather="rain" aria-pressed="false">비</button></div></div>
<div class="field row"><p class="lab">도로 형태</p><div class="seg" role="group" aria-label="도로 형태"><button data-roadshape="flat" aria-pressed="false">직선</button><button data-roadshape="rolling" aria-pressed="true">곡선·경사</button></div></div><p class="help" style="margin:4px 0 14px">날씨와 도로 형태는 주행 화면에만 반영돼요.</p>''')
 before(" const lights=[...document.querySelectorAll('[data-light]')]",''' for(const key of ['weather','roadshape']){
  const choices=document.querySelectorAll('[data-'+key+']')
  for(const button of choices)button.onclick=()=>{
   document.getElementById('driveView').dataset[key]=button.dataset[key]
   for(const el of choices)el.setAttribute('aria-pressed',String(el===button))
   globalThis.refreshDrive?.()
  }
 }''')
 before('    const P = (x, y) => { const z = x - mx + D0;',"""    const bend61=document.getElementById('driveView').dataset.roadshape==='flat'?0:Math.cos(mx/132)*.00138
    const offset61=x=>{const a=Math.max(0,x-mx-10);return bend61*a*a/(1+a/150)}""")
 sub('[cx - y * f / z, hz + camH * f / z]', '[cx + (offset61(x)-y) * f / z, hz + camH * f / z]')
 sub('g.moveTo(a[0], a[1]); g.lineTo(b[0], b[1]); g.lineTo(c[0], c[1]); g.lineTo(d[0], d[1]); g.closePath(); g.fill(); };\n    g.fillStyle = (night?', '''g.moveTo(...a);const n=covered||!bend61?1:Math.ceil((x1-x0)/10)
    for(let i=1;i<n;i++)g.lineTo(...P(x0+(x1-x0)*i/n,y0));g.lineTo(...b);g.lineTo(...c)
    for(let i=n-1;i>0;i--)g.lineTo(...P(x0+(x1-x0)*i/n,y1));g.lineTo(...d);g.closePath();g.fill() };
    g.fillStyle = (night?''')
 sub('return bend61*a*a','return covered?0:bend61*a*a')
 before('const cube=new T.BoxGeometry()', (d/'curve.js').read_text())
 sub('let o=mesh(p,cube,c,x,y,z);o.scale.set(w,h,l);return o}', 'let o=mesh(p,l>90?long61:p===blocks&&w>120?deck61:cube,c,x,y,z);o.scale.set(w,h,l);return o}')
 sub('const height=[7.6,10.6,13.9,16.2]', 'const height=[5.6,10.6,17.9,22.2]')
 before('const treeStart=city.children.length;', (d/'front.js').read_text())
 before('const signalHeads56=',(d/'junction.js').read_text())
 sub('box(blocks,0x8797a7,x,y-.425,z,w+1.3,.84,l+3.82)', '''box(blocks,0xb6b2a7,x,y-.35,z,w+1.4,.7,l+3.82)
 for(const side of [-1,1]){
  box(blocks,0xaaa99e,x,y-1.15,z+side*1.9,w+.42,.52,2.55).rotation.x=-side*.48
  box(blocks,0xd7b680,x,y-.71,z+side*3,w+.15,.08,.67)
 }''')
 sub('const startDeck=blocks.children.length','''const startDeck=blocks.children.length
 for(const side of [-1,1]){
  box(blocks,0x41484c,x,b.z1-.15,z+side*4.3,w,.38,.63)
  const glow=box(blocks,0xffc27e,x,b.z1-.07,z+side*4.95,33,.08,.13)
  glow.material.emissive.setHex(0xffaf52)
  const wash=box(blocks,0x858589,x,b.z1-.055,z+side*2.6,32,.11,2.6)
  wash.material.emissive.setHex(0x472810)
 }''')
 sub('let obj=fleet[key]','''const transit=q.s===-1&&q.y>8&&(key%5===0||key===4)
let obj=fleet[key]
if(obj&&!!obj.userData.bus61!==transit){
 const alt=obj.userData.alternate61
 if(alt){obj=fleet[key]=alt}
 else{
  const fresh=casts(transit?bus61():car(0x89959d));tirePads(fresh)
  fresh.userData.bus61=transit;fresh.userData.alternate61=obj;obj.userData.alternate61=fresh
  obj=fleet[key]=fresh
 }
}''')
 before('const mirror46=new T.PerspectiveCamera', (d/'rain.js').read_text())
 sub("const raw=profiles[type],tall=type==='van'||type==='truck'", """profiles.bus=[[-4,.03,1.5,1.8,.45],[-3.96,1.02,1.27,2.7,.29],[-3.66,1.18,1.24,3.02,.28],[-2.1,1.19,1.24,3.09,.27],[2.5,1.19,1.24,3.09,.27],[3.74,1.17,1.24,3.02,.28],[3.97,1.02,1.24,2.83,.3],[4,.05,1.25,2.5,.34]]
 const raw=profiles[type],tall=type==='van'||type==='truck'||type==='bus'""")
 sub("const size=type==='truck'?9:", "const size=type==='bus'?8:type==='truck'?9:")
 sub('obj=fleet[key]=casts(key%3===1?crossover(shadeColor):car(shadeColor));tirePads(obj)', '''obj=fleet[key]=casts(transit?bus61():key%3===1?crossover(shadeColor):car(shadeColor));tirePads(obj);obj.userData.bus61=transit''')
 sub('const shadeColor=[0x778897,0xb5b2aa,0x657477,0xd4c7b5][key%4]', 'const shadeColor=[0x778897,0xb5b2aa,0x657477,0xd4c7b5,0x52677b,0xa29a90,0x82888b][key%7]')
 before('r.render(scene,cam);g.drawImage', '''const settings61=document.getElementById('driveView').dataset
 const rolling61=settings61.roadshape!=='flat'&&(!tun||exit&&exit.d>79)
 curve61.value.set(rolling61?.00138*Math.cos(mx/132):0,rolling61?.00039*Math.sin(mx/94+.55):0,over?1:0,rx??0)
 weather61(settings61.weather==='rain'&&!tun,live?t:mx*.06,speed,night47,useDusk,reduced,over?rx:null)''')
 sub('const gap=ov?7:8.35','const gap=ov?10.5:15.5')
 sub('const setback=7.8,depth=11.5,halfLength=(16-1.2)/2','const setback=7.8,depth=11.5,halfLength=14.45/2')
 sub('if(cr&&Math.abs(x-XI)<9.325)','if(cr&&Math.abs(x-XI)<12.88)')
 sub('>곡선·경사</button>', '>곡선·경사</button><button data-roadshape="bridge" aria-pressed="false">교량</button>')
 sub('날씨와 도로 형태는 주행 화면에만 반영돼요.', '화면 연출 전용 · 교차로, 고가, 터널, 방음벽 구간은 기존 도로를 사용해요.')
 sub('box(ground,0xc4cbd0,x+s*16,-.18,-10,32,.32,490)', 'shoulders61.push(box(ground,0xc4cbd0,x+s*16,-.18,-10,32,.32,490))')
 before('const tunnelWallTop=',"const shoulders61=[]\n"+(d/'river.js').read_text())
 before('city.visible=!tun||!!exit;',"""const isRiver61=document.getElementById('driveView').dataset.roadshape==='bridge'&&rx==null&&!tun&&!ws?.boxes?.some(b=>b.kind==='wall')
 river61.visible=isRiver61
 if(isRiver61)spans61.position.z=mx%128
 for(const shoulder of shoulders61)shoulder.visible=!isRiver61""")
 sub('city.visible=!tun||!!exit;', 'city.visible=!isRiver61&&(!tun||!!exit);')
 before('    // Uniform street setback',"""    const riverMode61=document.getElementById('driveView').dataset.roadshape==='bridge'&&!covered&&XI==null&&!(G?G.wall:!home58&&opt.wall)
    if(riverMode61)quad(xN,xF,-300,300,night?'#244a64':'#a7d5ea')""")
 sub('if(covered||XI!=null&&Math.abs(x-XI)<gap+7.63)','if(riverMode61||covered||XI!=null&&Math.abs(x-XI)<gap+7.63)')
 return s
