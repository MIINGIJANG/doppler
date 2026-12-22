// Real-time and replay use the same simulation clock. No lights are fed into detection.
const mildLights=matchMedia('(prefers-reduced-motion: reduce)')
const indicators39=[],spill39=[]
for(const sign of [-1,1]){
 const lamp=new T.Mesh(new T.SphereGeometry(1,12,8),new T.MeshBasicMaterial({color:0xffaa19}))
 lamp.position.set(sign*.71,.706,2.36)
 lamp.scale.set(.143,.044,.061);ego.add(lamp)
 const glow=new T.Sprite(new T.SpriteMaterial({map:flare,transparent:true,blending:T.AdditiveBlending,color:0xff970e,depthWrite:false}))
 glow.position.set(sign*.72,.71,2.44);glow.scale.set(.95,.58,1);ego.add(glow)
 indicators39.push({sign,lamp,glow})
 const splash=new T.Mesh(new T.PlaneGeometry(5.2,6.4),new T.MeshBasicMaterial({map:flare,transparent:true,color:0xff314a,blending:T.AdditiveBlending,depthWrite:false}))
 splash.rotation.x=-Math.PI/2;splash.renderOrder=3;scene.add(splash)
 spill39.push({sign,splash})
}
const brakingGlow=new T.Mesh(new T.PlaneGeometry(3.2,2.6),new T.MeshBasicMaterial({map:flare,color:0xff1436,transparent:true,depthWrite:false,blending:T.AdditiveBlending}))
brakingGlow.rotation.x=-Math.PI/2;brakingGlow.position.set(0,.071,2.68);ego.add(brakingGlow)
