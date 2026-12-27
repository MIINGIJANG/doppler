// 구조물 재질: 터널 벽과 천장, 고가도로, 방음벽 받침에 콘크리트 결과 물때, 거푸집 이음, 타일을 입힌다.
// 무늬는 8m마다 되풀이되어 터널이 흐를 때 끊기지 않는다.
const GRIT78=`precision highp sampler2DArray;uniform sampler2DArray wall77;
 vec3 concrete78(vec2 uv,float h){
  vec3 c=texture(wall77,vec3(uv/2.6667,3.)).rgb;float g=texture(wall77,vec3(uv.x*.125,uv.y*.021+.3,3.),2.2).g,p=texture(wall77,vec3(uv*.125+.41,1.)).g;
  float drip=smoothstep(.34,.60,g),patchy=smoothstep(.42,.72,p);
  return c*1.75*mix(mix(.52,.86,smoothstep(3.8,4.8,h)*step(h,8.4)),1.06,drip)*mix(.84,1.08,patchy)*mix(.55,1.,smoothstep(-.1,1.3,h));}
 float seam78(float x,float w){float a=fwidth(x),d=abs(fract(x+.5)-.5);return (1.-smoothstep(w,w+a*1.5,d))*clamp(w*4./max(a,.0001),0.,1.);}
`
const gritty78=new Map()
function grit78(color,o={}){
 const key=color+(o.tile?'t':'');if(gritty78.has(key))return gritty78.get(key)
 const m=new T.MeshStandardMaterial({color,roughness:o.tile?.34:.86,envMapIntensity:o.tile?1:.6})
 m.onBeforeCompile=function(p,q){
  T.Material.prototype.onBeforeCompile.call(this,p,q);share77(p);p.uniforms.wall77=u77.wall77;AT77(p)
  p.vertexShader='varying vec3 raw78,out78;\n'+p.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nraw78=mat3(modelMatrix)*position+vec3(0.,modelMatrix[3].y,0.);out78=normal;')
  p.fragmentShader='varying vec3 raw78,out78;'+GRIT78+world77+'\n'+p.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
   vec3 ax78=abs(out78);vec2 uv78=ax78.x>max(ax78.y,ax78.z)?raw78.zy:ax78.y>ax78.z?raw78.xz:raw78.xy;
   ${o.tile?`
   vec2 cell78=uv78/vec2(.5,.25);float joint78=max(seam78(cell78.x,.012),seam78(cell78.y,.024));vec2 id78=floor(cell78);id78.x=mod(id78.x,16.);
   float tone78=fract(sin(dot(id78,vec2(12.9,78.2)))*437.5),grime78=smoothstep(.62,.30,texture(wall77,vec3(uv78.x*.125,uv78.y*.03+.2,3.)).g);
   diffuseColor.rgb*=mix(1.,.55,joint78)*(.90+.14*tone78)*mix(1.,.62,grime78*.8)*mix(.50,1.,smoothstep(.7,1.9,raw78.y));`
   :`diffuseColor.rgb*=concrete78(uv78,raw78.y)*(1.-.45*seam78(uv78.x/4.,.004));`}`)
  if(o.tile)p.fragmentShader=p.fragmentShader.replace('#include <opaque_fragment>',`{vec3 v=normalize(cameraPosition-at77),n=inverseTransformDirection(normalize(vNormal),viewMatrix);n=normalize(n+vec3(0.,tone78-.5,fract(tone78*7.)-.5)*.02);float f=.05+.95*pow(1.-clamp(dot(v,n),0.,1.),5.);outgoingLight+=world77(at77,reflect(-v,n),1.)*f*(1.-joint78)*(1.-.6*grime78);}
   #include <opaque_fragment>`)
 }
 m.customProgramCacheKey=()=>'grit78'+(o.tile?'t':'');gritty78.set(key,m);return m
}
