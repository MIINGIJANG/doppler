// Reuse the original normals and paint, sampling every third longitudinal ring.
const shells45=new WeakMap()
function lightShell45(base){
 if(shells45.has(base))return shells45.get(base)
 const n=base.userData.dopplerRings,end=base.attributes.position.count-n
 const coarse=new T.BufferGeometry(),faces=[]
 for(const [name,attr] of Object.entries(base.attributes))coarse.setAttribute(name,attr)
 for(let a=0;a<end;a+=3*n){
  const b=Math.min(a+3*n,end)
  for(let j=0;j<n;j++){
   const k=(j+1)%n
   faces.push(a+j,b+j,b+k,b+k,a+k,a+j)
  }
 }
 for(let j=1;j<n-1;j++)faces.push(0,j,j+1,end,end+j+1,end+j)
 coarse.setIndex(faces);shells45.set(base,coarse);return coarse
}
function vehicleLOD45(obj,distance){
 const far=distance>(obj.userData.far45?57:65)
 if(far===obj.userData.far45)return
 obj.userData.far45=far
 for(const part of obj.children){
  if(part.name==='wheel')part.userData.spin.children[0].geometry=far?farWheel45:wheelGeo
  else if(part.name==='sedan'||part.name==='suv'){
   const full=part.userData.full45??=part.geometry
   part.geometry=far?lightShell45(full):full
  }else if(part.name==='visual-lip'||part.name==='visual-plate'||part.geometry===footprint)part.visible=!far
 }
}
