// 아스팔트: 가까이는 골재, 넓게는 바퀴 길과 균열, 보수 자국. 비 오면 낮은 곳에 물이 고인다.
function road77(program,renderer){
 T.Material.prototype.onBeforeCompile.call(this,program,renderer);Object.assign(program.uniforms,{meters62:distance62,road77:u77.road77,roadN77:u77.roadN77,lane77:u77.lane77})
 share77(program);AT77(program)
 program.vertexShader='varying vec2 asphalt62;\n'+program.vertexShader.replace('world61=modelMatrix*world61;','world61=modelMatrix*world61; asphalt62=world61.xz;')
 program.fragmentShader='varying vec2 asphalt62;uniform float meters62;uniform sampler2D road77,roadN77,lane77;'+world77+'\n'+program.fragmentShader.replace('#include <opaque_fragment>',`
  // 밤에 젖은 노면: 가게와 가로등 빛이 길게 비친다
  if(night76>.5&&tun76<.5){vec3 v=normalize(cameraPosition-at77),n=normalize(vec3(0.,1.,0.)+(texture2D(roadN77,q77/2.6).rgb*2.-1.).xzy*vec3(.5,0.,.5)*exp(-away77/9.)),rr=reflect(-v,n);rr.y=abs(rr.y);float f=.03+.97*pow(1.-clamp(dot(v,n),0.,1.),4.);rr=normalize(rr);vec3 glow=world77(at77,rr,2.6);
   // 가로등은 거친 물막 위에서 세로로 길게 번진다
   {float s=rr.x<0.?-1.:1.,k=(-5.25+s*10.4-at77.x)/(abs(rr.x)<.02?.02*s:rr.x);vec3 q=at77+rr*k;float z=(fract((q.z-meters76)/16.+.5)-.5)*16.;if(k>0.)glow+=vec3(2.3,1.6,.92)*exp(-z*z*1.5)*exp(-abs(q.y-6.2)*.42);}
   outgoingLight+=glow*f*(.35+.65*pool77)*(.45+.55*wet77);}
  #include <opaque_fragment>`).replace('#include <roughnessmap_fragment>',`
  #include <roughnessmap_fragment>
  vec2 q77=vec2(asphalt62.x,asphalt62.y-meters62);float away77=length(cameraPosition-vec3(asphalt62.x,0.,asphalt62.y)),wet77=smoothstep(.60,.30,roughness);
  vec3 a77=texture2D(road77,q77/2.6).rgb,b77=texture2D(road77,mat2(.8,.6,-.6,.8)*q77/8.7).rgb,l77=texture2D(lane77,vec2((q77.x+16.25)/22.,q77.y/88.)).rgb;
  vec3 c77=mix(a77,b77,.18+.45*smoothstep(7.,34.,away77));
  float tone77=mix(1.,l77.r*l77.r*4.,.42);
  diffuseColor.rgb*=c77*1.02*tone77*mix(.74,1.,smoothstep(.0,.55,l77.g));
  float pool77=wet77*smoothstep(.40,.60,l77.b+.12*(texture2D(lane77,q77/vec2(31.,47.)).r-.5));
  diffuseColor.rgb*=1.-.45*wet77-.12*pool77;
  roughnessFactor=mix(.83+.10*(l77.b-.5)+.06*(1.-l77.g),mix(.36,.07,pool77),wet77);
  roughnessFactor*=mix(1.,.80,smoothstep(14.,80.,away77));
 `).replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
  {vec2 g=texture2D(roadN77,q77/2.6).rg*2.-1.;float k=1.15*exp(-away77/16.)*(1.-.92*pool77);normal=normalize((viewMatrix*vec4(normalize(vec3(g.x*k,1.,g.y*k)),0.)).xyz);}`)
}
