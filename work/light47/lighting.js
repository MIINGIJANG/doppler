if(lastDuskMode!==light47){
 const base=getDayEnv()
 scene.background=useDusk?duskSky:new T.Color(night47?0x17253f:0xd8e8f5)
 scene.environment=useDusk&&duskSky.isTexture?duskSky:base
 scene.environmentIntensity=night47?.28:useDusk?.84:.94
 asphalt.material=duskRoad
 duskRoad.color.setHex(night47?0x657790:useDusk?0x898fa7:0x909ca7)
 duskRoad.roughness=night47?.59:useDusk?.68:.79
 if(!crossingPavement.userData.night){
  const night=duskRoad.clone()
  if(night.map){night.map=duskRoad.map.clone();night.map.repeat.set(47,3);night.map.needsUpdate=true;night.bumpMap=night.map}
  crossingPavement.userData.night=night
 }
 crossingPavement.material=crossingPavement.userData.night
 crossingPavement.material.color.copy(duskRoad.color)
 crossingPavement.material.roughness=duskRoad.roughness
 for(const key of [0x6595ae,0x47798d,0x6092a8,0x42687b,0x65869b]){
  const pane=mats.get(key);if(!pane)continue
  pane.roughness=.38;pane.metalness=.19
  const warm=key===0x42687b||key===0x65869b
  pane.emissive.setHex(warm?0xffb979:0x7696cc)
  pane.emissiveIntensity=night47?(warm?.52:.19):useDusk?.23:0
 }
 const lamp=mats.get(0xe7edf2)
 if(lamp){lamp.emissive.setHex(0xffedbf);lamp.emissiveIntensity=night47?2.6:useDusk?.85:0}
 visualMats.head.emissiveIntensity=night47?2.1:useDusk?.88:.35
 sun.color.setHex(night47?0xbad4ff:useDusk?0xffbb76:0xfff1df)
 ambient.color.setHex(night47?0xa4c5ff:useDusk?0xb6ceff:0xdcefff)
 ambient.groundColor.setHex(night47?0x6c7391:useDusk?0x997676:0xbabec7)
 lastDuskMode=light47
}
sun.intensity=tun?.4:night47?.58:useDusk?2.12:1.72
ambient.intensity=tun?1.75:night47?1.04:useDusk?1.7:1.94
scene.fog.near=night47?78:94
scene.fog.far=night47?225:259
scene.fog.color.setHex(tun?0x8697ab:night47?0x17253f:useDusk?0xe3a582:0xd8e8f5)
