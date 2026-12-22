// Atmospheric gradient at infinity. Use the same sun vector as the shadow pass.
const sky62=new T.Mesh(new T.SphereGeometry(290,32,16),new T.ShaderMaterial({
 side:T.BackSide,depthWrite:false,depthTest:true,
 uniforms:{zenith:{value:new T.Color()},horizon:{value:new T.Color()},solar:{value:new T.Vector3()},strength:{value:1}},
 vertexShader:`varying vec3 ray;void main(){ray=position;gl_Position=projectionMatrix*vec4(mat3(viewMatrix)*position,1.);gl_Position.z=gl_Position.w*.99999;}`,
 fragmentShader:`varying vec3 ray;uniform vec3 zenith,horizon,solar;uniform float strength;
 void main(){vec3 d=normalize(ray);float a=max(dot(d,solar),0.);
 vec3 c=mix(horizon,zenith,1.-exp(-max(d.y,0.)*4.3));
 c+=strength*vec3(1.,.68,.3)*(.19*pow(a,32.)+.54*pow(a,520.)+2.5*smoothstep(.99973,.99986,a));
 gl_FragColor=vec4(c,1.);
 #include <colorspace_fragment>
 }`
}))
sky62.frustumCulled=false;sky62.renderOrder=-20;scene.add(sky62)
const pulse62=new T.PointLight(0xff1421,0,19,1.55)
scene.add(pulse62)
const distance62={value:0}
// Vehicle paths stay aligned with the 3.5 m lane pitch. Track contrast follows moisture.
function track62(program,renderer){
 T.Material.prototype.onBeforeCompile.call(this,program,renderer)
 program.uniforms.meters62=distance62
 program.vertexShader='varying vec2 asphalt62;\n'+program.vertexShader.replace('world61=modelMatrix*world61;','world61=modelMatrix*world61; asphalt62=world61.xz;')
 program.fragmentShader='varying vec2 asphalt62;uniform float meters62;\n'+program.fragmentShader.replace('#include <roughnessmap_fragment>',`
 #include <roughnessmap_fragment>
 float z62=asphalt62.y-meters62;
 float lane62=abs(mod(asphalt62.x+1.75+.035*sin(z62*.23),3.5)-1.75);
 float trail62=exp(-pow(abs(lane62-.84)*3.9,2.))*(.72+.15*sin(z62*.21)+.13*cos(z62*.56));
 diffuseColor.rgb*=1.-.145*trail62;
 roughnessFactor=max(.12,roughnessFactor-.13*trail62);
 `)
}
for(const mat of [duskRoad,wet61]){
 mat.onBeforeCompile=track62
 mat.customProgramCacheKey=()=> 'lane62'
}
const lampTexture62=new T.DataTexture(new Uint8Array(64*64*4),64,64)
for(let j=0;j<64;j++)for(let i=0;i<64;i++){
 const v=Math.max(0,1-((i-31.5)**2+(j-31.5)**2)/980)
 lampTexture62.image.data.set([255,255,255,Math.round(255*v*v)],(i+j*64)*4)
}
lampTexture62.magFilter=T.LinearFilter;lampTexture62.needsUpdate=true
function patches62(n,texture){
 const mesh=new T.InstancedMesh(new T.PlaneGeometry(1,1,1,8),new T.MeshBasicMaterial({map:texture,transparent:true,depthWrite:false,blending:T.AdditiveBlending,side:T.DoubleSide}),n)
 mesh.frustumCulled=false;mesh.renderOrder=2;scene.add(mesh);return mesh
}
const pools62=patches62(72,lampTexture62),halos62=patches62(48,flare)
const tmp62=new T.Object3D(),hue62=new T.Color()
function patch62(batch,x,y,z,w,h,color,intensity){
 if(batch.count>=batch.instanceMatrix.count)return
 tmp62.rotation.x=batch===pools62?-Math.PI/2:0
 tmp62.position.set(x,y,z);tmp62.scale.set(w,h,1);tmp62.updateMatrix()
 batch.setMatrixAt(batch.count,tmp62.matrix)
 batch.setColorAt(batch.count++,hue62.setHex(color).multiplyScalar(intensity))
}
function lighting62(mx,t,night,dusk,tun,over,rx,rain,target,sir,vt,reduced,my,river){
 const sky=sky62.material.uniforms
 sky.zenith.value.setHex(night?0x061127:rain?0x627789:dusk?0x454876:0x428cd0)
 sky.horizon.value.setHex(night?0x1b2b46:rain?0xb8c6d1:dusk?0xffaa72:0xd8e8f5)
 sky.strength.value=night||rain?0:dusk?1.2:.73
 sun.position.set(dusk?-4:night?14:-15,dusk?8:night?21:27,dusk?-36:night?-12:5)
 sky.solar.value.subVectors(sun.position,sun.target.position).normalize()
 distance62.value=mx
 if(duskRoad.map)duskRoad.map.offset.y=mx*148/490%1
 if(!tun&&dusk&&!rain)scene.fog.color.setHex(0xf4b48a)
 if(!tun&&night){ambient.intensity=.81;sun.intensity=.47}
 const active=target&&sir&&!over&&Math.abs(target[0])<110
 pulse62.intensity=0
 if(active){
  const x=-(target[1]+my),d=Math.max(0,target[0]-10),shift=d*d/(1+d/150)
  pulse62.position.set(x+curve61.value.x*shift,2.92+curve61.value.y*shift,-target[0])
  pulse62.color.setHex(vt==='police'&&Math.sin(t*9)>0?0x2865ff:0xff1426)
  pulse62.intensity=(night||tun?86:54)*(reduced?.45:.08+.92*Math.pow(Math.abs(Math.sin(t*9)),2))
 }
 const strength=night?1:dusk?.53:rain?.24:0
 pools62.count=halos62.count=0
 if(strength&&!tun&&!river){
  for(let z=mx%16+8;z>-154;z-=16){
   if(rx!=null&&Math.abs(z+rx)<(over?12:17))continue
   for(const side of [-1,1]){
    const x=-5.25+side*10.37
    patch62(halos62,x,6.27,z,3.3,3.3,0xffcc77,strength*.74)
    patch62(pools62,x-side*1.75,.053,z,11.6,17,0xffad50,strength*(rain?.23:.135))
    if(rain)patch62(pools62,x-side*.63,.056,z+3.8,.83,10,0xffba66,.31*strength)
   }
  }
 }
 if(night||tun||dusk||rain){
  const power=night?.105:tun?.057:.043
  for(const side of [-1,1])patch62(pools62,side*1.27,.064,-10.6,5.1,17.4,0xdceeff,power)
  for(const o of fleet){
   if(!o?.visible||o.position.z< -68||Math.cos(o.rotation.y)>-.85)continue
   const z=o.position.z+(o.userData.bus61?4:2.45)
   for(const side of [-1,1]){
    patch62(halos62,o.position.x+side*.77,.76,z,1.55,1.1,0xe2edff,night?1.2:.53)
    patch62(pools62,o.position.x+side*.86,.057,z+4,3,9,0xcbdfff,power*.84)
   }
  }
 }
 for(const batch of [pools62,halos62]){
  batch.visible=batch.count>0
  batch.instanceMatrix.needsUpdate=true
  if(batch.instanceColor)batch.instanceColor.needsUpdate=true
 }
}
