// LEVEL 7 · 거리의 디테일
// 가로수마다 잎이 풍성해지고 키와 모양이 달라진다. 건물 벽에는 에어컨 실외기와 배관, 가게 앞에는 차양과 입간판, 옥상에는 물탱크와 안테나가 붙고,
// 보도에는 볼라드와 킥보드, 떨어진 잎이 놓인다. 걷는 사람은 머리카락 결과 옷 주름이 보인다.
{
 // 상자와 원통을 색칠해 한 덩어리로 묶는다
 const solid=parts=>{const P=[],N=[],C=[],I=[],m=new T.Matrix4(),q=new T.Quaternion(),e=new T.Euler(),v=new T.Vector3(),n3=new T.Matrix3(),k=new T.Color()
  for(const [kind,color,x,y,z,w,h,l,rx=0,ry=0,rz=0] of parts){const g=kind==='box'?new T.BoxGeometry():kind==='ball'?new T.SphereGeometry(.5,10,7):new T.CylinderGeometry(.5,kind==='cone'?.38:.5,1,kind==='tube'?6:14);m.compose(new T.Vector3(x,y,z),q.setFromEuler(e.set(rx,ry,rz)),new T.Vector3(w,h,l));n3.getNormalMatrix(m);k.set(color);const o=P.length/3,p=g.attributes.position,t=g.attributes.normal
   for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i).applyMatrix4(m);P.push(v.x,v.y,v.z);v.fromBufferAttribute(t,i).applyMatrix3(n3).normalize();N.push(v.x,v.y,v.z);C.push(k.r,k.g,k.b)}
   for(const i of g.index.array)I.push(i+o)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setAttribute('color',new T.Float32BufferAttribute(C,3));g.setIndex(I);return g}
 const stuff=matte76({color:0xffffff,vertexColors:true});stuff.customProgramCacheKey=()=>'stuff7'
 const dice=(a,b,c=0)=>{const v=Math.sin(a*127.1+b*311.7+c*74.7)*43758.5453;return v-Math.floor(v)}
 // 앞쪽은 길을 보는 -x. 벽에 붙는 면이 x=0이다
 const fan=y=>[['drum',0x24282b,-.335,y,-.12,.44,.012,.44,0,0,Math.PI/2],['drum',0x8d9294,-.343,y,-.12,.10,.012,.10,0,0,Math.PI/2],...[0,1,2,3].map(i=>['box',0xb9bdbd,-.346,y,-.12,.006,.43,.012,i*Math.PI/4])]
 const shapes={
  cooler:solid([['box',0xd9d9d3,-.17,0,0,.32,.60,.84],...fan(0),['box',0xb4b5b0,-.335,0,.31,.012,.50,.14],['box',0x6d7072,-.18,-.33,-.30,.40,.04,.05],['box',0x6d7072,-.18,-.33,.30,.40,.04,.05],['tube',0xe4e2da,-.05,-.95,.46,.06,1.7,.06],['tube',0x2e2f30,-.06,-.7,.38,.03,1.2,.03]]),
  pipe:solid([['tube',0x8c8f8d,-.07,0,0,.11,1,.11],...[-.4,-.15,.12,.38].map(y=>['box',0x5b5e5e,-.05,y,0,.10,.006,.18])]),
  tank:solid([['drum',0xffffff,0,1.35,0,2.0,1.7,2.0],['cone',0xe8e8e8,0,2.32,0,1.7,.26,1.7],['drum',0xd8d8d8,0,2.50,0,.5,.12,.5],...[[-.7,-.7],[.7,-.7],[-.7,.7],[.7,.7]].map(([x,z])=>['box',0x6b6f70,x,.25,z,.10,.5,.10]),['box',0x6b6f70,0,.5,0,1.8,.08,1.8]]),
  mast:solid([['tube',0x8b8f92,0,1.6,0,.06,3.2,.06],...[1.6,2.1,2.6,3.05].map((y,i)=>['tube',0xa9adb0,0,y,0,.03,1.3-i*.22,.03,Math.PI/2]),['drum',0xd5d7d6,-.35,.9,.25,.75,.06,.75,0,0,1.1]]),
  board:solid([['box',0xffffff,-.14,.52,0,.03,.95,.56,0,0,-.16],['box',0xffffff,.14,.52,0,.03,.95,.56,0,0,.16],['box',0x2c2f33,-.165,.78,0,.012,.26,.46,0,0,-.16],['box',0x2c2f33,-.125,.42,0,.012,.05,.40,0,0,-.16],['box',0x2c2f33,-.113,.32,0,.012,.05,.40,0,0,-.16]]),
  post:solid([['drum',0x8f9496,0,.40,0,.115,.80,.115],['ball',0xa7acae,0,.80,0,.125,.09,.125],['drum',0xd9b23a,0,.62,0,.122,.07,.122],['drum',0x55595b,0,.03,0,.19,.06,.19]]),
  kick:solid([['box',0x24282c,0,.13,0,.16,.05,.72],['tube',0xffffff,0,.62,-.42,.06,1.05,.06,-.16],['box',0x202326,0,1.12,-.50,.50,.05,.05],['drum',0x17191b,0,.11,-.46,.22,.05,.22,0,0,Math.PI/2],['drum',0x17191b,0,.11,.42,.22,.05,.22,0,0,Math.PI/2],['box',0x3a3f44,0,.20,.38,.10,.05,.20]]),
  bags:solid([['ball',0xe6e8ea,0,.22,0,.55,.46,.50],['ball',0xd7dade,.40,.18,.12,.45,.38,.44],['ball',0x7aa86a,-.10,.19,.45,.48,.40,.44],['box',0xa88a62,.42,.17,-.38,.42,.34,.36,0,.4]]),
  leaf:(()=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([0,0,-.5,.30,.09,-.08,.22,.06,.26,0,.02,.5,-.22,.07,.26,-.30,.08,-.08,0,.01,0],3));g.setIndex([6,1,0,6,2,1,6,3,2,6,4,3,6,5,4,6,0,5]);g.computeVertexNormals();g.setAttribute('color',new T.Float32BufferAttribute(Array(21).fill(1),3));return g})()
 }
 // 차양: 줄무늬 천이 비스듬히 내려오고 앞자락이 드리운다
 shapes.awning=(()=>{const parts=[];for(let i=0;i<10;i++){const z=-1.62+i*.36,c=i%2?0xf1efe8:0xffffff;parts.push(['box',i%2?0xefece4:0x9a9a9a,-.52,-.17,z,1.12,.025,.36,0,0,.32],['box',i%2?0xefece4:0x9a9a9a,-1.05,-.45,z,.02,.22,.36])}
  parts.push(['box',0x55595b,-.50,-.22,-1.80,1.05,.03,.03,0,0,.32],['box',0x55595b,-.50,-.22,1.62,1.05,.03,.03,0,0,.32]);return solid(parts)})()
 const kinds7=Object.keys(shapes),jobs=Object.fromEntries(kinds7.map(k=>[k,[]])),group7=new T.Group();group7.visible=false
 // 건물 앞면이 어디까지 나와 있는지 재서, 편평한 벽에만 물건을 단다
 const faces=new Map(),ray=new T.Raycaster(),from=new T.Vector3(),ahead=new T.Vector3(1,0,0)
 const spots=name=>{if(faces.has(name))return faces.get(name);const k=kit75(name),h=k.height,near=k.near,look=[new T.Mesh(near.wall,wall75),...(near.trim?[new T.Mesh(near.trim,trim75)]:[]),...(near.pane?[new T.Mesh(near.pane,pane75)]:[])]
  const hit=(y,z)=>{ray.set(from.set(-20,y,z),ahead);ray.far=40;const a=ray.intersectObjects(look,false)[0];return a?{x:a.point.x,wall:a.object!==look.at(-1)||!near.pane}:null}
  const flat=[];for(let f=0;f<6;f++)for(let i=0;i<8;i++){const y=5.0+f*3.3+.25,z=-6.3+i*1.8;if(y>h-1.4)continue;const a=hit(y,z),b=a&&a.wall&&hit(y+.22,z-.36),c=b&&b.wall&&hit(y-.22,z+.36);if(c&&c.wall&&Math.abs(a.x-b.x)<.06&&Math.abs(a.x-c.x)<.06)flat.push([a.x,y,z])}
  const shop=[];for(let i=0;i<3;i++){const z=-4.8+i*4.8,a=hit(3.05,z);if(a)shop.push([a.x,z])}
  const q={h,flat,shop,edge:hit(8,-6.9)?.x??hit(5,-6.9)?.x??-7.4};faces.set(name,q);return q}
 let made=false
 const make=()=>{made=true
  const m=new T.Matrix4(),q=new T.Quaternion(),e=new T.Euler(),up=(kind,lot,s,z,M,x,y,dz,o={})=>{const face=s>0?0:Math.PI,c=Math.cos(face),X=-5.25+s*18.45
    m.compose(new T.Vector3(X+x*c,y,z+dz*c),q.setFromEuler(e.set(0,face+(o.turn||0),0)),new T.Vector3(...(o.scale||[1,1,1])));jobs[kind].push({lot,M,m:m.clone(),c:new T.Color(o.color??0xffffff),curb:!!o.curb})}
  const cloth=[0xb5352c,0x2f6b4f,0x2c4f86,0xc98b2b,0x6d3b52,0x3d4247],sign=[0xf2efe6,0x2d5a88,0xb23a30,0x3c6e4a,0xe0b040]
  for(const s of [-1,1])for(let j=-4;j<40;j+=2){const z=-j*8,n=(j+4)/2,lot=s+'|'+z,stop=j===10&&s>0||j===26&&s<0
   for(const M of [1,2,4]){const name=LOTS79[M][(n*3+(s>0?4:1)+(n%5===2?2:0)+M)%8],k=spots(name),r=(a,b=0)=>dice(j+s*50,a+M*9,b)
    k.flat.forEach(([x,y,dz],i)=>{if(r(i,1)<.42)up('cooler',lot,s,z,M,x,y,dz,{scale:[1,.92+.2*r(i,2),.9+.25*r(i,3)],color:r(i,4)<.25?0xd8cfba:r(i,4)<.4?0xb9bcbd:0xffffff})})
    for(const side of [-1,1])if(r(side+20)<.7&&k.edge>-9)up('pipe',lot,s,z,M,k.edge-.02,(k.h-.6)/2+.3,side*6.9,{scale:[1,k.h-1.2,1]})
    k.shop.forEach(([x,dz],i)=>{if(r(i,7)<.55)up('awning',lot,s,z,M,Math.min(x,-6.6),3.12,dz,{color:cloth[Math.floor(r(i,8)*6)],scale:[.8+.3*r(i,9),1,1.05]});if(r(i,10)<.38)up('board',lot,s,z,M,Math.min(x,-6.6)-1.0-.5*r(i,11),.116,dz+1.6,{color:sign[Math.floor(r(i,12)*5)],turn:(r(i,13)-.5)*.7+Math.PI*(r(i,14)<.3?.5:0)})})
    if(r(30)<.75)up('tank',lot,s,z,M,-2.5+4*r(31),k.h,-4+8*r(32),{color:r(33)<.45?0xd9a62e:r(33)<.75?0x2f74b0:0xe5e6e4});if(r(34)<.6)up('mast',lot,s,z,M,-4.5+3*r(35),k.h,-5+10*r(36),{turn:r(37)*3})}
   // 보도 위: 길마다 같은 자리
   const r=(a,b=0)=>dice(j+s*50,a+90,b)
   for(let i=0;i<4;i++)if(!stop&&r(1)<.62)up('post',lot,s,z,7,-18.45+11+.62,.116,-3.2+i*2.1,{curb:true})
   if(!stop&&r(5)<.45)for(let i=0;i<1+Math.floor(r(6)*3);i++)up('kick',lot,s,z,7,-18.45+11+1.35+.1*i,.116,5.0+i*.55,{curb:true,turn:1.2+r(i,7)*.5,color:[0x3fae6b,0xe2632f,0x3f63c9][Math.floor(r(8)*3)]})
   if(r(9)<.22)up('bags',lot,s,z,7,-18.45+11+1.5,.116,-6.4,{curb:true})
   for(let i=0;i<26;i++){const road=r(i,20)<.35,x=road?-.35-.55*r(i,21)**2:.35+3.6*r(i,22),hue=r(i,23);up('leaf',lot,s,z,7,-18.45+11+x,road?.022:.128,-8+16*r(i,24),{curb:true,turn:r(i,25)*6.28,scale:Array(3).fill(.10+.10*r(i,26)),color:hue<.35?0xa87a2c:hue<.6?0x8a5a26:hue<.8?0xc0a23a:0x5f7a34})}}
  for(const k of kinds7){if(!jobs[k].length)continue;const b=new T.InstancedMesh(shapes[k],stuff,jobs[k].length*3);b.frustumCulled=false;b.count=0;b.castShadow=!['leaf','tank','mast'].includes(k);b.receiveShadow=true;b.setColorAt(0,new T.Color());b.userData.kind=k;group7.add(b)}
  city.add(group7)}
 // 나무: 같은 나무를 돌리고 줄여 한 번 더 겹쳐 잎이 두 배가 된다. 자리마다 비율이 달라 모양이 저마다 다르다
 const lush=new Map(),turn7=new T.Matrix4(),one=new T.Matrix4(),size7=new T.Matrix4()
 const extra=b=>{if(!lush.has(b)){const q=new T.InstancedMesh(b.geometry,b.material,b.instanceMatrix.count);q.frustumCulled=false;q.count=0;q.renderOrder=b.renderOrder;lush.set(b,q);b.parent.add(q)}return lush.get(b)}
 const leafy=()=>streetTiles.flatMap(({batch:b})=>b.material===leaf75||b.material===needle79?[b,...(b.userData.lite?[b.userData.lite]:[])]:[])
 let seen7='',stamp=0
 const fill=()=>{
  // 지금 서 있는 건물 자리만 골라 물건을 놓는다. 교차로와 고가, 모노레일 자리는 건물과 함께 비워진다
  const open=new Set();for(const {batch} of streetTiles)if(batch.material===ghost75&&batch.geometry===cube)for(let i=0;i<batch.count;i++){const a=batch.instanceMatrix.array,x=a[i*16+12],z=a[i*16+14];open.add((x>-5.25?1:-1)+'|'+Math.round(z))}
  const walls=wallPosts.length>0
  for(const b of group7.children){let n=0;for(const q of jobs[b.userData.kind]){if(!(q.M&mood79.v)||q.curb&&walls)continue;const [s,z]=q.lot.split('|');for(const shift of [0,-352])if(open.has(s+'|'+(+z+shift))){one.copy(q.m);one.elements[14]+=shift;b.setMatrixAt(n,one);b.setColorAt(n++,q.c)}}
   b.count=n;b.instanceMatrix.needsUpdate=true;b.instanceColor.needsUpdate=true}
  for(const b of leafy()){const q=extra(b);const bush=b.geometry.boundingBox??(b.geometry.computeBoundingBox(),b.geometry.boundingBox),tall=bush.max.y>2.2;q.visible=tall;if(!tall)continue
   for(let i=0;i<b.count;i++){b.getMatrixAt(i,one);const h=dice(Math.round(one.elements[14]*.5)+(one.elements[12]>-5.25?50:0),3);turn7.makeRotationY(1.3+h*1.9);size7.makeScale(.80+.34*h,.90+.22*dice(Math.round(one.elements[14]*.5),8),1.10-.30*h);one.multiply(turn7).multiply(size7);q.setMatrixAt(i,one)}
   q.count=b.count;q.instanceMatrix.needsUpdate=true}
 }
 // 사람: 머리카락은 가닥이 보이고 정수리에 윤기가 돈다. 옷은 주름마다 밝기가 다르다
 for(const g of ['wall','trim'])level102.tool.only(wear82[g],{},p=>{
  p.vertexShader='varying float deep7;\n'+p.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\ndeep7=position.z;');p.fragmentShader='varying float deep7;\n'+p.fragmentShader.replace('#include <lights_lambert_fragment>',`
   float hair7=0.;if(lv102>6.5){float dark=dot(diffuseColor.rgb,vec3(.33));
    ${g==='trim'?`hair7=step(1.40,body82.y)*(1.-smoothstep(.035,.06,dark))*step(body82.z,.5);
    if(hair7>.5){float a=atan(body82.x,deep7+.02),k=fract(sin(floor(a*34.+3.*sin(body82.y*9.))*12.9898)*4375.5);vec3 tint=who82<.45?vec3(.030,.022,.018):who82<.75?vec3(.075,.042,.024):vec3(.12,.075,.040);diffuseColor.rgb=tint*(.55+1.0*k)+vec3(.05,.045,.04)*pow(max(0.,sin(body82.y*20.+k*1.6-1.2)),6.)*k;}`:''}
    if(hair7<.5){vec3 w7=vec3(body82.x,body82.y,deep7)*vec3(9.,13.,9.)+who82*31.;w7+=.9*sin(w7.yzx*1.3+1.);float f=sin(w7.y+w7.x*1.4+sin(w7.z*1.7)*1.2)*.6+sin(w7.y*2.3-w7.x*1.9+w7.z)*.4;f=f*.5+.5;diffuseColor.rgb*=mix(.80,1.14,f*f);diffuseColor.rgb+=vec3(.010,.010,.012)*(1.-smoothstep(.0,.05,dark));}}
   #include <lights_lambert_fragment>`)})
 level102.add(7,{
  early:()=>[...new Set([1,2,4].flatMap(M=>LOTS79[M]))].map(name=>()=>spots(name)),
  on(){if(!made)make();group7.visible=true;seen7='';for(const b of leafy())extra(b).visible=true},
  off(){group7.visible=false;for(const q of lush.values())q.visible=false},
  frame(){
   if(seen7!==lastStreet75+mood79.v+wallPosts.length){seen7=lastStreet75+mood79.v+wallPosts.length;fill()}
   for(const [b,q] of lush){q.castShadow=b.castShadow;q.receiveShadow=b.receiveShadow;q.customDepthMaterial=b.customDepthMaterial}
  }
 })
}
