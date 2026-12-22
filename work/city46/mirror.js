if(behind&&target&&target[0]<-3&&H>205){
 const width=Math.min(W*.48,295,H*1.05),height=Math.min(width/3.75,H*.178)
 const left=(W-width)/2,top=W<620?53:15
 const pixels=r.getPixelRatio()
 mirror46.aspect=width/height
 mirror46.fov=2*Math.atan(Math.tan(.53)/mirror46.aspect)*180/Math.PI
 mirror46.updateProjectionMatrix()
 mirror46.position.set(0,1.66,1.12)
 mirror46.lookAt(0,1.03,21)
 const marker=senseMarker.visible
 try{
  ego.visible=route.visible=senseMarker.visible=false
  for(const o of rearSet)o.visible=true
  r.setViewport(0,0,width,height);r.setScissor(0,0,width,height);r.setScissorTest(true)
  r.render(scene,mirror46)
  g.save()
  g.beginPath();g.roundRect(left,top,width,height,12);g.clip()
  g.translate(left+width,top);g.scale(-1,1)
  const sh=Math.round(height*pixels)
  g.drawImage(r.domElement,0,r.domElement.height-sh,Math.round(width*pixels),sh,0,0,width,height)
  g.restore()
  g.beginPath();g.roundRect(left,top,width,height,12);g.strokeStyle='#1a2636';g.lineWidth=3;g.stroke()
 }finally{
  r.setScissorTest(false);r.setViewport(0,0,W,H)
  for(const o of rearSet)o.visible=false
  ego.visible=route.visible=true;senseMarker.visible=marker
 }
}
