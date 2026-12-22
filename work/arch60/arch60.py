from pathlib import Path
def apply(s):
 def span(a,b,v):
  nonlocal s
  i=s.index(a);j=s.index(b,i);s=s[:i]+v+s[j:]
 span('const tunnelUnderside=', '// Batches are',Path(__file__).with_name('vault.js').read_text())
 span(' tunnelFixtures.push',' tunnelSeams.push',''' tunnelFixtures.push([rail,7.13,z,1.06,.23,.72,side*.58]);
 tunnelDiffusers.push([rail-side*.081,7.006,z,.86,.065,.52,side*.58]);
''')
 s=s.replace('rail=-5.25+side*6;', 'rail=-5.25+side*8.45;')
 s=s.replace('items.forEach(([x,y,z,w,h,l],i)=>{','items.forEach(([x,y,z,w,h,l,tilt=0],i)=>{transform.rotation.z=-tilt;')
 s=s.replace('new T.MeshStandardMaterial({color:0xcac8ba,emissive:0xfff2d7,emissiveIntensity:1.34,roughness:.42})','new T.MeshBasicMaterial({color:0xffdc94})')
 span(' box(tunnel,0x626c76,-5.25,7.01','const facades=', ''' for(const side of [-1,1])box(tunnel,0x625445,-5.25+side*10.83,1.85,face,.31,3.7,.46)
}
''')
 s=s.replace('x-side*.226,2.85,z,.016,4.08','x-side*.226,2.26,z,.016,2.82')
 span('sun.intensity=tun?.4','for(const [o,s] of beacons', '''const warmth60=tun?1-lift59:0
sun.intensity=T.MathUtils.lerp(night47?.58:useDusk?2.12:1.72,.42,warmth60)
ambient.intensity=T.MathUtils.lerp(night47?1.04:useDusk?1.7:1.94,2.15,warmth60)
sun.color.setHex(night47?0xbad4ff:useDusk?0xffbb76:0xfff1df).lerp(amber60,warmth60)
ambient.color.setHex(night47?0xa4c5ff:useDusk?0xb6ceff:0xdcefff).lerp(amber60,warmth60)
ambient.groundColor.setHex(night47?0x6c7391:useDusk?0x997676:0xbabec7).lerp(bounce60,warmth60)
scene.environmentIntensity=T.MathUtils.lerp(night47?.28:useDusk?.84:.94,.32,warmth60)
scene.fog.near=night47?78:94
scene.fog.far=night47?225:259
scene.fog.color.setHex(night47?0x17253f:useDusk?0xe3a582:0xd8e8f5).lerp(night47?deep60:haze60,warmth60)
''')
 return s
