// 반사: 실제 하늘 그림, 길가를 한 번 찍어 둔 띠, 노면을 반사 방향으로 찾아 돌려준다.
const skyAt77=`
 uniform sampler2D sky77;uniform float turn77,photo77,gain77;uniform vec3 top77,low77;
 vec3 skyAt77(vec3 d){
  vec3 g=mix(low77,top77,1.-exp(-max(d.y,0.)*3.6));if(photo77<.5)return g*gain77;
  return texture2D(sky77,vec2(atan(d.x,-d.z)/6.2831853+turn77,clamp(asin(clamp(d.y,-1.,1.))*57.29578/72.,.004,.996))).rgb*gain77;}`
const world77=`
 varying vec3 at77;uniform float meters76,night76,tun76,day76;uniform sampler2D strip77;uniform vec4 sun77;`+skyAt77+`
 vec3 world77(vec3 p,vec3 d,float lod){
  float s=d.x<0.?-1.:1.;
  if(tun76>.5){
   float x=-5.25+s*10.9,k=(x-p.x)/(abs(d.x)<.02?.02*s:d.x);vec3 q=p+d*k;
   float up=max(d.y,.03),kt=(7.1-p.y)/up;vec3 c=p+d*kt;c.z-=meters76;
   float row=exp(-pow((abs(c.x+5.25)-8.3)*.75,2.)),dash=smoothstep(.62,.30,abs(fract(c.z/8.)-.5)*2.-.12);
   float wall=step(q.y,3.7)*step(0.,q.y);
   return d.y<-.02?vec3(.05):vec3(.10,.096,.092)+vec3(.24,.23,.21)*wall+vec3(3.4,2.9,2.2)*row*dash*step(.03,d.y);
  }
  vec3 c=skyAt77(d);
  if(d.y<0.)c=mix(vec3(.150,.150,.155)*(.10+day76*1.1),c,smoothstep(-.10,.0,d.y));
  float x=-5.25+s*16.6,k=(x-p.x)/(abs(d.x)<.015?.015*s:d.x);vec3 q=p+d*k;
  if(k>0.&&q.y<31.5&&q.y>-.6){
   float z=(q.z-meters76)/352.;vec4 b=textureLod(strip77,vec2(fract(s>0.?z:-z),(clamp(q.y,.1,31.)/32.+(s>0.?1.:0.))*.5),lod+min(3.,k*.012));
   c=mix(c,b.rgb/max(b.a,.02),smoothstep(.0,.6,b.a)*exp(-k*.0045));
  }
  return c;
 }`
const share77=p=>Object.assign(p.uniforms,{meters76:street76.meters,night76:street76.night,tun76:street76.tun,day76:street76.day},Object.fromEntries(['sky77','strip77','turn77','photo77','top77','low77','gain77','sun77'].map(k=>[k,u77[k]])))
const AT77=p=>{p.vertexShader='varying vec3 at77;\n'+p.vertexShader.replace('world61=modelMatrix*world61;','world61=modelMatrix*world61;at77=world61.xyz;')}
// 투명한 겉칠: 비스듬할수록 거리가 또렷하게 비치고, 햇빛이 닿는 곳에만 해가 맺힌다
function coat77(mat,o){
 mat.onBeforeCompile=function(p,q){
  T.Material.prototype.onBeforeCompile.call(this,p,q);share77(p);AT77(p)
  p.fragmentShader=world77+'\n'+p.fragmentShader.replace('#include <opaque_fragment>',`
   {vec3 v=normalize(cameraPosition-at77),n=inverseTransformDirection(normalize(vNormal),viewMatrix);${o.bump||''}
    vec3 rr=reflect(-v,n);float f=${o.f0}+(1.-${o.f0})*pow(1.-clamp(dot(v,n),0.,1.),5.);
    vec3 e=world77(at77,rr,${o.lod||'1.2'});
    #if NUM_DIR_LIGHTS>0
     e+=directLight.color*(${o.glint||'26.'}*pow(max(dot(rr,sun77.xyz),0.),1400.)+.55*pow(max(dot(rr,sun77.xyz),0.),60.));
    #endif
    ${o.clear?`float a=${o.clear}+(1.-${o.clear})*f;outgoingLight=(outgoingLight*${o.clear}*(1.-f)+e*f)/a;diffuseColor.a=a;`:'outgoingLight=outgoingLight*(1.-f)+e*f;'}}
   #include <opaque_fragment>`)
  if(o.more)o.more(p)
 }
 mat.customProgramCacheKey=()=>'coat77'+o.key;return mat
}
