from pathlib import Path
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 # Keep the underlay below the curved road across the entire 700 m span.
 sub('new T.PlaneGeometry(1,1),0xd3c8b8,-5.25,-.055','new T.PlaneGeometry(1,1,1,192),0xd3c8b8,-5.25,-.12')
 sub(' city.add(batch);const backRow=', ''' batch.castShadow=items[0].geometry===foliage||items.some(o=>o.scale.y>6&&o.scale.x>8)
 batch.receiveShadow=items[0].userData.paving===true
 city.add(batch);const backRow=''')
 sub('let v=134+(seed>>>28);','''const n=i>>2,u=n%256,vv=n>>8
 const grain=(seed>>>26)-32
 const seam=Math.abs(u-128)<1?5:0
 let v=143+grain*.68+2*Math.sin(.2*u+.11*Math.cos(vv*.24))-seam;''')
 sub('tex.repeat.set(6,82)','tex.repeat.set(8,148)')
 sub('bumpScale:.006','bumpScale:.015')
 sub('const mirror46=new T.PerspectiveCamera',Path(__file__).with_name('light.js').read_text()+'\nconst mirror46=new T.PerspectiveCamera')
 sub('r.render(scene,cam);g.drawImage','''lighting62(mx,t,night47,useDusk,tun,over,rx,settings61.weather==='rain',target,sir,VT,reduced,my,isRiver61)
r.render(scene,cam);g.drawImage''')
 sub('const tone=local(40+level*3+(k>0?1:0))>.69?0x65869b:pane;', '''const value62=local(40+level*3+(k>0?1:0))
  const tone=value62>.82?0x819096:value62>.62?0x677d8b:pane;''')
 sub('const lamp=mats.get(0xe7edf2)', '''for(const [key,hue] of [[0x819096,0xffc580],[0x677d8b,0xaacefa]]){
  const window62=mats.get(key)
  if(window62){window62.emissive.setHex(hue);window62.emissiveIntensity=night47?.94:useDusk?.34:0}
 }
 const lamp=mats.get(0xe7edf2)''')
 sub('night47?(warm?.52:.19):useDusk?.23:0','night47?(warm?.085:.03):useDusk?.08:0')
 return s
