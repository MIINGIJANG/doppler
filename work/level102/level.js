// 그래픽 단계(개발판 102): LEVEL 숫자 하나로 1~9단계의 변화를 켜고 끈다. LEVEL 3이면 1, 2, 3이 함께 켜진다.
// 단계 코드는 levels/1.js ~ levels/9.js에 넣고 level102.add(번호,{...})로 알린다. LEVEL 0에서는 아무것도 실행하지 않는다.
const level102=(()=>{
 const slots=Array.from({length:10},()=>[]),lit=new Set()
 let now=0,pair=null,front=null
 // 화면에 늘 붙어 있는 물건의 자리. 도로와 다른 장면, 다른 카메라, 다른 깊이를 써서 벽이나 차를 뚫지 않는다. 비어 있으면 그리지 않는다
 const pinned={scene:new T.Scene(),cam:new T.PerspectiveCamera(40,1,.01,20)}
 const tool={T,scene,cam,renderer:r,ego,pinned,uniforms:u77,clock:clock102,random:clock102.random}
 const half=o=>new T.WebGLRenderTarget(8,8,{type:T.HalfFloatType,...o}),fit=(t,w,h)=>{if(t.width!==w||t.height!==h)t.setSize(w,h)}
 // 화면 전체에 한 번 덧그리는 도구. at은 화면 자리(0~1), 넣고 싶은 값은 uniforms로 넘긴다
 let quad=null,stage=null,flat=null
 tool.pass=(fragment,uniforms={})=>{
  const m=new T.ShaderMaterial({uniforms,vertexShader:'varying vec2 at;void main(){at=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 at;'+fragment,depthTest:false,depthWrite:false})
  return to=>{if(!quad){quad=new T.Mesh(new T.PlaneGeometry(2,2));quad.frustumCulled=false;stage=new T.Scene();stage.add(quad);flat=new T.OrthographicCamera(-1,1,1,-1,0,1)}
   const auto=r.shadowMap.autoUpdate;quad.material=m;r.shadowMap.autoUpdate=false;r.setRenderTarget(to);r.render(stage,flat);r.shadowMap.autoUpdate=auto}
 }
 const each=(n,f)=>{for(const p of slots[n])f(p)}
 const api={slots,tool,pinned,get now(){return now},
  // 단계 하나에 여러 조각을 넣을 수 있다. on/off는 켜고 끌 때 한 번, frame은 그리기 직전, hdr은 색을 바꾸기 전 화면 전체에
  add(n,part){if(!(n>=1&&n<=9))throw Error('LEVEL '+n);slots[n].push(part);if(now>=n)part.on?.(tool);return part},
  set(n){
   n=Math.min(9,Math.max(0,Math.trunc(+n)||0));if(n===now)return now
   for(let k=now;k>n;k--)each(k,p=>p.off?.(tool))
   for(let k=now+1;k<=n;k++)each(k,p=>p.on?.(tool))
   now=n;for(const f of lit)f(n);globalThis.refreshDrive?.();return now
  },
  watch(f){lit.add(f)},
  filled(n){let k=0;for(let i=1;i<=n;i++)k+=slots[i].length;return k},
  frame(at){for(let k=1;k<=now;k++)each(k,p=>p.frame?.(tool,at))},
  // 장면을 그린 HDR 그림을 받아 단계별 효과를 차례로 얹고, 마지막 그림을 돌려준다
  hdr(world,w,h,camera){
   let at=world.texture
   for(let k=1;k<=now;k++)for(const p of slots[k])if(p.hdr){
    pair??=[half({depthBuffer:false}),half({depthBuffer:false})]
    const to=pair.find(t=>t.texture!==at);fit(to,w,h)
    p.hdr(tool,{input:at,output:to,depth:world.depthTexture,width:w,height:h,camera});at=to.texture}
   return at
  },
  // 붙박이 물건은 제 그림판에 따로 그려 두고 색을 바꾸기 직전에 겹친다
  front(w,h){
   if(!now||!pinned.scene.children.some(o=>o.visible))return null
   front??=half({samples:4});fit(front,w,h);pinned.cam.aspect=w/h;pinned.cam.updateProjectionMatrix()
   const auto=r.shadowMap.autoUpdate;r.shadowMap.autoUpdate=false;r.setRenderTarget(front);r.setClearColor(0,0);r.clear();r.render(pinned.scene,pinned.cam);r.shadowMap.autoUpdate=auto
   return front.texture
  }}
 Object.defineProperty(globalThis,'LEVEL',{configurable:true,get:()=>now,set:api.set})
 return globalThis.level102=api
})()
// 사진 도구가 시간을 건너뛸 때는 계산만 하고 그리지 않는다. 평소 화면에는 이 줄이 걸리지 않는다
if(clock102.hold){globalThis.fixedQuality77=true;const draw=r.render;r.render=(...a)=>{if(!clock102.quiet)return draw.apply(r,a)}}
