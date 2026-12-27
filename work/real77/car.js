// 도장: 금속 가루가 든 바탕 + 투명한 겉칠. 흰색과 붉은색은 솔리드에 가깝게 둔다
function paint77(color){
 const c=new T.Color(color),h={};c.getHSL(h);const solid=h.l>.85||h.s>.5
 const m=new T.MeshStandardMaterial({color,roughness:solid?.55:.40,metalness:solid?0:.55,vertexColors:true,envMapIntensity:1})
 return coat77(m,{key:solid?'solid':'metal',f0:solid?'.05':'.15',lod:solid?'1.0':'1.6'})
}
const clear77=coat77(new T.MeshStandardMaterial({color:0x0a1012,roughness:.2,envMapIntensity:.3,vertexColors:true,transparent:true,opacity:1}),{key:'clear',f0:'.06',lod:'.4',clear:'.40'})
coat77(Object.assign(visualMats.glass,{envMapIntensity:.3}),{key:'glass',f0:'.07',lod:'.4'})
const cabin77=new T.MeshStandardMaterial({color:0xb8b2aa,roughness:.8,vertexColors:true,envMapIntensity:.55})
// 글자와 플라스틱은 번들거리면 햇빛에 색이 날아간다
Object.assign(visualMats.detail,{roughness:.78,envMapIntensity:.7})
// 휠: 밝은 부분은 깎은 합금, 어두운 부분은 고무
const wheel77=new T.MeshStandardMaterial({vertexColors:true,roughness:.8,metalness:0,envMapIntensity:1.1})
wheel77.onBeforeCompile=function(p,q){T.Material.prototype.onBeforeCompile.call(this,p,q);p.fragmentShader=p.fragmentShader.replace('#include <metalnessmap_fragment>','#include <metalnessmap_fragment>\nfloat alloy77=smoothstep(.10,.26,vColor.g);metalnessFactor=.92*alloy77;roughnessFactor=mix(.86,.27,alloy77);diffuseColor.rgb*=mix(.75,.82,alloy77);')}
wheel77.customProgramCacheKey=()=>'wheel77'
