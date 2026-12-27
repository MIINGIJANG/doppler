// 길 끝: 가까운 거리(272m)와 같은 건물을 그대로 이어 900m까지 세우고, 뒷줄 건물, 가로수, 가로등, 먼 차 불빛을 채운다.
// 배경일 뿐이라 주행과 감지는 이 코드를 모른다.
cam.far=1000;cam.updateProjectionMatrix()
const far78=group(scene),back78=group(rearCity75),wide78={value:1}
const facade78=new T.MeshLambertMaterial({color:0xffffff})
facade78.onBeforeCompile=function(p,q){
 T.Material.prototype.onBeforeCompile.call(this,p,q);Object.assign(p.uniforms,{sky76,night75})
 p.vertexShader='varying vec3 spot78,face78,size78;varying float seed78;\n'+p.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
  size78=vec3(length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz),length(instanceMatrix[2].xyz));
  spot78=vec3(position.x*size78.x,(position.y+.5)*size78.y,position.z*size78.z);face78=normal;seed78=fract(sin(dot(size78,vec3(3.17,7.31,1.93))+instanceColor.r*91.7)*437.5);`)
 p.fragmentShader='varying vec3 spot78,face78,size78;varying float seed78;uniform vec3 sky76;uniform float night75;float r78(vec2 p){p=fract(p*vec2(.1031,.1130)+seed78);p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.y*31.);}\n'
 +'float band78(float x,float a,float b){float w=max(fwidth(x),.0001),f=fract(x);if(w>1.)return b-a;return clamp((min(f+w*.5,b)-max(f-w*.5,a))/w,0.,1.);}\n'
 +p.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
  float up78=step(.5,face78.y),u78=abs(face78.x)>.5?spot78.z+size78.z*.5:spot78.x+size78.x*.5,wid78=abs(face78.x)>.5?size78.z:size78.x;
  float n78=max(2.,floor(wid78/mix(2.1,3.4,seed78))),y78=(spot78.y-4.4)/3.25,g78=u78/wid78*n78,top78=smoothstep(size78.y-.95,size78.y-.85,spot78.y);
  float tall78=step(.0,y78)*(1.-top78)*(1.-up78);
  float ribbon78=step(.72,seed78),pane78=band78(g78,mix(.20,.03,ribbon78),mix(.80,.97,ribbon78))*band78(y78,.24,.80)*tall78;
  float shop78=(1.-step(.0,y78))*(1.-up78)*step(abs(size78.z-14.45),.2),open78=band78(u78/4.8,.05,.95)*step(.35,spot78.y)*step(spot78.y,3.3);
  vec2 cell78=vec2(floor(g78),floor(y78));float fine78=1.-smoothstep(.45,1.1,max(fwidth(g78),fwidth(y78)));
  float room78=r78(cell78+face78.xz*7.),lit78=mix(.36,step(.60,room78)*(.45+.55*r78(cell78+3.)),fine78);
  diffuseColor.rgb*=mix(1.,.80+.24*r78(vec2(floor(y78),1.)),.35)*mix(1.,1.18,top78);
  diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.20,.20,.205),up78);
  diffuseColor.rgb*=mix(1.,.62,band78(y78,.95,1.)*tall78*.7);
  diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(.055,.07,.085),vec3(.16,.20,.24),r78(cell78+9.)*fine78+.3),pane78);
  diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.10,.095,.09),shop78*open78);
 `).replace('#include <lights_fragment_maps>',`#include <lights_fragment_maps>
  irradiance+=sky76*(.72+.45*inverseTransformDirection(normal,viewMatrix).y)+vec3(1.,.70,.42)*night75*(1.1*smoothstep(11.,1.,spot78.y)+.12);`)
 .replace('#include <emissivemap_fragment>',`
  vec3 warm78=mix(vec3(1.,.66,.36),vec3(.82,.90,1.),step(.74,r78(cell78+5.)));
  totalEmissiveRadiance+=warm78*lit78*pane78*night75*1.05+sky76*.045*pane78*(1.-night75);
  vec3 sign78=r78(vec2(floor(u78/4.8),2.))>.5?vec3(1.,.72,.42):r78(vec2(floor(u78/4.8),4.))>.5?vec3(.55,.85,1.):vec3(1.,.38,.30);
  totalEmissiveRadiance+=shop78*night75*(vec3(1.,.74,.46)*.62*open78+sign78*.9*step(3.4,spot78.y)*step(spot78.y,4.1)*step(.4,r78(vec2(floor(u78/4.8),8.))));
 `)
}
facade78.customProgramCacheKey=()=>'facade78'
// 가까운 거리의 건물 칸을 그대로 옮겨 온 앞줄, 그 뒤에 높이가 제각각인 뒷줄
const lots78=[],crowns78=[]
{
 const rnd=(j,s,k)=>{const v=Math.sin(j*91.7+s*47.3+k*17.9)*43758.5453;return v-Math.floor(v)}
 const shade=[0xb9b3a8,0x8f7466,0xc9c6bf,0x8d959b,0xa89a88,0x6f767d,0xd2cec6,0x9b8b7c]
 for(let j=0;j<22;j++)for(const s of [-1,1]){
  const z=-16*j+32,x=-5.25+s*11
  const c=new T.Color(shade[Math.floor(rnd(j,s,1)*8)]).multiplyScalar(.90+.2*rnd(j,s,2))
  for(const M of [1,2,4]){const box78=jobs75.get(cube.uuid+ghost75.uuid)?.items.find(q=>q.mood===M&&Math.abs(q.z-z)<.1&&Math.sign(q.m.elements[12]+5.25)===s),h=box78?box78.m.elements[5]+.4:18
   lots78.push({x:x+s*13.2,z,w:11.5,h,l:14.45,c,front:true,mood:M});if(rnd(j,s,3)<.7)lots78.push({x:x+s*(11.5+3*rnd(j,s,4)),z:z+4*(rnd(j,s,5)-.5),w:4.5,h:h+2.7,l:5,c:c.clone().multiplyScalar(.85),front:true,mood:M})}
  // 뒷줄
  for(const [row,near] of [[0,27],[1,58]])if(rnd(j,s,20+row)<.62){
   const w=12+12*rnd(j,s,21+row),l=15+13*rnd(j,s,23+row),H=(row?26:17)+(row?62:38)*rnd(j,s,25+row)**2.1,apt=row?rnd(j,s,35)<.75:H>34,q=new T.Color(apt?[0xdedcd4,0xd2d6d6,0xe2d8c6,0xc9cfd0][Math.floor(rnd(j,s,27+row)*4)]:shade[Math.floor(rnd(j,s,27+row)*8)]),X=x+s*(near+w/2+8*rnd(j,s,29+row)),Z=z+5*(rnd(j,s,31+row)-.5)
   lots78.push({x:X,z:Z,w,h:H,l,c:q});if(H>34)lots78.push({x:X,z:Z,w:w*.72,h:H+5+8*rnd(j,s,33+row),l:l*.7,c:q.clone().multiplyScalar(.94)})
   else lots78.push({x:X+w*.2,z:Z,w:4,h:H+2.6,l:4.6,c:q.clone().multiplyScalar(.8)})
  }
  crowns78.push({x:x+s*2.14,z,s:.92+rnd(j,s,40)*.25})
 }
}
const mass78=[far78,back78].map(g=>{const m=new T.InstancedMesh(cube,facade78,lots78.length*4);m.frustumCulled=false;m.setColorAt(0,new T.Color());g.add(m);return m})
const bush78=new T.IcosahedronGeometry(1,2)
{const p=bush78.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),k=1+.16*Math.sin(x*7+z*3)*Math.cos(y*6+x*2);p.setXYZ(i,x*k,y*k,z*k)}bush78.computeVertexNormals()}
const green78=new T.MeshLambertMaterial({color:0x3f5a2a});green78.onBeforeCompile=function(p,q){T.Material.prototype.onBeforeCompile.call(this,p,q);p.uniforms.sky76=sky76;p.uniforms.night75=night75;p.fragmentShader='uniform vec3 sky76;uniform float night75;\n'+p.fragmentShader.replace('#include <lights_fragment_maps>','#include <lights_fragment_maps>\nirradiance+=sky76*(.6+.5*inverseTransformDirection(normal,viewMatrix).y)+vec3(1.,.74,.42)*night75*.8;')};green78.customProgramCacheKey=()=>'green78'
const trees78=[far78,back78].map(g=>{const m=new T.InstancedMesh(bush78,green78,crowns78.length*4);m.frustumCulled=false;g.add(m);return m})
// 이어지는 노면: 차선, 연석, 보도까지 한 장
const road78=new T.MeshLambertMaterial({color:0xffffff})
road78.onBeforeCompile=function(p,q){
 T.Material.prototype.onBeforeCompile.call(this,p,q);Object.assign(p.uniforms,{sky76,night75,meters62:distance62});AT77(p)
 p.fragmentShader='varying vec3 at77;uniform vec3 sky76;uniform float night75,meters62;float bar78(float x,float c,float h){float w=max(fwidth(x),.001);return clamp((min(x+w*.5,c+h)-max(x-w*.5,c-h))/w,0.,1.);}\n'+p.fragmentShader.replace('#include <color_fragment>',`
  float x=at77.x,z=at77.z-meters62,a=abs(x+5.25);
  vec3 c=vec3(.135,.135,.137);float dash=.46;
  float white=(bar78(a,3.5,.071)+bar78(a,7.,.071))*dash+bar78(a,10.5,.071);
  c=mix(c,vec3(.62),clamp(white,0.,1.));c=mix(c,vec3(.55,.30,.04),bar78(a,.12,.071));
  float w=max(fwidth(a),.001);c=mix(c,vec3(.36,.355,.34),clamp((a-11.)/w+.5,0.,1.));c=mix(c,vec3(.17,.18,.15),clamp((a-19.)/w+.5,0.,1.));
  diffuseColor.rgb=c;
 `).replace('#include <lights_fragment_maps>','#include <lights_fragment_maps>\nirradiance+=sky76*1.1+vec3(1.,.72,.44)*night75*(.62*smoothstep(15.,8.,a)+.1);')
}
road78.customProgramCacheKey=()=>'road78'
{const g=new T.PlaneGeometry(260,720,26,60);g.rotateX(-Math.PI/2);const m=new T.Mesh(g,road78);m.position.set(-5.25,-.03,-612);m.frustumCulled=false;far78.add(m)}
// 점 불빛: 가로등과 먼 차. 멀어져도 한 점으로 남는다
function dots78(n,size){const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(n*3),3));g.setAttribute('color',new T.BufferAttribute(new Float32Array(n*3),3))
 const m=new T.Points(g,new T.PointsMaterial({map:flare,size,vertexColors:true,transparent:true,depthWrite:false,blending:T.AdditiveBlending,fog:false}));m.frustumCulled=false;m.renderOrder=2;return m}
