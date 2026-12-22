// A 128 m repeating cable-stayed span. The carriageway keeps the original lane origin.
const river61=group(ground),spans61=group(river61)
{
 const water=box(river61,0x6fa1b6,-5.25,-9.5,-10,620,1,560)
 water.material.roughness=.28;water.material.metalness=.24
 const parts=new Map()
 function beam(col,x,y,z,w,h,l,pitch=0){
  if(!parts.has(col))parts.set(col,[])
  const m=new T.Matrix4().makeRotationX(pitch)
  m.scale(new T.Vector3(w,h,l));m.setPosition(x,y,z);parts.get(col).push(m)
 }
 for(const side of [-1,1]){
  const edge=-5.25+side*11.18
  box(river61,0x81919c,edge+side*1,-.42,-10,2.7,.83,490)
  box(river61,0xa7b3b8,edge+side*1.25,.32,-10,.52,.68,490)
  box(river61,0xb2bec5,edge,.28,-10,.6,.58,490)
  for(const y of [.68,1.08])box(river61,0x667d8d,edge,y,-10,.13,.094,490)
  for(let k=-4;k<=2;k++){
   const z=k*128-56
   for(let j=0;j<32;j++){
    beam(0x637687,edge,.82,z+4*j,.09,.56,.1)
    beam(0x98aebb,side*(98+11*Math.sin(j*7)),1,z+j*4,12,19+13*Math.sin(j*1.8),3.91)
   }
   beam(0xe1e1d9,edge+side*1.25,12,z,1.74,35,2.67)
   beam(0x337983,edge+side*1.25,22,z+1.36,.66,15,.12)
   beam(0xfbb673,edge+side*1.25,29.7,z,.42,.48,.42)
   for(const dir of [-1,1])for(let i=0;i<7;i++){
    const dy=18+i*1.62,dz=dir*(14+i*7.3)
    beam(0xe3ded2,edge+side*1.25,.62+dy/2,z+dz/2,.118,.118,Math.hypot(dy,dz),Math.atan2(dy,dz))
   }
   if(side===1)beam(0xd5d8d5,-5.25,25.6,z,25,1.56,2.3)
  }
 }
 for(const [color,matrices] of parts){
  const mat=new T.MeshStandardMaterial({color,roughness:.72})
  if(color===0xfbb673)mat.emissive.setHex(0xff4f09)
  const batch=new T.InstancedMesh(cube,mat,matrices.length)
  matrices.forEach((m,i)=>batch.setMatrixAt(i,m))
  batch.frustumCulled=false;spans61.add(batch)
 }
}
