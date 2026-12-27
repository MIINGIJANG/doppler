// 벽: 물건 좌표로 재질 그림을 입힌다. 층 0 벽돌, 1 미장, 2 석재, 3 콘크리트. 비가 흐른 때와 바닥 때를 얹는다.
function stone77(layer,o={}){
 const m=new T.MeshLambertMaterial({color:o.color??0xffffff,vertexColors:true})
 m.onBeforeCompile=function(p,q){
  T.Material.prototype.onBeforeCompile.call(this,p,q);Object.assign(p.uniforms,{sky76,night75,wall77:u77.wall77,wallN77:u77.wallN77,layer77:{value:layer}})
  p.vertexShader='varying vec3 spot77,face77;\n'+p.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nspot77=position;face77=normal;')
  p.fragmentShader='precision highp sampler2DArray;varying vec3 spot77,face77;uniform vec3 sky76;uniform float layer77,night75;uniform sampler2DArray wall77,wallN77;\n'+p.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
   vec3 ax77=abs(face77);bool sx77=ax77.x>max(ax77.y,ax77.z),sy77=ax77.y>=max(ax77.x,ax77.z);
   vec2 uv77=(sx77?spot77.zy:sy77?spot77.xz:spot77.xy)/2.4;
   vec3 wallc77=texture(wall77,vec3(uv77,layer77)).rgb;
   float soot77=texture(wall77,vec3(uv77*vec2(.21,.045)+.37,3.)).g,patch77=texture(wall77,vec3(uv77*.11,1.)).g;
   diffuseColor.rgb*=wallc77*${o.lift||'1.55'}*mix(.66,1.10,smoothstep(.22,.62,soot77))*mix(.86,1.06,smoothstep(.45,.75,patch77))*mix(.62,1.,smoothstep(-.1,1.5,spot77.y));`)
  .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
   {vec2 b=texture(wallN77,vec3(uv77,layer77)).rg*2.-1.;float g=${o.bump||'.9'};vec3 a=sx77?vec3(0.,b.y,b.x):sy77?vec3(b.x,0.,b.y):vec3(b.x,b.y,0.);
    vec3 tn=normalize(face77+a*g)-normalize(face77);normal=normalize(normal+(viewMatrix*vec4(face77.x==0.&&false?tn:tn,0.)).xyz);}`)
  .replace('#include <lights_fragment_maps>',`#include <lights_fragment_maps>
   irradiance+=sky76*(.70+.45*inverseTransformDirection(normal,viewMatrix).y)+vec3(1.,.70,.42)*night75*(.95*smoothstep(8.5,1.,spot77.y)+.10);`)
 }
 m.customProgramCacheKey=()=>'stone77'+(o.key||'');return m
}
mats.set(white,line77(0xf4f7fa))
const brick77=stone77(0),plaster77=stone77(1),slate77=stone77(2),concrete77=stone77(3)
const walls77={brick:brick77,retail:brick77,terrace:plaster77,homes:plaster77,arcade:slate77,curtain:slate77,tower:slate77,fins:concrete77}
const clay77=[0xb0654a,0x9a4f3c,0xc08a62,0x8f6a58,0xb98a6a,0x84503f],mild77=[0xe2d6bf,0xc9bda6,0xeae6dc,0xb2b0a8,0xdcc096,0x9fb0b8,0xd8d2c6,0xc79f78]
const tone77=(name,k)=>{const a=walls77[name]===brick77?clay77:mild77;return a[Math.floor(k*a.length)%a.length]}
// 차선 도료: 노면 결이 비치고 바퀴가 지나는 곳부터 벗겨진다
function line77(color){
 const curb=color===0xe2e5e6,gutter=color===0x4a545f,m=new T.MeshStandardMaterial({color:curb?0xb9bab6:gutter?0x6d6f70:color===0xf0b02e?0xc98a18:0xcfcfc9,roughness:.6})
 m.onBeforeCompile=function(p,q){
  T.Material.prototype.onBeforeCompile.call(this,p,q);Object.assign(p.uniforms,{meters62:distance62,road77:u77.road77,lane77:u77.lane77});AT77(p)
  p.fragmentShader='varying vec3 at77;uniform float meters62;uniform sampler2D road77,lane77;\n'+p.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
   {vec2 q=vec2(at77.x,at77.z-meters62);float g=texture2D(road77,q/2.6).g,l=texture2D(lane77,vec2((q.x+16.25)/22.,q.y/88.)).b,w=texture2D(lane77,vec2((q.x+16.25)/7.3,q.y/9.1)).b;
    ${curb?'float j=smoothstep(.012,.0,abs(fract(q.y)-.5)-.488);diffuseColor.rgb*=(.80+.9*g)*(1.-.45*j)*(.82+.3*w);':gutter?'diffuseColor.rgb*=.7+1.6*g;':`
    float worn=w*1.1+l*.5-g*1.5;float e=max(fwidth(worn),.05);diffuseColor.rgb=mix(diffuseColor.rgb*mix(.95,.70,smoothstep(.40,.88,worn))*(.86+.45*g),vec3(.13)*(.6+1.6*g),smoothstep(.90-e,.90+e,worn));`}}`)
 }
 m.customProgramCacheKey=()=>'line77'+(curb?'c':gutter?'g':'l');return m
}
const trim77=stone77(1,{key:'trim',lift:'1.35',bump:'.35'})
// 나무 그늘: 잎 사이로 빛이 새는 얼룩
const ghostLeaf77=ghost75.clone(),dapple77=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking})
dapple77.onBeforeCompile=function(p,q){T.Material.prototype.onBeforeCompile.call(this,p,q)
 p.vertexShader='varying vec3 at77;\n'+p.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nat77=position;')
 p.fragmentShader='varying vec3 at77;\n'+p.fragmentShader.replace('void main() {','void main() {\n{vec3 q=at77*6.;float n=sin(q.x*1.7+sin(q.y*2.3)*1.4)*sin(q.y*1.9+sin(q.z*2.1)*1.3)*sin(q.z*1.6+q.x);if(n>.26)discard;}')}
dapple77.customProgramCacheKey=()=>'dapple77'
