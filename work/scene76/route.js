const routeMat76=new T.MeshBasicMaterial({vertexColors:true,transparent:true,depthWrite:false,side:T.DoubleSide})
routeMat76.onBeforeCompile=function(p,q){
 T.Material.prototype.onBeforeCompile.call(this,p,q);p.uniforms.meters76=street76.meters;p.uniforms.night76=street76.night
 p.vertexShader='varying vec3 way76;\n'+p.vertexShader.replace('world61=modelMatrix*world61;','world61=modelMatrix*world61;way76=world61.xyz;')
 p.fragmentShader='varying vec3 way76;uniform float meters76,night76;\n'+p.fragmentShader.replace('#include <opaque_fragment>',`
  float x76=abs(way76.x),edge76=smoothstep(.62,1.0,x76/1.12),away76=-way76.z;
  float v76=fract((away76+meters76*.45)/7.+x76*.16),arrow76=smoothstep(.0,.06,v76)*smoothstep(.20,.12,v76)*smoothstep(1.02,.80,x76/1.12);
  float fade76=smoothstep(66.,26.,away76)*smoothstep(1.6,4.4,away76);
  outgoingLight=mix(vec3(.02,.20,.80),vec3(.16,.52,1.),edge76)+vec3(.20,.42,.62)*arrow76;
  diffuseColor.a=fade76*(.40+.42*edge76+.40*arrow76)*mix(1.,.82,night76);
  #include <opaque_fragment>`)
}
routeMat76.customProgramCacheKey=()=>'route76'
const ribbon=new T.Mesh(ribbonGeo,routeMat76)