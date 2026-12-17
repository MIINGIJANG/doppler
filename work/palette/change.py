from pathlib import Path
p=Path('work/link')
s=Path('work/palette/link').read_text()
for a,b in {'0xb5bbc2':'0x727e8c','0xe3e6ea':'0xd3c8b8','0xdce3e9':'0x65869b','0xf6f8fa':'0xf3e3cf','0xf3f5f7':'0xdbcebc','0xf1f4f7':'0xeadfcf','0xc2cdd9':'0x6595ae','0xb8c9d3':'0x47798d','0x93a09f':'0x76563e','0xdde5e1':'0x799548','0xa7bbb3':'0x468349','0x91aca7':'0x468752','0xc3cdd5':'0x996442','0xb5c3cf':'0xaf774e','0xc6d3dc':'0x6092a8','0xb5c6d4':'0x42687b','0xf5f7f9':'0xf6e4cb','0xe6edf1':'0xe3dacd','0xd5dce1':'0xd9cbb9','0x93a2af,0xaeb9c4,0x8896a6,0xc1c8cf':'0x28496d,0xc8cfd5,0x354143,0xe7e4db','dy>3?0xc7d6d2:0xb0c4bf':'dy>3?(seed>0?0x7da840:0x509555):(seed>0?0x4f812e:0x286b45)'}.items():s=s.replace(a,b)
s=s.replace('const asphalt=', 'const facades=[0xf1d7ad,0xc89071,0x8caabc,0xefe8d8,0xb8afa0,0xdcb697]\nconst asphalt=').replace('box(city,0xe9edf1,','box(city,facades[Math.floor((seed+1)*2.99)],').replace("b.kind==='bld'?0xeff1f5","b.kind==='bld'?facades[b.id%facades.length]")
s=s.replace('box(junction,0x727e8c,0,0,0,200,.052,15).receiveShadow=true','const crossingPavement=box(junction,0x727e8c,0,0,0,200,.052,15);crossingPavement.receiveShadow=true')
p.write_text(s)
s=Path('work/palette/reality_upgrade.py').read_text().replace('let v=65+(seed>>>27)','let v=134+(seed>>>28)').replace('0x8794aa,map','0x929cb3,map').replace('new T.Color(0xf7f8fa)','new T.Color(0x79bdf2)').replace('0xb09eb0:0xf7f8fa','0xe3a582:0xc0e2f8').replace('0xaac6fa:0xffffff','0xb6ceff:0xdcefff').replace('0x68566b:0xbac1ca','0x997676:0xcdbba4').replace('0xffc08b:0xfffcfa','0xffbb76:0xffefcf').replace('2.05:1.52','2.32:1.88').replace('1.58:2.26','1.89:2.12').replace('asphalt.material=useDusk?duskRoad:oldRoad','''asphalt.material=useDusk?duskRoad:oldRoad
 if(!crossingPavement.userData.night){
  const night=duskRoad.clone()
  if(night.map){night.map=duskRoad.map.clone();night.map.repeat.set(47,3);night.map.needsUpdate=true;night.bumpMap=night.map}
  crossingPavement.userData.night=night
 }
 crossingPavement.material=useDusk?crossingPavement.userData.night:oldRoad
 for(const key of [0x6595ae,0x47798d,0x6092a8,0x42687b,0x65869b]){
  const pane=mats.get(key);if(!pane)continue
  pane.roughness=.23;pane.metalness=.35
  pane.emissive.setHex(useDusk?(key===0x42687b||key===0x65869b?0xffa049:0x91492c):0x000000)
  pane.emissiveIntensity=useDusk?.32:0
 }''')
Path('work/reality_upgrade.py').write_text(s)
