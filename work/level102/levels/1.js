// LEVEL 1 · 그림자
// 해가 만드는 그림자는 물체에 가까울수록 또렷하고 멀수록 부드럽게 번진다. 나무는 잎 모양 그대로, 차는 바퀴까지 그림자를 드리운다.
// 밤과 터널에서는 가로등과 천장 등이 차 둘레에 옅은 그림자를 만들고, 어느 때나 차 바닥은 도로에 짙게 붙는다.
{
 const span=new T.Vector4(1,1,1,0),uniforms={span103:{value:span}}
 level102.tool.every((p,m)=>{
  // 굽은 길에서도 그림자가 물체의 발치에 붙게, 그림자를 찾는 자리도 길과 함께 굽힌다
  p.vertexShader=p.vertexShader.replace('#include <shadowmap_vertex>',`#ifdef USE_SHADOWMAP
   worldPosition=world61;
  #endif
  #include <shadowmap_vertex>`)
  p.fragmentShader='uniform vec4 span103;\n'+p.fragmentShader.replace('#include <shadowmap_pars_fragment>',soft)
 },uniforms)
 const chunk=T.ShaderChunk.shadowmap_pars_fragment,from=chunk.indexOf('float getShadow( sampler2DShadow'),to=chunk.indexOf('#elif defined( SHADOWMAP_TYPE_VSM )',from)
 const soft=chunk.slice(0,from)+`float getShadow( sampler2DShadow map, vec2 pixels, float power, float bias, float spread, vec4 c ) {
   c.xyz/=c.w;c.z+=bias;vec2 e=min(c.xy,1.-c.xy);if(min(e.x,e.y)<=0.||c.z>1.)return 1.;
   float phi=interleavedGradientNoise(gl_FragCoord.xy)*PI2,tall=0.,s=0.;
   // 먼저 넓게 훑어 멀리서 드리운 그림자인지(건물, 나무) 가까운 것인지(차, 턱) 본다. 멀수록 넓게 번진다
   for(int i=0;i<4;i++)tall+=texture(map,vec3(c.xy+vogelDiskSample(i,4,phi)*span103.xy*.75,c.z-4.5*span103.z));
   float wide=mix(.30,.050,tall*.25);
   for(int i=0;i<12;i++)s+=texture(map,vec3(c.xy+vogelDiskSample(i,12,phi)*span103.xy*wide,c.z));
   return mix(1.,s/12.,power*smoothstep(0.,.05,min(e.x,e.y)));
  }
 `+chunk.slice(to)
 // 잎 그림자: 화면의 잎과 같은 그림, 같은 흔들림으로 뚫는다
 const veil=map=>{const m=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,side:T.DoubleSide,vertexColors:true})
  m.onBeforeCompile=function(p,q){T.Material.prototype.onBeforeCompile.call(this,p,q);p.uniforms.leafMap75={value:map};p.uniforms.time76=time76
   p.vertexShader='varying vec2 leafAt;uniform float time76;\n'+p.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nleafAt=color.rg;{float s76=transformed.y*.35;transformed.x+=.028*s76*sin(time76*1.7+position.x*2.1+position.z*1.3);transformed.z+=.024*s76*cos(time76*1.3+position.y*1.9);}')
   p.fragmentShader='varying vec2 leafAt;uniform sampler2D leafMap75;\n'+p.fragmentShader.replace('void main() {','void main() {\nif(texture2D(leafMap75,leafAt,-1.).a<.45)discard;')}
  m.customProgramCacheKey=()=>'veil103';return m}
 // 건물 그림자: 상자를 조금 낮춰, 앞이 트인 내 차로까지 온종일 그늘에 묻히지 않게 한다
 const low=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking});low.onBeforeCompile=function(p,q){T.Material.prototype.onBeforeCompile.call(this,p,q);p.vertexShader=p.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\ntransformed.y=(transformed.y+.5)*.80-.5;')};low.customProgramCacheKey=()=>'low103'
 const veils=new Map([[leaf75,veil(maps77.leaf)],[needle79,veil(maps77.needle)]])
 // 사진 도구의 소프트웨어 그리기는 아주 먼 건물의 실처럼 가는 면에서 깊이를 구하지 못해 앞의 물건 위로 흰 점을 찍는다. 사진에서만 그런 점을 버린다
 if(clock102.hold)level102.tool.only(trim77,{},p=>{p.fragmentShader=p.fragmentShader.replace('#include <normal_fragment_begin>','if(!(gl_FragCoord.z>.5&&gl_FragCoord.z<1.)||!(vViewPosition.z>0.))discard;\n#include <normal_fragment_begin>')})
 // 차 둘레의 그늘과 등 그림자는 도로 바로 위 화면 점에만 얹는다. 차는 상자로 본다
 const cars=Array.from({length:10},()=>new T.Vector4()),half=Array.from({length:10},()=>new T.Vector4()),own={...level102.tool.eye,map:{value:null},cars:{value:cars},body:{value:half},count:{value:0},lamps:{value:new T.Vector4()},lampAt:{value:new T.Vector2()}}
 const ground=level102.tool.pass(level102.tool.EYE+`uniform sampler2D map;uniform vec4 cars[10],body[10],lamps;uniform vec2 lampAt;uniform int count;
  float box(vec2 p,int i){vec2 q=p-cars[i].xy;q=vec2(q.x*cars[i].z+q.y*cars[i].w,q.y*cars[i].z-q.x*cars[i].w);vec2 d=abs(q)-body[i].xy+.32;return length(max(d,0.))+min(max(d.x,d.y),0.)-.32;}
  void main(){
   vec4 c=texture2D(map,at);gl_FragColor=c;float z=gap(at);if(z>62.||count==0)return;
   vec3 w=world(spot(at,z));w-=bent(w);if(w.y>.20||w.y<-.4)return;
   float dark=1.,lit=0.,hid=0.;
   for(int i=0;i<10;i++){if(i>=count)break;
    float d=box(w.xz,i),low=body[i].z;if(d>6.)continue;
    // 하늘이 차체에 가린 만큼. 차 밑은 아주 어둡고, 옆으로 나올수록 금방 풀린다
    float under=smoothstep(.10,-.75,d);dark*=1.-.92*under-.36*(1.-under)*exp(-max(d,0.)*(2.8/low));}
   if(lamps.x>0.)for(int k=0;k<3;k++)for(int s=0;s<2;s++){
    vec3 l=vec3(-5.25+(s==0?-1.:1.)*lamps.y,lamps.z,lampAt.x+lampAt.y*(floor((w.z-lampAt.x)/lampAt.y+.5)+float(k)-1.));
    vec3 r=l-w;float b=lamps.z*lamps.z/dot(r,r);b*=b;lit+=b;float o=0.;
    for(int i=0;i<10;i++){if(i>=count)break;if(box(w.xz,i)>7.)continue;
     for(int j=0;j<3;j++){float h=(.30+float(j)*.42)*body[i].z/lamps.z;o=max(o,(1.-.18*float(j))*(1.-smoothstep(-.10,.10+h*2.6,box(w.xz+r.xz*h,i))));}}
    hid+=b*o;}
   dark*=1.-lamps.x*hid/(lit+.35);
   gl_FragColor.rgb*=mix(1.,dark,smoothstep(62.,46.,z));
  }`,own)
 const turn=new T.Vector3(),X=new T.Vector3(),Y=new T.Vector3(),Z=new T.Vector3(),anchor=new T.Vector3()
 let was=null
 level102.add(1,{
  on(){
   const c=sun.shadow.camera;was={left:c.left,right:c.right,top:c.top,bottom:c.bottom,near:c.near,far:c.far,size:sun.shadow.mapSize.clone(),bias:sun.shadow.bias,normal:sun.shadow.normalBias,target:sun.target.position.clone(),pad:sm.opacity,taken:[]}
   Object.assign(c,{left:-88,right:88,top:33,bottom:-33,near:2,far:210});c.updateProjectionMatrix()
   sun.shadow.bias=-.0006;sun.shadow.normalBias=.055;span.set(1/176,1/66,1/208,0);sm.opacity=.10
   const take=(o,to)=>{was.taken.push([o,o.castShadow,o.receiveShadow,o.customDepthMaterial]);Object.assign(o,to)}
   for(const {batch} of streetTiles){const m=batch.material
    if(veils.has(m)){take(batch,{castShadow:true,receiveShadow:true,customDepthMaterial:veils.get(m)});if(batch.userData.lite)take(batch.userData.lite,{castShadow:true,receiveShadow:true,customDepthMaterial:veils.get(m)})}
    else if(m===ghostLeaf77)take(batch,{castShadow:false})
    else if(m===ghost75)take(batch,{customDepthMaterial:low})
    else if(m!==rail75)take(batch,{receiveShadow:true,castShadow:batch.castShadow||m===bark87||m===metal75})}
   for(const o of junction.children)if(o.isInstancedMesh)take(o,veils.has(o.material)?{castShadow:true,receiveShadow:true,customDepthMaterial:veils.get(o.material)}:{receiveShadow:true})
   for(const o of folk78.children)if(o!==blot78)take(o,{receiveShadow:true})
   this.size=0
  },
  off(){
   const c=sun.shadow.camera,{left,right,top,bottom,near,far}=was;Object.assign(c,{left,right,top,bottom,near,far});c.updateProjectionMatrix()
   sun.shadow.bias=was.bias;sun.shadow.normalBias=was.normal;sun.position.sub(sun.target.position).add(was.target);sun.target.position.copy(was.target);sm.opacity=was.pad
   for(const [o,a,b,d] of was.taken){o.castShadow=a;o.receiveShadow=b;o.customDepthMaterial=d}
   for(const o of [ego,...fleet,truck,amb,fire,police])this.dress(o,false)
   sun.shadow.mapSize.set(8,8);shade77();sun.shadow.needsUpdate=true
  },
  // 가까운 차는 보이는 차체와 바퀴가 그대로 그림자를 만든다
  dress(o,on){
   if(!o||!!o.userData.cast103===on)return;o.userData.cast103=on
   const hull=o.getObjectByName('shadow');if(hull)hull.castShadow=!on
   for(const m of o.userData.near75){m.castShadow=on&&/paint|glass|detail|shell/.test(m.name);if(!/paint/.test(m.name))m.receiveShadow=on}
   for(const w of o.children)if(w.name==='wheel')w.traverse(q=>{if(q.isMesh)q.castShadow=q.receiveShadow=on})
  },
  frame(t,at){
   const size=pace77.level>=2?1536:pace77.level?2560:4096
   if(sun.shadow.mapSize.x!==size){sun.shadow.mapSize.set(size,size*3/8);sun.shadow.map?.dispose?.();sun.shadow.map=null}
   // 그림자판을 앞쪽으로 넓게 깔고, 도시가 흐르는 만큼 칸에 맞춰 밀어 가장자리가 떨리지 않게 한다
   turn.subVectors(sun.position,sun.target.position)
   // 낮의 해를 왼쪽 옆에서 왼쪽 앞으로 옮긴다. 나무와 건물 그림자가 길 위로 비스듬히 눕고 차 그림자가 뒤로 길게 나온다
   sun.target.position.set(-3,0,-52);sun.position.copy(sun.target.position).add(turn)
   Z.copy(turn).normalize();X.set(0,1,0).cross(Z).normalize();Y.crossVectors(Z,X);anchor.set(0,0,at.meters)
   const u=176/size,v=66/(size*3/8),du=((anchor.dot(X)-sun.target.position.dot(X))/u%1+1)%1*u,dv=((anchor.dot(Y)-sun.target.position.dot(Y))/v%1+1)%1*v
   for(const q of [sun.target.position,sun.position])q.addScaledVector(X,du).addScaledVector(Y,dv)
   sun.target.updateMatrixWorld()
   let n=0
   for(const o of [ego,...fleet,truck,amb,fire,police]){
    if(!o)continue;const near=o.visible&&o.position.y<1&&!o.userData.far45&&!o.userData.shadowOnDeck;this.dress(o,near)
    if(!o.visible||o.position.y>1||o.position.z<-62||o.position.z>14||n>=10)continue
    const k=kit75(o.userData.kind75),b=far81.cars[o.userData.kind75]?.box,l=b?(b[1]-b[0])/2:({truck:4.6,bus:4.1,fire:3.9,amb:3}[o.userData.kind75]??2.4)
    cars[n].set(o.position.x,o.position.z,Math.cos(o.rotation.y),Math.sin(o.rotation.y));half[n++].set(k.W-.04,l-.10,{truck:2.2,bus:2.2,fire:2.2,amb:1.8}[o.userData.kind75]??1,0)}
   own.count.value=n;t.cars={at:cars,half,count:n}
   const tun=street76.tun.value>.5;own.lamps.value.set(tun?.62:at.rain?.34:.22,tun?8.45:10.37,tun?6.97:6.27,0);own.lampAt.value.set(tun?tunnel.position.z%8+8:at.meters%16+8,tun?8:16)
  },
  hdr(t,o){own.map.value=o.input;ground(o.output)}
 })
}
