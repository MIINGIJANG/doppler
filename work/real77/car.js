// 아래쪽에 앉은 길먼지. 차 높이 0.9m 아래로 갈수록 짙고 겉칠의 반짝임도 죽인다
const dust79=p=>{p.uniforms.wall77=u77.wall77;p.vertexShader='varying vec3 low79;\n'+p.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nlow79=position;');p.fragmentShader='precision highp sampler2DArray;varying vec3 low79;uniform sampler2DArray wall77;\n'+p.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\nfloat dust79=smoothstep(.95,.25,low79.y)*smoothstep(.25,.62,texture(wall77,vec3(low79.zy*vec2(.31,.13)+.2,3.)).g);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.20,.185,.165),dust79*.42);')}
// 도장: 금속 가루가 든 바탕 + 투명한 겉칠. 흰색과 붉은색은 솔리드에 가깝게 둔다
function paint77(color){
 const c=new T.Color(color),h={};c.getHSL(h);const solid=h.l>.85||h.s>.5
 const m=new T.MeshStandardMaterial({color,roughness:.55,metalness:0,vertexColors:true,envMapIntensity:1})
 return coat77(m,{key:solid?'solid':'metal',f0:'.085',lod:'.6',flake:solid?'':'.62',lit:1,more:dust79})
}
const clear77=coat77(new T.MeshStandardMaterial({color:0x0a1012,roughness:.2,envMapIntensity:.3,vertexColors:true,transparent:true,opacity:1}),{key:'clear',f0:'.06',lod:'.4',clear:'.40'})
coat77(Object.assign(visualMats.glass,{envMapIntensity:.3}),{key:'glass',f0:'.07',lod:'.4'})
const cabin77=new T.MeshStandardMaterial({color:0xb8b2aa,roughness:.8,vertexColors:true,envMapIntensity:.55})
// 글자와 플라스틱은 번들거리면 햇빛에 색이 날아간다
Object.assign(visualMats.detail,{roughness:.78,envMapIntensity:.8})
// 회색은 알루미늄과 크롬, 검은색은 고무와 거친 플라스틱, 나머지는 도장으로 본다
visualMats.detail.onBeforeCompile=function(p,q){T.Material.prototype.onBeforeCompile.call(this,p,q);dust79(p);p.fragmentShader=p.fragmentShader.replace('#include <metalnessmap_fragment>',`#include <metalnessmap_fragment>
 {float hi=max(vColor.r,max(vColor.g,vColor.b)),lo=min(vColor.r,min(vColor.g,vColor.b)),grey=1.-smoothstep(.10,.24,(hi-lo)/max(hi,.02)),alloy=grey*smoothstep(.10,.20,hi)*(1.-smoothstep(.56,.70,hi)),rubber=1.-smoothstep(.03,.09,hi);
  metalnessFactor=.86*alloy;roughnessFactor=mix(mix(.52,.92,rubber),.36+.22*fract(sin(floor(low79.y*140.)*12.9)*437.),alloy);diffuseColor.rgb*=mix(1.,1.45,alloy);}`)}
visualMats.detail.customProgramCacheKey=()=>'detail79'
// 휠: 밝은 부분은 깎은 합금, 어두운 부분은 고무
const wheel77=new T.MeshStandardMaterial({vertexColors:true,roughness:.8,metalness:0,envMapIntensity:1.1})
wheel77.onBeforeCompile=function(p,q){T.Material.prototype.onBeforeCompile.call(this,p,q);p.fragmentShader=p.fragmentShader.replace('#include <metalnessmap_fragment>','#include <metalnessmap_fragment>\nfloat alloy77=smoothstep(.10,.26,vColor.g);metalnessFactor=.92*alloy77;roughnessFactor=mix(.86,.27,alloy77);diffuseColor.rgb*=mix(.75,.82,alloy77);')}
wheel77.customProgramCacheKey=()=>'wheel77'
