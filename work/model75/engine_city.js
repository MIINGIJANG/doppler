const jobs75=new Map()
// 같은 형상과 재질은 한 번에 그린다. 보이는 구간의 것만 추려 넣는다.
function put75(geo,mat,x,y,z,o={}){
 const key=geo.uuid+mat.uuid;if(!jobs75.has(key))jobs75.set(key,{geo,mat,items:[],opt:o})
 const m=new T.Matrix4().compose(new T.Vector3(x,y,z),new T.Quaternion().setFromAxisAngle(new T.Vector3(0,1,0),o.turn||0),new T.Vector3(...(o.scale||[1,1,1])))
 jobs75.get(key).items.push({m,z:o.at??z,half:o.half??1.4,tree:o.tree,paving:!!o.paving,color:o.color!=null?new T.Color(o.color):null})
}
const night75={value:0}
// 창: 색의 R이 불 켜진 정도, G가 방마다 다른 값. 낮에는 하늘을, 밤에는 실내 불빛을 보인다.
const pane75=new T.MeshStandardMaterial({color:0x6f93ab,roughness:.12,metalness:.15,envMapIntensity:1.15,vertexColors:true})
pane75.onBeforeCompile=function(p,q){
 T.Material.prototype.onBeforeCompile.call(this,p,q);p.uniforms.night75=night75
 p.vertexShader='varying vec3 lot75;\n'+p.vertexShader.replace('world61=modelMatrix*world61;','world61=modelMatrix*world61;lot75=vec3(world61.x,position.y,position.z);')
 p.fragmentShader='uniform float night75;varying vec3 lot75;\n'+p.fragmentShader.replace('#include <color_fragment>',`
  float lit75=vColor.r,room75=vColor.g;
  float curtain75=step(.62,fract(room75*7.3))*smoothstep(.0,.03,fract(lot75.z*3.)-.5);
  diffuseColor.rgb*=mix(.32,.62,room75)*(1.-.18*curtain75);
 `).replace('#include <emissivemap_fragment>',`
  float shop75=step(.8,vColor.b);vec3 lamp75=mix(mix(vec3(1.,.63,.30),vec3(.93,.95,1.),step(.72,room75)),vec3(.86,.60,.34)*(.55+.45*smoothstep(.2,2.8,lot75.y)),shop75);
  totalEmissiveRadiance+=lamp75*lit75*lit75*(night75*(.62+.35*room75)+.05)*(1.-.35*curtain75);
 `)
}
pane75.customProgramCacheKey=()=>'pane75'
const wall75=new T.MeshStandardMaterial({color:0xffffff,roughness:.86,vertexColors:true})
const trim75=new T.MeshStandardMaterial({color:0xffffff,roughness:.62,vertexColors:true})
const sign75=new T.MeshStandardMaterial({color:0xffffff,roughness:.6,emissive:0xffffff,emissiveIntensity:.12})
const rail75=new T.MeshStandardMaterial({color:0x9fc3cf,roughness:.12,transparent:true,opacity:.42,side:T.DoubleSide,depthWrite:false})
const metal75=new T.MeshStandardMaterial({color:0xffffff,roughness:.5,metalness:.2,vertexColors:true})
const lamp75=new T.MeshStandardMaterial({color:0xf3f6f8,roughness:.4,emissive:0xffe6b0,emissiveIntensity:0})
// 잎 다발 그림: 잔잎을 흩어 그린 투명 텍스처 한 장을 모든 나무가 나눠 쓴다.
const leafMap75=(()=>{
 const n=128,a=new Uint8Array(n*n*4);let q=9241;const rnd=()=>((q=(1664525*q+1013904223)>>>0)/4294967296)
 for(let i=0;i<n*n;i++)a.set([96,96,90,0],i*4)
 for(let k=0;k<150;k++){
  const t=rnd()*6.283,d=Math.sqrt(rnd())*.41*n,x=n/2+Math.cos(t)*d,y=n/2+Math.sin(t)*d,w=t+(rnd()-.5)*2.2,l=(.062+.035*rnd())*n,b=l*.46,v=150+105*rnd()*(.6+.4*k/150)
  const ca=Math.cos(w),sa=Math.sin(w)
  for(let j=Math.max(0,y-l|0);j<Math.min(n,y+l+1);j++)for(let i=Math.max(0,x-l|0);i<Math.min(n,x+l+1);i++){
   const u=((i-x)*ca+(j-y)*sa)/l,s=((j-y)*ca-(i-x)*sa)/b,e=1-u*u-s*s*(1.15+.5*u)
   if(e<0)continue
   const vein=Math.abs(s)<.12?1.1:1-.12*Math.max(0,s)
   a.set([Math.min(255,v*vein),Math.min(255,v*vein),Math.min(255,v*vein*.92),Math.min(255,e*900)],4*(j*n+i))
  }
 }
 const t=new T.DataTexture(a,n,n);t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.anisotropy=2;t.needsUpdate=true;return t
})()
const leaf75=new T.MeshStandardMaterial({color:0xffffff,roughness:.82,vertexColors:true,side:T.DoubleSide,envMapIntensity:.5,alphaToCoverage:true})
leaf75.onBeforeCompile=function(p,q){
 T.Material.prototype.onBeforeCompile.call(this,p,q);p.uniforms.leafMap75={value:leafMap75}
 p.vertexShader='varying float hue75;\n'+p.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
  hue75=0.;
  #ifdef USE_INSTANCING
  hue75=fract(sin(dot(floor(instanceMatrix[3].xz*vec2(1.,.125)+instanceMatrix[0].xz*9.),vec2(12.9,78.2)))*437.5);
  #endif`)
 p.fragmentShader='varying float hue75;uniform sampler2D leafMap75;\n'+p.fragmentShader.replace('#include <color_fragment>',`
  vec4 leaf=texture2D(leafMap75,vColor.rg);
  // 멀어져 작은 그림을 읽을 때 잎이 사라지지 않도록 문턱을 화면 픽셀 폭에 맞춘다.
  float edge75=max(fwidth(leaf.a),.0001),cover75=clamp((leaf.a-.36)/edge75+.5,0.,1.);
  if(cover75<.02)discard;
  vec3 low75=mix(vec3(.030,.092,.024),vec3(.022,.082,.034),hue75),high75=mix(vec3(.285,.43,.085),vec3(.185,.355,.09),hue75);
  diffuseColor.rgb=mix(low75,high75,vColor.b)*(.50+.62*leaf.r);diffuseColor.a=cover75;
 `).replace('#include <normal_fragment_begin>',`#include <normal_fragment_begin>
  normal=normalize(vNormal);
 `)
}
leaf75.customProgramCacheKey=()=>'leaf75'
const core75=new T.MeshStandardMaterial({color:0xffffff,roughness:1,vertexColors:true,envMapIntensity:.3})
const skins75={wall:wall75,trim:trim75,pane:pane75,sign:sign75,rail:rail75,metal:metal75,lamp:lamp75,leaf:leaf75,core:core75,bark:metal75}
function prop75(name,x,y,z,o={}){for(const [g,geo] of Object.entries(kit75(name).near))put75(geo,skins75[g],x,y,z,g==='wall'?o:{...o,color:null})}
// 보도 블록: 회색 판석과 노란 점자 블록 한 줄
const paving75=new T.MeshStandardMaterial({color:0xdcdcd6,roughness:.88})
if(r.isWebGLRenderer){
 const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d'),d=x.createImageData(256,256);let q=771
 const tone=[];for(let i=0;i<256;i++){q=(1664525*q+1013904223)>>>0;tone.push((q>>>24)/255)}
 for(let v=0;v<256;v++)for(let u=0;u<256;u++){
  q=(1664525*q+1013904223)>>>0
  // u: 길 쪽에서 건물 쪽, v: 거리 방향
  const row=v>>4,shift=(row&1)*12,col=(u+shift)/24|0,joint=(v&15)<1||(u+shift)%24<1
  let k=214+26*(tone[(row*13+col*7)&255]-.5)+((q>>>28)-8)*.9,R=k,G=k-1,B=k-5
  if(joint){R-=30;G-=30;B-=28}
  if(u>=120&&u<136){const dot=((u&7)-3.5)**2+((v&7)-3.5)**2<6;R=226+(dot?16:0);G=178+(dot?16:0);B=74;if((v&31)<1){R-=26;G-=24;B-=14}}
  if(u<9||u>250){R=G=B=236-((v&63)<1?46:0);G-=2;B-=6}
  const i=4*(v*256+u);d.data[i]=R;d.data[i+1]=G;d.data[i+2]=B;d.data[i+3]=255
 }
 x.putImageData(d,0,0);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=Math.min(8,r.capabilities.getMaxAnisotropy());paving75.map=t;paving75.color.setHex(0xd8d4cc)
}
// 보도 판의 윗면만 무늬 방향을 길 쪽에 맞춘다.
const slab75=new T.BoxGeometry()
const crown75=new T.IcosahedronGeometry(1,1),palette75=[0xe9dcc6,0xb9694f,0xf1efe9,0xa9b9c3,0xd9c3a5,0xc98f6b,0xdfe4e6]
const LOTS75=['brick','retail','fins','homes','terrace','curtain']
for(const s of [-1,1]){
 const x=-5.25+s*11,face=s>0?0:Math.PI
 shoulders61.push(box(ground,0xb9bfc2,x+s*16,-.18,-10,32,.32,490))
 for(let j=-4;j<40;j++){
  const z=-j*8,rnd=(k=0)=>{const v=Math.sin(j*127.1+s*311.7+k*73.4)*43758.5453;return v-Math.floor(v)}
  put75(slab75,paving75,x+s*3.88,-.006,z,{scale:[7.52,.244,7.985],turn:0,paving:true,half:3.99})
  const tx=x+s*2.14
  if(j%2===0){
   const n=(j+4)/2,k=(n*5+(s>0?2:0)+(n%4===3?1:0))%6,name=LOTS75[k],h=kit75(name).height,at={at:z,half:7.63}
   prop75(name,x+s*7.45,0,z,{...at,turn:face,color:palette75[Math.floor(rnd(11)*7)]})
   put75(cube,ghost75,x+s*(7.45+5.95),h/2-.2,z,{...at,scale:[10.7,h-.4,13.5],cast:true})
   const tall=rnd(23)<.4,grow=.92+rnd(25)*.22,tree={side:s,inner:s*tx-(tall?1.2:1.95)*grow},t={...at,tree}
   prop75(tall?'tree_tall':'tree_round',tx,0,z,{...t,turn:rnd(5)*6.28,scale:[grow,grow*(.95+.12*rnd(6)),grow]})
   put75(crown75,ghost75,tx,(tall?4.7:4.25)*grow,z,{...t,scale:tall?[1.15*grow,2.4*grow,1.15*grow]:[1.85*grow,1.6*grow,1.85*grow],cast:true})
   prop75('planter',tx,.10,z,t)
   for(const q of [-1,1])prop75('shrub',tx,.22,z+q*1.75,{...t,turn:rnd(30+q)>.5?Math.PI:0,scale:[1,.85+.3*rnd(33+q),1]})
  }else{
   const t={half:1.4,at:z,tree:{side:s,inner:s*x+1.16}}
   prop75('lamp',x,.11,z,{...t,turn:face})
   if((j+64)%4===1)prop75('bench',x+s*1.95,.116,z+.4,{...t,turn:face})
  }
 }
}
const streetTiles=[],rearCity75=group(city);rearCity75.visible=false
for(const {geo,mat,items,opt} of jobs75.values()){
 const count=items.length*4,batch=new T.InstancedMesh(geo,mat,count),records=[]
 // 352m 반복을 앞으로 한 벌, 거울에 비칠 뒤쪽으로 두 벌 더 둔다.
 for(const shift of [0,-352,352,704])for(const q of items){const m=q.m.clone();m.elements[14]+=shift;records.push({...q,m,z:q.z+shift})}
 batch.frustumCulled=false;batch.castShadow=!!opt.cast;batch.receiveShadow=mat===paving75||mat===wall75
 if(items[0].color)batch.setColorAt(0,items[0].color)
 if(mat===rail75)batch.renderOrder=2
 // 거울에만 보이는 뒤쪽 구간은 따로 담아 앞 화면을 그릴 때 건너뛴다.
 const back=new T.InstancedMesh(geo,mat,count);back.frustumCulled=false;back.renderOrder=batch.renderOrder;back.count=0;if(items[0].color)back.setColorAt(0,items[0].color)
 // 95m보다 먼 나무는 잎 판을 절반만 그린다
 if(mat===leaf75&&geo.index){const src=geo.index.array,cut=[];for(let i=0;i<src.length;i+=12)for(let j=0;j<6&&i+j<src.length;j++)cut.push(src[i+j]);const g=new T.BufferGeometry();for(const k in geo.attributes)g.setAttribute(k,geo.attributes[k]);g.setIndex(cut);const lite=new T.InstancedMesh(g,mat,count);lite.frustumCulled=false;lite.count=0;lite.renderOrder=.5;batch.add(lite);batch.userData.lite=lite}
 city.add(batch);if(mat!==ghost75)rearCity75.add(back);streetTiles.push({batch,back,records})
}
const streetMatrix=new T.Matrix4();let lastStreet75=''
// 교차로 안에 두는 모델. 형상별로 한 번에 그린다.
const cross75=new Map()
function crossProp75(name,x,y,z,o={}){
 for(const [g,geo] of Object.entries(kit75(name).near)){
  const key=geo.uuid;if(!cross75.has(key))cross75.set(key,{geo,mat:skins75[g],wall:g==='wall',items:[]})
  cross75.get(key).items.push({color:o.color,m:new T.Matrix4().compose(new T.Vector3(x,y,z),new T.Quaternion().setFromAxisAngle(new T.Vector3(0,1,0),o.turn||0),new T.Vector3(...(o.scale||[1,1,1])))})
 }
}
function flushCross75(){
 for(const {geo,mat,wall,items} of cross75.values()){
  const b=new T.InstancedMesh(geo,mat,items.length);b.frustumCulled=false
  items.forEach(({m,color},i)=>{b.setMatrixAt(i,m);if(wall)b.setColorAt(i,new T.Color(color??0xffffff))})
  if(mat===rail75)b.renderOrder=2
  b.receiveShadow=wall;junction.add(b)
 }
}
const cityCut78={z:1e9}
function streetOpening(cross,rx,scene,over,rear=false){
 // 건물과 가로수는 교차로와 고가 바닥에 겹치지 않는 자리에만 둔다.
 const deck=over&&rx!=null?scene?.boxes?.find(b=>b.kind==='deck'):null
 const offset=deck?scene.XI-(deck.x1+deck.x2)*.5:0
 const halfGap=deck?(deck.x2-deck.x1)*.5+4.5:8.35
 const base=city.position.z,gap=cross||deck?Math.round((offset-rx-base)*20)/20:Infinity
 const right=scene?.boxes?.find(b=>b.kind==='wall'&&b.side==='R'),left=scene?.boxes?.find(b=>b.kind==='wall'&&b.side==='L')
 const rEdge=right?-right.y1:null,lEdge=left?left.y2:null
 const key=[gap,halfGap,rEdge,lEdge,Math.floor(base/8),rear,Math.min(999,Math.floor(cityCut78.z/4))].join()
 if(key===lastStreet75)return
 lastStreet75=key
 const front=-272-base-8,near=46-base+8,far=230-base,mid=-10-base
 for(const {batch,back,records} of streetTiles){
  let n=0,b=0,l=0;const lite=batch.userData.lite
  for(const {m,z:center,half,tree,paving,color} of records){
   if(center-half+base>cityCut78.z||center+half<front||center-half>(rear?far:near))continue
   const length=paving&&cross&&!deck?Math.max(0,Math.min(m.elements[10],Math.abs(center-gap)+m.elements[10]/2-7.6)):0
   if(paving?(cross&&!deck&&length<.02):Math.abs(center-gap)<(cross&&!deck?15.5:halfGap)+half)continue
   const edge=tree?.side===1?rEdge:tree?.side===-1?lEdge:null
   streetMatrix.copy(m)
   // 방음벽이 있으면 가로수와 가로등을 벽 바깥으로 옮긴다.
   if(edge!=null)streetMatrix.elements[12]+=tree.side*Math.max(0,edge+.44-tree.inner)
   if(length){streetMatrix.elements[14]+=Math.sign(center-gap)*(m.elements[10]-length)*.5;streetMatrix.elements[10]=length}
   if(lite&&center<-95-base)lite.setMatrixAt(l++,streetMatrix)
   else if(center-half<near){if(color)batch.setColorAt(n,color);batch.setMatrixAt(n++,streetMatrix)}
   if(rear&&center+half>mid){if(color)back.setColorAt(b,color);back.setMatrixAt(b++,streetMatrix)}
  }
  if(lite){lite.count=l;lite.instanceMatrix.needsUpdate=true}
  for(const [m,k] of [[batch,n],[back,b]]){m.count=k;m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true}
 }
}
// 차선과 연석은 색별로 묶고, 교차로 안쪽만 비운다.
const lines75=new Map()
function line75(color,x,y,z,w,h,l){if(!lines75.has(color))lines75.set(color,[]);lines75.get(color).push([x,y,z,w,h,l])}
for(let j=-28;j<30;j++){
 for(const s of [-1,1]){const x=-5.25+s*11;line75(0xe2e5e6,x,.071,-8*j,.28,.15,7.97);line75(0x4a545f,x-s*.245,.007,-8*j,.21,.01,8)}
 for(const x of [-15.75,-12.25,-8.75,-5.37,-5.13,-1.75,1.75,5.25]){const yellow=Math.abs(x+5.25)<.2;line75(yellow?0xf0b02e:0xf4f7fa,x,.018,-8*j,.142,.009,yellow||x===5.25||x===-15.75?8:3.65)}
}
const lineMat75=new Map()
for(const [color,items] of lines75){
 const b=new T.InstancedMesh(cube,new T.MeshStandardMaterial({color,roughness:.62}),items.length);b.frustumCulled=false;b.receiveShadow=true;marks.add(b);lineMat75.set(b,items)
}
let lastLines75=null
function lines75Update(open){
 const key=open==null?null:Math.round(open*50)/50
 if(key===lastLines75&&lastLines75!==undefined&&marks.userData.ready)return
 lastLines75=key;marks.userData.ready=true
 for(const [b,items] of lineMat75){let n=0
  for(const [x,y,z,w,h,l] of items){if(open!=null&&Math.abs(z+open)<=(l===8||l===7.97?11.5:12.88))continue
   streetMatrix.makeScale(w,h,l);streetMatrix.setPosition(x,y,z);b.setMatrixAt(n++,streetMatrix)}
  b.count=n;b.instanceMatrix.needsUpdate=true}
}
