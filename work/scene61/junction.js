// Low refuge curbs outside the carriageway and a pair of coloured straight-through guides.
for(const sign of [-1,1]){
 for(let i=-4;i<=4;i++)box(junction,sign>0?0xe5a2ba:0x8ecab9,-5.25+sign*7,.034,i*1.55,.24,.008,1.05)
 for(const side of [-1,1]){
  const x=-5.25+side*16.65,z=sign*10.14
  const island=mesh(junction,new T.CylinderGeometry(1,1.06,.18,20),0x9ca398,x,.19,z)
  island.scale.set(1.77,1,1.08)
  mesh(junction,foliage,0x718f60,x,.49,z).scale.set(1.52,.48,.88)
 }
}
if(typeof document.createElement('canvas').getContext('2d').strokeRect==='function'){
 const cv=document.createElement('canvas');cv.width=512;cv.height=140
 const c=cv.getContext('2d')
 c.fillStyle='#176854';c.fillRect(0,0,512,140);c.strokeStyle='#ecf6ee';c.lineWidth=6;c.strokeRect(6,6,500,128)
 c.textAlign='center';c.fillStyle='white';c.font='bold 67px sans-serif';c.fillText('↑  중앙대로',256,93)
 const sign=new T.CanvasTexture(cv);sign.colorSpace=T.SRGBColorSpace
 const panel=new T.Mesh(new T.PlaneGeometry(2.5,.685),new T.MeshBasicMaterial({map:sign}))
 panel.position.set(3.27,5.33,9.18);junction.add(panel)
}
