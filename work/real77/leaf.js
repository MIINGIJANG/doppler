leaf75.onBeforeCompile=function(p,q){
 T.Material.prototype.onBeforeCompile.call(this,p,q);p.uniforms.leafMap75={value:maps77.leaf}
 p.uniforms.time76=time76;p.uniforms.sun76=sun76;p.uniforms.night75=night75;p.vertexShader='varying float hue75;varying vec3 at76;uniform float time76;\n'+p.vertexShader.replace('world61=modelMatrix*world61;','world61=modelMatrix*world61;at76=world61.xyz;').replace('#include <begin_vertex>',`#include <begin_vertex>
  hue75=0.;
  {float s76=transformed.y*.35;transformed.x+=.028*s76*sin(time76*1.7+position.x*2.1+position.z*1.3);transformed.z+=.024*s76*cos(time76*1.3+position.y*1.9);}
  #ifdef USE_INSTANCING
  hue75=fract(sin(dot(floor(instanceMatrix[3].xz*vec2(1.,.125)+instanceMatrix[0].xz*9.),vec2(12.9,78.2)))*437.5);
  #endif`)
 p.fragmentShader='varying float hue75;varying vec3 at76;uniform vec4 sun76;uniform float night75;uniform sampler2D leafMap75;\n'+p.fragmentShader.replace('#include <emissivemap_fragment>','{vec3 e76=normalize(at76-cameraPosition);totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.1,1.1,.40)*mix(1.,.62,step(.8,sun76.w))*sun76.w*shade77*(.17+.40*pow(max(dot(e76,sun76.xyz),0.),3.));totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.,.74,.42)*night75*.55*smoothstep(7.5,3.,at76.y);}').replace('#include <color_fragment>',`
  vec4 leaf=texture2D(leafMap75,vColor.rg,-.9);
  // 멀어질수록 축소된 그림에서 잎이 사라지지 않게 문턱을 낮춘다
  float d77=length(at76-cameraPosition),edge75=max(fwidth(leaf.a),.0001),cut77=mix(.42,.40,smoothstep(12.,70.,d77)),cover75=clamp((leaf.a-cut77)/edge75+.5,0.,1.);
  if(cover75<.03)discard;
  float shade77=vColor.b*vColor.b*1.05+.24;
  vec3 tint77=mix(vec3(.80,.86,.74),vec3(1.05,.98,.80),hue75);
  diffuseColor.rgb=leaf.rgb*leaf.rgb*tint77*1.62*shade77*(.72+.5*fract(vColor.b*37.))*mix(vec3(1.),vec3(1.22,1.05,.62),step(.72,fract(vColor.b*91.)))+leaf.rgb*.10*shade77;diffuseColor.rgb*=mix(.45,1.35,smoothstep(.16,.52,leaf.g));diffuseColor.a=cover75;
 `).replace('#include <normal_fragment_begin>',`#include <normal_fragment_begin>
  normal=normalize(vNormal);
 `)
}
