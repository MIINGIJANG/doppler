if(behind){
 const w=Math.min(356,W*.62,Math.max(125,W-205)),height=Math.round(w*.24)
 const x=(W-w)/2,y=W<480?66:13
 const close=Math.max(0,Math.min(1,((target?.[0]??-60)+48)/42))
 rear.aspect=w/height
 rear.fov=2*Math.atan((.41+.53*close)/rear.aspect)*180/Math.PI
 rear.position.set(0,1.76,-.7)
 rear.lookAt(0,1.76-(.023+.016*close)*50,49.3)
 rear.updateProjectionMatrix()
 const rw=Math.min(W,w),rh=rw/rear.aspect
 const hidden=[ego,route,...wedges],vis=hidden.map(o=>o.visible)
 const exposed=[amb,fire,police,truck,...fleet].filter(o=>o&&!o.visible&&o.position.z>=7&&o.position.z<225&&rearSet.has(o))
 try{
  hidden.forEach(o=>o.visible=false);exposed.forEach(o=>o.visible=true)
  r.setViewport(0,0,rw,rh);r.render(scene,rear)
  const surface=r.domElement,scale=r.getPixelRatio()
  g.save()
  try{
   g.fillStyle='#253040';g.beginPath();g.roundRect(x-3,y-3,w+6,height+6,14);g.fill()
   g.beginPath();g.roundRect(x,y,w,height,11);g.clip()
   g.translate(x+w,y);g.scale(-1,1)
   g.drawImage(surface,0,surface.height-Math.round(rh*scale),Math.round(rw*scale),Math.round(rh*scale),0,0,w,height)
  }finally{g.restore()}
  g.fillStyle='rgba(25,32,44,.6)';g.beginPath();g.roundRect(x+5,y+height-21,34,17,7);g.fill()
  g.fillStyle='white';g.textAlign='center';g.font='600 10px -apple-system,sans-serif';g.fillText('후방',x+22,y+height-9)
 }finally{
  r.setViewport(0,0,W,H);hidden.forEach((o,i)=>o.visible=vis[i]);exposed.forEach(o=>o.visible=false)
 }
}
