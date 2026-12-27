// 장면을 밝기 그대로(HDR) 한 번 그린 뒤, 틈과 바닥이 맞닿는 곳의 그늘을 계산해 얹는다.
// 그늘은 가로세로 절반 크기로 구해 비용을 줄이고, 깊이가 비슷한 이웃끼리만 섞어 테두리가 번지지 않게 한다.
const post84=(()=>{
 const gl=r.getContext?.();if(!gl||typeof r.setRenderTarget!=='function'||!gl.getExtension||typeof WebGL2RenderingContext==='undefined'||!(gl instanceof WebGL2RenderingContext)||!(gl.getExtension('EXT_color_buffer_float')||gl.getExtension('EXT_color_buffer_half_float')))return null
 const make=(o)=>new T.WebGLRenderTarget(8,8,o),depth=()=>{const d=new T.DepthTexture(8,8);d.type=T.UnsignedIntType;d.minFilter=d.magFilter=T.NearestFilter;return d}
 const main=make({type:T.HalfFloatType,samples:4,depthTexture:depth()}),side=make({type:T.HalfFloatType,samples:4}),shade=make({type:T.UnsignedByteType,depthBuffer:false})
 const flat=new T.OrthographicCamera(-1,1,1,-1,0,1),quad=new T.Mesh(new T.PlaneGeometry(2,2)),stage=new T.Scene();quad.frustumCulled=false;stage.add(quad)
 const vert='varying vec2 at;void main(){at=uv;gl_Position=vec4(position.xy,0.,1.);}'
 const lens={near:{value:.15},far:{value:1000},ray:{value:new T.Vector4()},size:{value:new T.Vector2()}}
 const eye=`uniform sampler2D deep;uniform float near,far;uniform vec4 ray;uniform vec2 size;varying vec2 at;
  float gap(vec2 p){float d=textureLod(deep,p,0.).x;return near*far/(far-d*(far-near));}
  vec3 spot(vec2 p,float z){return vec3((p*2.-1.)*ray.xy*z+ray.zw*z,z);}`
 const ao=new T.ShaderMaterial({uniforms:{...lens,deep:{value:main.depthTexture}},vertexShader:vert,depthTest:false,depthWrite:false,fragmentShader:eye+`
  void main(){
   float z=gap(at);if(z>120.){gl_FragColor=vec4(1.);return;}
   vec3 p=spot(at,z);vec2 e=1./size;
   float l=gap(at-vec2(e.x,0.)),rr=gap(at+vec2(e.x,0.)),d=gap(at-vec2(0.,e.y)),u=gap(at+vec2(0.,e.y));
   vec3 dx=abs(l-z)<abs(rr-z)?p-spot(at-vec2(e.x,0.),l):spot(at+vec2(e.x,0.),rr)-p,dy=abs(d-z)<abs(u-z)?p-spot(at-vec2(0.,e.y),d):spot(at+vec2(0.,e.y),u)-p;
   vec3 n=normalize(cross(dy,dx));if(dot(n,p)>0.)n=-n;
   float spin=fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))))*6.2832,sum=0.;
   float reach=clamp(1.15/(z*ray.y*2.),6.*e.y,.22);
   for(int i=0;i<9;i++){float k=(float(i)+.5)/9.,a=spin+float(i)*2.39996;vec2 q=at+vec2(cos(a),sin(a))*vec2(size.y/size.x,1.)*reach*k*k*1.0+vec2(cos(a),sin(a))*e*1.5;
    float qz=gap(q);vec3 v=spot(q,qz)-p;float len=length(v);sum+=max(0.,dot(n,v)/(len+.02)-.10)*smoothstep(2.6,.3,len);}
   float shade=1.-clamp(sum/9.*2.1,0.,1.);
   gl_FragColor=vec4(mix(shade,1.,smoothstep(55.,120.,z)),0.,0.,1.);
  }`})
 const end=new T.ShaderMaterial({uniforms:{...lens,deep:{value:main.depthTexture},picture:{value:null},shade:{value:shade.texture},half84:{value:new T.Vector2()},power:{value:1},crisp:{value:.0}},vertexShader:vert,depthTest:false,depthWrite:false,fragmentShader:eye+`
  uniform sampler2D picture,shade;uniform vec2 half84;uniform float power,crisp;
  void main(){
   vec3 c=max(texture2D(picture,at).rgb,0.);
   if(power>0.){
    float z=gap(at),w=0.,s=0.;vec2 e=1./half84,o=(floor(at*half84-.5)+.5)*e;
    for(int y=-1;y<=2;y++)for(int x=-1;x<=2;x++){vec2 q=o+vec2(x,y)*e;float k=max(0.,1.-abs(gap(q)-z)/(.05*z+.05))+.0001;w+=k;s+=k*texture2D(shade,q).r;}
    s=s/w;float l=dot(c,vec3(.3,.6,.1));s=mix(s,1.,smoothstep(1.2,3.5,l));c*=mix(vec3(1.),mix(vec3(s*s,s*s*1.02,s*s*1.06),vec3(1.),s*.0),power);}
   gl_FragColor=vec4(c,1.);
   #include <tonemapping_fragment>
   #include <colorspace_fragment>
  }`})
 const fit=(t,w,h)=>{if(t.width!==w||t.height!==h)t.setSize(w,h)}
 const view=(m,to)=>{quad.material=m;const auto=r.shadowMap.autoUpdate;r.shadowMap.autoUpdate=false;r.setRenderTarget(to);r.render(stage,flat);r.shadowMap.autoUpdate=auto}
 // w, h는 화면 점. 뒤쪽 거울처럼 작은 그림은 그늘 없이 그린다
 return (scene,cam,w,h,small)=>{
  const t=small?side:main,rich=!small&&pace77.level<2;fit(t,w,h)
  r.setRenderTarget(t);r.setClearColor(0,1);r.render(scene,cam)
  end.uniforms.picture.value=t.texture;end.uniforms.power.value=rich?1:0
  if(rich){const m=cam.projectionMatrix.elements,hw=Math.max(8,w>>1),hh=Math.max(8,h>>1);fit(shade,hw,hh);lens.near.value=cam.near;lens.far.value=cam.far;lens.ray.value.set(1/m[0],1/m[5],m[8]/m[0],m[9]/m[5]);lens.size.value.set(hw,hh);end.uniforms.half84.value.set(hw,hh);view(ao,shade)}
  view(end,null)
 }
})()
// 처음 몇 장은 그림이 정말 나왔는지 작은 그림으로 확인하고, 새까맣게 나오는 기기에서는 예전 방식으로 바꾼다
const proof84={left:post84?3:0,off:false,c:document.createElement('canvas')}
function draw84(scene,cam){
 if(!post84||proof84.off){r.render(scene,cam);solid77();return}
 post84(scene,cam,r.domElement.width,r.domElement.height)
 if(proof84.left<=0)return
 proof84.left--;proof84.c.width=proof84.c.height=8;const x=proof84.c.getContext('2d',{willReadFrequently:true});x.drawImage(r.domElement,0,0,8,8)
 let top=0;const px=x.getImageData(0,0,8,8).data;for(let i=0;i<px.length;i+=4)top=Math.max(top,px[i],px[i+1],px[i+2])
 if(top<3||r.getContext().getError?.()){proof84.off=true;r.setRenderTarget(null);r.render(scene,cam);solid77()}
}