const lamps78=dots78(120,3.4),eyes78=dots78(128,1.9);far78.add(lamps78,eyes78)
// 먼 차의 몸
const flow78=[];{const L=[-3.5,0,3.5],R=[-7,-10.5,-14];for(let i=0;i<32;i++){const own=i<15,k=(i*.618034)%1;flow78.push({own,x:(own?L:R)[i%3],at:k*640,c:new T.Color([0x24415f,0xe4e7ea,0x3b4148,0x9c2f2b,0xaab4bd,0x1d2126,0xd8d8d4][i%7])})}}
const bodies78=['paint','glass'].filter(g=>kit75('hatch').far[g]).map(g=>{const m=new T.InstancedMesh(kit75('hatch').far[g],g==='paint'?new T.MeshLambertMaterial({color:0xffffff,vertexColors:true}):new T.MeshLambertMaterial({color:0x1a2026}),flow78.length);m.frustumCulled=false;if(g==='paint')m.setColorAt(0,new T.Color());far78.add(m);return m})
const turn78=new T.Quaternion(),flip78=new T.Quaternion().setFromAxisAngle(new T.Vector3(0,1,0),Math.PI),spot78=new T.Vector3(),size78=new T.Vector3(),tint78=new T.Color()
let lastFar78=''
function fill78(base,gap,half,rear){
 const key=[mood79.v,Math.round((rail79.w-base)/4),Math.floor(base/8),gap===Infinity?'':Math.round(gap/4),half,rear].join();if(key===lastFar78)return;lastFar78=key
 const lo=-272,hi=230;for(const [i,m] of mass78.entries()){let n=0;for(const shift of [352,0,-352,-704,-1056])for(const q of lots78){
   const z=q.z+shift,w=z+base;if(i?(!rear||w<-10||w>620||q.front&&w<hi-8):(w<-930||w>-14||q.front&&w-7.7>=lo))continue
   if(q.mood&&!(q.mood&mood79.v)||railClear79(w,q.l/2)||Math.abs(z-gap)<(half+q.l/2)&&q.front)continue
   if(n>=lots78.length*4)break
   streetMatrix.compose(spot78.set(q.x,q.h/2-.1,w),turn78,size78.set(q.w,q.h,q.l));m.setMatrixAt(n,streetMatrix);m.setColorAt(n++,q.c)}
  m.count=n;m.instanceMatrix.needsUpdate=m.instanceColor.needsUpdate=true}
 for(const [i,m] of trees78.entries()){let n=0;for(const shift of [352,0,-352,-704,-1056])for(const q of crowns78){const z=q.z+shift,w=z+base;if(i?(!rear||w<hi||w>600):(w<-900||w+1.4>=lo)||Math.abs(z-gap)<half+3||railClear79(w,1))continue;if(n>=crowns78.length*4)break
   streetMatrix.compose(spot78.set(q.x,4.1*q.s,w),turn78,size78.set(1.9*q.s,1.95*q.s,1.9*q.s));m.setMatrixAt(n++,streetMatrix)}m.count=n;m.instanceMatrix.needsUpdate=true}
}
// 걷는 사람: 보도 안쪽에서만 움직인다
const walk78={value:0},people78=[],folk78=group(city)
{const rnd=(i,k)=>{const v=Math.sin(i*63.7+k*21.9)*43758.5453;return v-Math.floor(v)},coat=[0x2b3440,0x54302c,0x9c9486,0x39463c,0x6b5640,0x1c1f24,0x485a72,0xc2beb4,0x3a3a40,0x74808a]
 for(let i=0;i<46;i++){const s=i%2?1:-1,way=rnd(i,1)<.5?1:-1,pair=i%5===3;people78.push({x:-5.25+s*(11+3.7+2.7*rnd(pair?i-2:i,2))+(pair?.62*s:0),at:pair?people78[i-2].at+.2:352*rnd(i,3),v:pair?people78[i-2].v:way*(1.05+.5*rnd(i,4)),k:.93+.12*rnd(i,5),c:new T.Color(coat[Math.floor(rnd(i,6)*10)])})}}
