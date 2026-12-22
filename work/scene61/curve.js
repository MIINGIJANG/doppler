// Render the road in local tangent coordinates. Deform instanced and ordinary meshes together.
const long61=new T.BoxGeometry(1,1,1,1,1,128),deck61=new T.BoxGeometry(1,1,1,96,1,1)
const curve61={value:new T.Vector4()}
const original61=T.Material.prototype.onBeforeCompile
T.Material.prototype.onBeforeCompile=function(program,renderer){
 original61.call(this,program,renderer)
 if(!program.vertexShader.includes('#include <project_vertex>'))return
 program.uniforms.road61=curve61
 program.vertexShader='uniform vec4 road61;\n'+program.vertexShader.replace('#include <project_vertex>',`
 vec4 world61=vec4(transformed,1.);
 #ifdef USE_INSTANCING
 world61=instanceMatrix*world61;
 #endif
 world61=modelMatrix*world61;
 float d61=max(0.,-world61.z-10.);
 float ramp61=clamp((abs(world61.x+5.25)-24.)/145.,0.,1.);
 if(road61.z>.5&&abs(world61.z+road61.w)<7.&&world61.y>4.5&&abs(world61.x+5.25)>24.){
  world61.y-=4.3*smoothstep(0.,1.,ramp61);
 }
 world61.xy+=road61.xy*d61*d61/(1.+d61/150.);
 vec4 mvPosition=viewMatrix*world61;
 gl_Position=projectionMatrix*mvPosition;
 `)
}
