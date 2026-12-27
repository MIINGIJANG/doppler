const sky76={value:new T.Color(1,1,1)}
function matte76(o){
 const m=new T.MeshLambertMaterial(o)
 m.onBeforeCompile=function(p,q){
  T.Material.prototype.onBeforeCompile.call(this,p,q);p.uniforms.sky76=sky76
  p.fragmentShader='uniform vec3 sky76;\n'+p.fragmentShader.replace('#include <lights_fragment_maps>',`#include <lights_fragment_maps>
   irradiance+=sky76*(.72+.42*inverseTransformDirection(normal,viewMatrix).y);`)
 }
 m.customProgramCacheKey=()=>'matte76';return m
}