const cloth78=(o)=>{const m=new T.MeshLambertMaterial(o);m.onBeforeCompile=function(p,q){T.Material.prototype.onBeforeCompile.call(this,p,q);Object.assign(p.uniforms,{sky76,night75,walk78})
  p.vertexShader='uniform float walk78;\n'+p.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
   {float s=sign(position.x),ph=walk78*5.6+fract(instanceMatrix[3].x*7.31)*40.,leg=1.-smoothstep(.80,.95,position.y),arm=smoothstep(.185,.215,abs(position.x))*step(.8,position.y);
    float a=sin(ph)*s*.46*leg*(1.-arm)-sin(ph)*s*.40*arm,h=mix(.92,1.42,arm),dy=transformed.y-h,kn=leg*max(0.,.5-position.y)*max(0.,-cos(ph)*s)*.55;
    transformed.z+=dy*sin(a)*1.+kn;transformed.y=h+dy*cos(a)+kn*.35;transformed.y+=abs(cos(ph))*.022;}`)
  p.vertexShader='varying vec3 body78;varying float who78;\n'+p.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nbody78=position;who78=fract(instanceMatrix[3].x*7.31);')
  p.fragmentShader='varying vec3 body78;varying float who78;uniform vec3 sky76;uniform float night75;\n'+p.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
   {float leg=step(body78.y,.95)*step(.10,body78.y)*step(abs(body78.x),.2);vec3 pant=who78<.3?vec3(.025,.035,.065):who78<.55?vec3(.16,.13,.09):who78<.8?vec3(.02):vec3(.11,.12,.13);diffuseColor.rgb=mix(diffuseColor.rgb,pant,leg);
    diffuseColor.rgb*=.80+.22*sin(body78.y*37.+body78.x*21.+who78*9.)*sin(body78.x*29.);diffuseColor.rgb*=1.-.55*step(abs(body78.x),.012)*step(1.0,body78.y)*step(body78.y,1.42)*step(.5,who78);}`).replace('#include <lights_fragment_maps>','#include <lights_fragment_maps>\nirradiance+=sky76*(.7+.4*inverseTransformDirection(normal,viewMatrix).y)+vec3(1.,.72,.44)*night75*1.1;')}
 m.customProgramCacheKey=()=>'cloth78';return m}
