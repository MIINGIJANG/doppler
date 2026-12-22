if(over&&live&&globalThis.qa55){
 const q=globalThis.qa55,now=performance.now()
 if(q.last&&t>1&&t<21)q.ms.push(now-q.last)
 q.last=now;q.speed.push(speed)
 if(q.snap!=null){
  const k=q.snap
  let clearance=Infinity,collision=0
  for(const {batch,records} of streetTiles){
   const m=new T.Matrix4()
   const geo=batch.geometry
   if(!geo.boundingBox)geo.computeBoundingBox()
   for(let i=0;i<records.length;i++){
    batch.getMatrixAt(i,m)
    if(m.elements[13]<-500)continue
    const a=geo.boundingBox.clone().applyMatrix4(m)
    if(a.max.y<5.5)continue
    const dz=city.position.z+batch.position.z+rx
    const gap=Math.max(a.min.z+dz,-a.max.z-dz)-6.05
    clearance=Math.min(clearance,gap)
    if(gap<0)collision++
   }
  }
  ;(q.samples??=[]).push({t,clearance,collision,eye:cam.position.toArray(),patch:amb.children.filter(o=>o.visible&&o.userData.contactPatch).length})
  g.canvas.toBlob(blob=>fetch('/STAGE-'+k+'.png',{method:'POST',body:blob}))
  q.snap=null
 }
 if(amb.visible)amb.traverse(o=>{if(o.castShadow)q.bad++})
 if(t>21&&!q.done){
  q.done=true
  const ms=q.ms.sort((a,b)=>a-b)
  const stats={frames:ms.length,fps:1000*ms.length/ms.reduce((x,y)=>x+y,0),p95:ms[Math.floor(ms.length*.95)],slow:ms.filter(x=>x>50).length,cast:q.bad,speed:[Math.min(...q.speed),Math.max(...q.speed)],captures:q.i,samples:q.samples}
  document.title=JSON.stringify(stats);fetch('/STAGE-perf.json',{method:'POST',body:JSON.stringify(stats)})
 }
}
