// 아스팔트: 가까이는 골재, 넓게는 바퀴 길과 균열, 보수 자국. 비 오면 낮은 곳에 물이 고인다.
function road77(program,renderer){
 T.Material.prototype.onBeforeCompile.call(this,program,renderer);Object.assign(program.uniforms,{meters62:distance62,road77:u77.road77,roadN77:u77.roadN77,lane77:u77.lane77})
 share77(program);AT77(program)
 program.vertexShader='varying vec2 asphalt62;\n'+program.vertexShader.replace('world61=modelMatrix*world61;','world61=modelMatrix*world61; asphalt62=world61.xz;')
 program.fragmentShader='varying vec2 asphalt62;uniform float meters62;uniform sampler2D road77,roadN77,lane77;'+world77+'\n'+program.fragmentShader.replace('#include <opaque_fragment>',`
  // 밤에 젖은 노면: 거친 물막이라 멀리 비칠수록 넓게 흐려진다
  if(night76>.5&&tun76<.5){
   vec3 v=normalize(cameraPosition-at77),n=normalize(vec3(0.,1.,0.)+(texture2D(roadN77,q77/2.6).rgb*2.-1.).xzy*vec3(.34,0.,.34)*exp(-away77/9.)),rr=reflect(-v,n);rr.y=abs(rr.y);rr=normalize(rr);
   float s=rr.x<0.?-1.:1.,run=(-5.25+s*16.6-at77.x)/(abs(rr.x)<.015?.015*s:rr.x);
   vec3 glow=world77(at77,rr,clamp(log2(max(1.,run*.09/max(.12,abs(rr.x)))),2.8,6.));
   // 가로등 줄: 카메라에서 본 방위가 같은 등마다 세로로 길고 가장자리가 부드러운 빛기둥 하나
   vec2 to=at77.xz-cameraPosition.xz;float near80=length(to);to/=max(near80,.01);
   for(int k=0;k<2;k++){
    float side=k==0?-1.:1.,far80=(-5.25+side*10.4-cameraPosition.x)/(abs(to.x)<.004?.004*side:to.x);
    if(far80>near80&&far80<420.){
     float z=(fract((cameraPosition.z+to.y*far80-meters76)/16.+.5)-.5)*16.,wide=(.020+.012*(1.-pool77))*far80/max(.02,abs(to.x));
     float row=wide<5.?exp(-z*z/(wide*wide)):0.,mean=min(.24,wide*.05);row=mix(row,mean,smoothstep(2.6,5.,wide));
     float mid=far80*cameraPosition.y/(cameraPosition.y+6.2),fall=log(near80/max(mid,.1));
     glow+=vec3(1.7,1.18,.68)*row*exp(-fall*fall*(fall>0.?4.5:1.1))*exp(-far80*.009)*smoothstep(4.,16.,far80);}}
   float f=.03+.97*pow(1.-clamp(dot(v,n),0.,1.),4.);
   outgoingLight+=glow*(.050+f*.60)*(.72+.28*pool77)*(.55+.45*wet77);}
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
