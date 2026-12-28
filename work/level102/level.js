// 그래픽 단계(개발판 102): LEVEL 숫자 하나로 1~9단계의 변화를 켜고 끈다. LEVEL 3이면 1, 2, 3이 함께 켜진다.
// 단계 코드는 levels/1.js ~ levels/9.js에 넣고 level102.add(번호,{...})로 알린다. LEVEL 0에서는 아무것도 실행하지 않는다.
const level102=(()=>{
 const slots=Array.from({length:10},()=>[]),lit=new Set()
 let now=0,pair=null,front=null
 // 화면에 늘 붙어 있는 물건의 자리. 도로와 다른 장면, 다른 카메라, 다른 깊이를 써서 벽이나 차를 뚫지 않는다. 비어 있으면 그리지 않는다
 const pinned={scene:new T.Scene(),cam:new T.PerspectiveCamera(40,1,.01,20)}
 const tool={T,scene,cam,renderer:r,ego,pinned,uniforms:u77,clock:clock102,random:clock102.random}
 // 단계용 재질(rich): 1단계부터는 같은 재질의 다른 프로그램을 쓴다. LEVEL 0의 프로그램에는 글자 하나 더하지 않는다.
 // 한 번 만든 프로그램은 재질마다 남아 있어서, 처음 한 번만 준비하면 그 뒤로는 바로 바뀐다
 const rich={on:false,ready:false,job:0,version:1,every:[],uniforms:{lv102:{value:0}},own:new Map(),worn:new Set()}
 {const plain=T.Material.prototype.onBeforeCompile
  T.Material.prototype.onBeforeCompile=function(p,q){plain.call(this,p,q);Object.assign(p.uniforms,rich.uniforms);if(!this.defines?.RICH102)return;p.vertexShader='uniform float lv102;\n'+p.vertexShader;p.fragmentShader='uniform float lv102;\n'+p.fragmentShader;for(const f of rich.every)f(p,this)}}
 // 장면에 있는 재질을 모두 단계용으로(또는 처음 것으로) 바꾼다. 차처럼 나중에 생기는 것도 있어 장마다 살핀다
 const kinds=m=>m.isMeshStandardMaterial||m.isMeshLambertMaterial||m.isMeshBasicMaterial
 const wear=m=>{if(!kinds(m)||m.colorWrite===false||m.defines?.RICH102===rich.version)return;m.defines={...m.defines,RICH102:rich.version};m.needsUpdate=true;rich.worn.add(m)}
 const dress=on=>{
  if(on)scene.traverse(o=>{const m=o.material;if(m)Array.isArray(m)?m.forEach(wear):wear(m)})
  else if(rich.on){for(const m of rich.worn){const d={...m.defines};delete d.RICH102;m.defines=m.isMeshStandardMaterial?d:undefined;m.needsUpdate=true}rich.worn.clear()}
  rich.on=on}
 // 모든 재질에 넣을 것: every(f). 재질 하나에만 넣을 것: only(재질, 값, f, 이름). f는 그 재질의 원래 고침이 끝난 뒤에 불린다
 // 색만 다른 차 도장처럼 셰이더 글이 같은 재질끼리는 이름을 같게 주어 프로그램 하나를 나눠 쓴다
 tool.every=(f,uniforms={})=>{Object.assign(rich.uniforms,uniforms);rich.every.push(f)}
 let ids=0
 tool.only=(m,uniforms,f,name)=>{
  let q=rich.own.get(m)
  if(!q){q={list:[],base:m.onBeforeCompile,key:m.customProgramCacheKey};rich.own.set(m,q);const id=name??++ids,own=Object.hasOwn(m,'onBeforeCompile'),plainKey=Object.hasOwn(m,'customProgramCacheKey')
   m.onBeforeCompile=function(p,r){(own?q.base:T.Material.prototype.onBeforeCompile).call(this,p,r);for(const a of q.list)Object.assign(p.uniforms,a.uniforms);if(this.defines?.RICH102)for(const a of q.list)a.f(p,this)}
   m.customProgramCacheKey=function(){return (plainKey?q.key.call(this):'')+(this.defines?.RICH102?'·'+id:'')}}
  q.list.push({uniforms,f});if(m.defines?.RICH102)m.needsUpdate=true}
 // 화면 전체 효과가 함께 쓰는 눈: 화면 자리에서 거리와 세계 자리를 구한다. 굽은 길은 bent를 빼면 곧은 길이 된다
 tool.eye={deep:{value:null},near:{value:.15},far:{value:1000},ray:{value:new T.Vector4()},eyeWorld:{value:new T.Matrix4()},eyeView:{value:new T.Matrix4()},eyeAt:{value:new T.Vector3()},size:{value:new T.Vector2()},road61:curve61,lv102:rich.uniforms.lv102,tick102:{value:0},guide:{value:new T.Vector4()},mark:{value:new T.Vector4()}}
 tool.EYE=`uniform highp sampler2D deep;uniform float near,far,lv102,tick102;uniform vec4 ray,road61,guide,mark;uniform mat4 eyeWorld,eyeView;uniform vec3 eyeAt;uniform vec2 size;
  float gap(vec2 p){float d=textureLod(deep,p,0.).x;return near*far/(far-d*(far-near));}
  vec3 spot(vec2 p,float z){return vec3((p*2.-1.)*ray.xy*z+ray.zw*z,-z);}
  vec3 world(vec3 v){return (eyeWorld*vec4(v,1.)).xyz;}
  vec3 bent(vec3 w){float d=max(0.,-w.z-10.),s=d*d/(1.+d/150.);return vec3(road61.xy*s,0.);}
  vec3 paper(vec3 v){vec4 q=vec4((v.xy/-v.z-ray.zw)/ray.xy*.5+.5,-v.z,1.);return q.xyz;}
  // 도로 위 안내 띠와 방향 표시 자리(곧게 편 세계 자리). 여기는 흐리거나 덮지 않는다
  float told(vec3 w){return w.y<.3&&(abs(w.x-guide.x)<guide.y&&w.z<guide.z&&w.z>guide.w||length(w.xz-mark.xy)<mark.z)?1.:0.;}
  float grain(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
 `
 const see=(depth,w,h,camera)=>{const e=tool.eye,m=camera.projectionMatrix.elements;e.deep.value=depth;e.near.value=camera.near;e.far.value=camera.far;e.ray.value.set(1/m[0],1/m[5],m[8]/m[0],m[9]/m[5]);e.eyeWorld.value.copy(camera.matrixWorld);e.eyeView.value.copy(camera.matrixWorldInverse);e.eyeAt.value.copy(camera.position);e.size.value.set(w,h);e.tick102.value=clock102.tick%4096}
 const half=o=>new T.WebGLRenderTarget(8,8,{type:T.HalfFloatType,...o}),fit=(t,w,h)=>{if(t.width!==w||t.height!==h)t.setSize(w,h)}
 // 화면 전체에 한 번 덧그리는 도구. at은 화면 자리(0~1), 넣고 싶은 값은 uniforms로 넘긴다
 let quad=null,stage=null,flat=null;const passes=[]
 tool.pass=(fragment,uniforms={})=>{
  const m=new T.ShaderMaterial({uniforms,vertexShader:'varying vec2 at;void main(){at=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 at;'+fragment,depthTest:false,depthWrite:false})
  passes.push(m)
  const draw=to=>{if(!quad){quad=new T.Mesh(new T.PlaneGeometry(2,2));quad.frustumCulled=false;stage=new T.Scene();stage.add(quad);flat=new T.OrthographicCamera(-1,1,1,-1,0,1)}
   const auto=r.shadowMap.autoUpdate;quad.material=m;r.shadowMap.autoUpdate=false;r.setRenderTarget(to);r.render(stage,flat);r.shadowMap.autoUpdate=auto}
  draw.material=m;draw.uniforms=uniforms;return draw
 }
 // 단계에서만 쓰는 그림(sky102): 1단계 이상을 처음 켤 때 비로소 푼다. LEVEL 0만 쓰면 읽지 않는다
 const pictures=new Map()
 tool.picture=(name,set={})=>{const t=new T.Texture();t.colorSpace=T.SRGBColorSpace;t.generateMipmaps=false;t.minFilter=T.LinearFilter;Object.assign(t,set);pictures.set(name,t);return t}
 const load=()=>typeof Image!=='function'?Promise.resolve():Promise.all([...pictures].filter(q=>!q[1].image).map(async([k,t])=>{t.image=await open104(k,sky102[k]);t.needsUpdate=true})).catch(e=>console.error(e))
 // 작은 그림판: 화면의 1/k 크기. 효과는 대개 절반이나 4분의 1로 구한 뒤 매끈하게 키워 얹는다
 tool.sheet=(k=1,o={})=>{const t=half({depthBuffer:false,...o});t.fit=(w,h)=>{fit(t,Math.max(8,Math.ceil(w/k)),Math.max(8,Math.ceil(h/k)));return t};return t}
 const each=(n,f)=>{for(const p of slots[n])f(p)}
 let want=0,last=null
 const turn=n=>{
  if(n===now)return
  for(let k=now;k>n;k--)each(k,p=>p.off?.(tool))
  for(let k=now+1;k<=n;k++)each(k,p=>p.on?.(tool))
  now=n;for(const f of lit)f(n);globalThis.refreshDrive?.()
 }
 // 처음 켤 때 한 번: 9단계까지의 프로그램을 뒤에서 만들게 시키고, 다 될 때까지는 지금 화면을 그대로 둔다
 // 오래 걸리는 계산은 단계가 잘게 나눈 일(early)로 내놓는다. 화면이 멈추지 않게 먼저 조금씩 끝내 둔다
 const prepare=()=>{
  if(rich.job)return
  const chores=slots.flat().flatMap(p=>p.early?.()??[]),next=()=>{const s=performance.now();while(chores.length&&performance.now()-s<8)chores.shift()();if(chores.length)rich.job=setTimeout(next,16);else build()}
  rich.job=setTimeout(next,16)
 }
 const build=()=>{
  const back=r.getRenderTarget(),like=half({samples:4}),at=now
  for(let k=now+1;k<=9;k++)each(k,p=>p.on?.(tool));if(last)for(let k=1;k<=9;k++)each(k,p=>p.frame?.(tool,last))
  dress(true);r.setRenderTarget(like)
  try{r.compile(scene,cam);if(dark104){const L=[];scene.traverse(o=>L.push(o));dark104(L,cam)}if(passes.length){const s=new T.Scene();for(const m of passes)s.add(new T.Mesh(new T.PlaneGeometry(),m));r.compile(s,cam)}}catch(e){console.error(e);rich.broken=true}
  r.setRenderTarget(back);like.dispose();dress(false);for(let k=9;k>at;k--)each(k,p=>p.off?.(tool))
  let here=false;load().then(()=>{here=true})
  const began=performance.now(),look=()=>{if(performance.now()-began<20000&&(!here||r.info.programs.some(p=>!p.isReady())))return;clearInterval(rich.job);rich.job=0;if(rich.broken){want=0;for(const f of lit)f(0);return}rich.ready=true;turn(want)}
  rich.job=setInterval(look,120)
 }
 const api={slots,tool,pinned,rich,load,get now(){return now},
  // 단계 하나에 여러 조각을 넣을 수 있다. on/off는 켜고 끌 때 한 번, frame은 그리기 직전, hdr은 색을 바꾸기 전 화면 전체에
  add(n,part){if(!(n>=1&&n<=9))throw Error('LEVEL '+n);slots[n].push(part);if(now>=n)part.on?.(tool);return part},
  set(n){
   n=rich.broken?0:Math.min(9,Math.max(0,Math.trunc(+n)||0));want=n
   if(n&&!rich.ready&&rich.every.length+rich.own.size){if(clock102.hold)rich.ready=true;else{prepare();for(const f of lit)f(want);return want}}
   turn(n);return want
  },
  // 준비가 끝나지 않아 아직 앞 단계가 보이는 중인지
  get waiting(){return want!==now},
  // 단계용 재질로 갈아입히고 나서 길가 반사 띠를 찍는다. 반사 띠는 단계 숫자와 상관없이 늘 같은 모습으로 찍힌다
  before(){dress(now>0);rich.uniforms.lv102.value=now&&3;return now?'·':''},
  watch(f){lit.add(f)},
  filled(n){let k=0;for(let i=1;i<=n;i++)k+=slots[i].length;return k},
  frame(at){last=at;{const e=tool.eye;if(route.visible&&ribbon.visible){ribbon.updateWorldMatrix(true,false);const m=ribbon.matrixWorld.elements;e.guide.value.set(m[12],1.12,m[14]+.1,m[14]-m[10])}else e.guide.value.set(0,-1,0,0)
    senseMarker.updateWorldMatrix(false,true);const m=senseMarker.children[0].matrixWorld.elements;e.mark.value.set(m[12],m[14],senseMarker.visible?.95:-1,0)}
   rich.uniforms.lv102.value=now;for(let k=1;k<=now;k++)each(k,p=>p.frame?.(tool,at))},
  // 장면을 그린 HDR 그림을 받아 단계별 효과를 차례로 얹고, 마지막 그림을 돌려준다
  hdr(world,w,h,camera){
   let at=world.texture;see(world.depthTexture,w,h,camera)
   for(let k=1;k<=now;k++)for(const p of slots[k])if(p.hdr){
    pair??=[half({depthBuffer:false}),half({depthBuffer:false})]
    const to=pair.find(t=>t.texture!==at);fit(to,w,h)
    // 할 일이 없으면 false를 돌려주고, 그때는 앞 그림을 그대로 쓴다
    if(p.hdr(tool,{input:at,output:to,depth:world.depthTexture,width:w,height:h,camera})!==false)at=to.texture}
   return at
  },
  // 붙박이 물건은 제 그림판에 따로 그려 두고 색을 바꾸기 직전에 겹친다
  front(w,h){
   if(!now||!pinned.scene.children.some(o=>o.visible))return null
   front??=half({samples:4});fit(front,w,h);pinned.cam.aspect=w/h;pinned.cam.updateProjectionMatrix()
   const auto=r.shadowMap.autoUpdate;r.shadowMap.autoUpdate=false;r.setRenderTarget(front);r.setClearColor(0,0);r.clear();r.render(pinned.scene,pinned.cam);r.shadowMap.autoUpdate=auto
   return front.texture
  }}
 Object.defineProperty(globalThis,'LEVEL',{configurable:true,get:()=>want,set:api.set})
 return globalThis.level102=api
})()
// 사진 도구가 시간을 건너뛸 때는 계산만 하고 그리지 않는다. 평소 화면에는 이 줄이 걸리지 않는다
if(clock102.hold){globalThis.fixedQuality77=true;const draw=r.render;r.render=(...a)=>{if(!clock102.quiet)return draw.apply(r,a)}}
