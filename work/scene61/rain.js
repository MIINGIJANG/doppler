function bus61(){
 const bus=clay('bus',0x608899,[-2.63,2.52],.47,1.05)
 for(const side of [-1,1]){
  box(bus,0x253747,side*1.159,1.97,0,.055,1.15,7.19)
  box(bus,0xe4e6df,side*1.19,1.16,0,.045,.21,7.29)
  for(let k=-2;k<=2;k++)box(bus,0x536876,side*1.19,1.97,k*1.31,.032,1.17,.06)
  box(bus,0xffebc6,side*.83,.76,-3.974,.39,.14,.04)
  box(bus,0xef4345,side*.96,.93,3.973,.17,.46,.04)
 }
 box(bus,0x263644,0,1.97,-3.964,2.03,1.32,.048)
 box(bus,0x233749,0,2.05,3.965,1.98,.88,.048)
 box(bus,0xe7e5db,0,3.08,.33,1.45,.15,2.76)
 return bus
}
const rain61=group(scene),drops61=new T.BufferGeometry(),water61=new Float32Array(6*1350)
drops61.setAttribute('position',new T.BufferAttribute(water61,3))
const sheet61=new T.LineSegments(drops61,new T.LineBasicMaterial({transparent:true,opacity:.31,color:0xcde1f5,depthWrite:false}))
sheet61.frustumCulled=false;rain61.add(sheet61)
const wet61=duskRoad.clone()
wet61.color.setHex(0x626e78);wet61.roughness=.24;wet61.metalness=.19
const sprays61=new T.InstancedMesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:flare,transparent:true,opacity:.36,depthWrite:false,color:0xd1dfeb,side:T.DoubleSide}),120)
const glints61=new T.InstancedMesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:flare,transparent:true,opacity:.57,depthWrite:false,blending:T.AdditiveBlending}),48)
rain61.add(sprays61,glints61);sprays61.frustumCulled=glints61.frustumCulled=false
const mist61=new T.Object3D(),color61=new T.Color()
function weather61(wet,time,speed,night,dusk,reduced,bridge){
 rain61.visible=wet
 asphalt.material=wet?wet61:duskRoad
 crossingPavement.material=wet?wet61:crossingPavement.userData.night
 if(!dusk)scene.background.setHex(night?0x17253f:wet?0xb8c6d1:0xd8e8f5)
 if(!wet)return
 wet61.color.setHex(night?0x465069:dusk?0x645f68:0x606a74)
 wet61.roughness=night?.19:.29
 scene.fog.near=44;scene.fog.far=181
 if(!night&&!dusk){scene.fog.color.setHex(0xb8c6d1);sun.intensity=1.03}
 const tick=reduced?0:time
 for(let i=0;i<water61.length;i+=6){
  const x=(i*.7351)%38-19,y=14-((i*1.2321+tick*13)%14),z=12-((i*2.789+tick*3)%64)
  if(bridge!=null&&Math.abs(z+bridge)<6.1&&y<7.3){water61.fill(-500,i,i+6);continue}
  water61[i]=x;water61[i+1]=y;water61[i+2]=z
  water61[i+3]=x+.047;water61[i+4]=y-.29;water61[i+5]=z+.22
 }
 drops61.attributes.position.needsUpdate=true
 let p=0,n=0
 for(const o of [ego,...fleet,truck,amb,fire,police]){
  if(!o?.visible||o.position.y>1||o.position.z< -75||n>=48)continue
  const sign=Math.cos(o.rotation.y);if(Math.abs(sign)<.8)continue
  const length=o===truck?4.5:o.userData.bus61?4:o===amb?3:2.35
  for(const side of [-1,1]){
   const x=o.position.x+side*.81,z=o.position.z+sign*length
   mist61.rotation.set(-Math.PI/2,0,0);mist61.position.set(x,.058,z+2.1);mist61.scale.set(.92,5.8,1);mist61.updateMatrix()
   glints61.setMatrixAt(n,mist61.matrix);glints61.setColorAt(n++,color61.setHex(sign>0?0xff3826:0xffefd1))
   if(speed<4)continue
   for(let k=0;k<3&&p<120;k++){
    const f=(tick*1.75+k/3)%1
    mist61.rotation.x=-.47;mist61.scale.set(.44+f*1.08,.47+f,1)
    mist61.position.set(x+side*.42*f,.25+f*.31,z+sign*(f*2.5-.28));mist61.updateMatrix()
    sprays61.setMatrixAt(p++,mist61.matrix)
   }
  }
 }
 glints61.count=n;sprays61.count=p
 glints61.instanceMatrix.needsUpdate=sprays61.instanceMatrix.needsUpdate=true
 if(glints61.instanceColor)glints61.instanceColor.needsUpdate=true
}