const crowd78=Object.entries(kit75('person').near).map(([g,geo])=>{const m=new T.InstancedMesh(geo,cloth78({color:0xffffff,vertexColors:true}),people78.length);m.frustumCulled=false;m.castShadow=false;if(g==='wall')m.setColorAt(0,new T.Color());folk78.add(m);return m})
const blot78=new T.InstancedMesh(new T.PlaneGeometry(.95,.95).rotateX(-Math.PI/2),sm,people78.length);blot78.frustumCulled=false;folk78.add(blot78)
function folkUpdate(mx,now,gap,half){
 walk78.value=now;let n=0;const base=mx%352
 for(const q of people78){const w=((q.at+q.v*now+mx)%352+352)%352-315;if(w>-24||w<-170||w>cityCut78.z||Math.abs(w-gap)<half)continue
  streetMatrix.compose(spot78.set(q.x,.12,w-base),q.v<0?turn78:flip78,size78.setScalar(q.k));for(const m of crowd78){m.setMatrixAt(n,streetMatrix);if(m.instanceColor)m.setColorAt(n,q.c)}
  spot78.y=.135;streetMatrix.compose(spot78,turn78,size78);blot78.setMatrixAt(n++,streetMatrix)}
 for(const m of [...crowd78,blot78]){m.count=n;m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true}
}
// 가까운 것부터 그려 가려진 먼 건물과 하늘은 색을 계산하지 않게 한다
for(const {batch,back} of streetTiles)if(batch.material===leaf75){batch.renderOrder=.5;back.renderOrder=.5}
far78.traverse(o=>{if(o.isMesh)o.renderOrder=1});back78.traverse(o=>{if(o.isMesh)o.renderOrder=1});sky62.renderOrder=1.5
function far78Update(mx,now,tun,glow,rx,over,rear,river){
 far78.visible=!tun;if(tun)return
 const base=mx%352,step=base-Math.floor(base/8)*8
 fill78(Math.floor(base/8)*8,rx==null?Infinity:-rx-Math.floor(base/8)*8,over?14:16,rear)
 for(const m of [mass78[0],trees78[0]])m.position.z=step
 for(const m of [mass78[1],trees78[1]])m.position.z=-Math.floor(base/8)*8
 mass78[0].visible=trees78[0].visible=true
 folkUpdate(mx,now,rx==null?1e9:-rx,16)
 // 가로등
 let p=lamps78.geometry.attributes.position,c=lamps78.geometry.attributes.color,n=0
 if(glow>.01)for(let z=mx%16-152;z>-880&&n<p.count-1;z-=16){if(river&&z>-250)continue;for(const s of [-1,1]){p.setXYZ(n,-5.25+s*10.37,6.27,z);const k=glow*(.85*Math.exp(z/620));c.setXYZ(n++,k,k*.80,k*.52)}}
 lamps78.geometry.setDrawRange(0,n);lamps78.visible=n>0;p.needsUpdate=c.needsUpdate=true
 p=eyes78.geometry.attributes.position;c=eyes78.geometry.attributes.color;n=0
 for(let i=0;i<flow78.length;i++){const q=flow78[i],d=250+(((q.own?q.at+15*now-mx*.9:q.at-mx-14*now)%640)+640)%640,k=Math.min(1,(d-250)/70)*Math.min(1,(890-d)/60)
  streetMatrix.compose(spot78.set(q.x,0,-d),q.own?turn78:flip78,size78.setScalar(Math.max(.001,k)));for(const m of bodies78){m.setMatrixAt(i,streetMatrix);if(m.instanceColor)m.setColorAt(i,q.c)}
  const w=k*(.10+.90*glow)*Math.exp(-d/800);for(const s of [-.66,.66]){p.setXYZ(n,q.x+s,.78,-d+(q.own?1.95:1.95));q.own?c.setXYZ(n++,w*.95,w*.07,w*.05):c.setXYZ(n++,w*1.1,w*1.06,w*.95)}}
 for(const m of bodies78){m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true}
 eyes78.geometry.setDrawRange(0,n);p.needsUpdate=c.needsUpdate=true
}
