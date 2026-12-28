// LEVEL 3 · 재질
// 아스팔트는 굵은 골재와 검은 타르가 보이는 짙은 노면으로, 차선은 두께가 있는 도료로, 보도는 돌마다 다른 색으로.
// 차 도장은 은은한 펄과 투명한 겉칠, 잎은 햇빛에 반들거리는 겉면, 벽은 줄눈과 요철이 드러난다.
{
 const only=level102.tool.only,put=(p,at,code)=>{const s=p.fragmentShader,n=s.split(at).length-1;if(n!==1)throw Error('LEVEL 3: '+at+' '+n);p.fragmentShader=s.replace(at,()=>code+'\n'+at)}
 const NOISE=`float h5(vec2 p){p=fract(p*vec2(.1031,.1130));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.y*31.);}
  vec2 h52(vec2 p){return vec2(h5(p),h5(p+17.7));}
  // 거북등처럼 갈라진 금: 이웃한 두 칸의 경계까지 거리
  float web5(vec2 p){vec2 c=floor(p),f=fract(p),m=vec2(0.);float a=9.,e=9.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y),d=g+h52(c+g)*.9-f;float k=dot(d,d);if(k<a){a=k;m=d;}}
   for(int y=-2;y<=2;y++)for(int x=-2;x<=2;x++){vec2 g=vec2(x,y),d=g+h52(c+g)*.9-f-m;float k=dot(d,d);if(k>.0004)e=min(e,dot(m+d*.5,d/sqrt(k)));}return e;}
 `
 const road=p=>{
  p.fragmentShader=NOISE+p.fragmentShader
  put(p,'#include <metalnessmap_fragment>',`
   float grit5=0.,crack5=0.,gleam5=0.;
   if(lv102>2.5){
    float near5=1.-smoothstep(9.,34.,away77),dry5=1.-wet77;
    vec3 s5=texture2D(road77,q77/.83).rgb,t5=texture2D(road77,mat2(.6,.8,-.8,.6)*q77/2.05).rgb;
    float stone5=smoothstep(.34,.62,s5.g*.62+t5.g*.46),tone5=h5(floor(q77*41.));
    // 골재는 저마다 밝기가 다르고, 사이는 검은 타르로 메워져 있다
    vec3 mean5=diffuseColor.rgb;diffuseColor.rgb*=mix(1.,mix(.52,1.50+.55*tone5,stone5),near5*.85);diffuseColor.rgb*=mix(vec3(.485,.54,.62),vec3(.84,.86,.90),night76);
    // 넓게 보면 바퀴 자국은 닳아 밝고 매끈하며, 이어 깐 줄마다 조금씩 다르다
    float wide5=texture2D(lane77,q77/vec2(31.,97.)+.37).b,u5=q77.x-floor(q77.x/3.5+.5)*3.5,track5=exp(-pow((abs(u5)-.80)/.30,2.));
    diffuseColor.rgb*=mix(.86,1.14,wide5)*(1.+.16*track5*dry5);
    // 거북등 금: 오래된 자리에만 모여 있다
    float old5=smoothstep(.60,.65,textureLod(lane77,q77/vec2(19.,41.)+vec2(.13,.71),6.).b);
    if(old5>.01&&away77<46.){vec2 c5=q77*1.9+.13*vec2(sin(q77.y*7.1+q77.x),sin(q77.x*6.3))+.05*vec2(sin(q77.y*23.),sin(q77.x*19.));float k=web5(c5),e=max(fwidth(c5.y),.004);crack5=old5*(1.-smoothstep(.006,.012+e*1.3,k))*min(1.,.016/e+.25)*(1.-smoothstep(20.,46.,away77));}
    // 길게 이어진 금과 가로 금: 스물세 걸음마다 자리와 굽이가 다르고, 없는 구간이 더 많다
    if(away77<60.){float id=floor(q77.y/23.),y=q77.y,h=h5(vec2(id,3.)),h2=h5(vec2(id,11.)),h3=h5(vec2(id,29.)),fy=fract(q77.y/23.);
     float x0=-5.25+(floor(h*6.)-2.5)*3.5+(h2-.5)*2.2+.24*sin(y*.41+h*9.)+.09*sin(y*1.27+h2*20.)+.035*sin(y*4.3+h*7.)+.013*sin(y*13.7),e=max(fwidth(q77.x),.0025);
     float a=(1.-smoothstep(.004,.009+e,abs(q77.x-x0)))*min(1.,.012/e)*step(.62,h3)*smoothstep(.05,.18,fy)*smoothstep(.98,.70+.2*h,fy);
     float y0=(id+.2+.6*h2)*23.+.10*sin(q77.x*1.1+h*9.)+.04*sin(q77.x*3.7+h2*5.)+.016*sin(q77.x*11.3),g=max(fwidth(q77.y),.0025);
     float b=(1.-smoothstep(.004,.009+g,abs(y-y0)))*min(1.,.012/g)*step(h3,.30)*step(abs(q77.x+5.25-(floor(h*3.)-1.)*7.),3.4);
     crack5=max(crack5*.75,.8*max(a,b));}
    diffuseColor.rgb*=1.-.62*crack5;grit5=near5*(1.-.9*pool77);
    gleam5=track5*dry5;roughnessFactor=mix(roughnessFactor,mix(.82,.66,track5)-.10*stone5*near5,dry5);roughnessFactor=min(1.,roughnessFactor+.2*crack5);
   }`)
  put(p,'#include <clearcoat_normal_fragment_begin>',`
   if(grit5>.01){vec2 g=(texture2D(roadN77,q77/.83).rg*2.-1.)*1.5*exp(-away77/9.)+(texture2D(roadN77,q77/2.05).rg*2.-1.)*.9*exp(-away77/18.);normal=normalize(normal+mat3(viewMatrix)*vec3(g.x,0.,g.y)*grit5);}`)
  // 햇빛에 반짝이는 돌 알갱이. 그늘에서는 빛나지 않는다
  put(p,'#include <opaque_fragment>',`
   #if NUM_DIR_LIGHTS>0
   if(grit5>.01){vec2 c=floor(q77*150.);float h=h5(c);if(h>.990){vec3 v=normalize(cameraPosition-at77),n=normalize(vec3(h5(c+3.)-.5,1.05,h5(c+7.)-.5));float g=pow(max(dot(reflect(-v,n),sun77.xyz),0.),60.);outgoingLight+=directLight.color*g*.42*grit5*(1.-smoothstep(5.,17.,away77))*(1.-wet77);}}
   #endif`)
 }
 for(const m of [duskRoad,wet61])only(m,{},road,'road5')
 // 차선: 도료가 노면보다 살짝 높아 가장자리에 얇은 그늘이 지고, 골재가 비쳐 우둘투둘하다. 유리 알갱이가 섞여 조금 밝게 빛난다
 const line=p=>put(p,'#include <roughnessmap_fragment>',`if(lv102>2.5){float g=texture2D(road77,vec2(at77.x,at77.z-meters62)/.83).g;diffuseColor.rgb*=mix(.78,1.16,smoothstep(.22,.60,g));}`)
 for(const [b] of lineMat75)only(b.material,{},line)
 // 보도: 판석마다 색과 매끈함이 다르고 줄눈이 깊다
 const walk=p=>{p.fragmentShader=NOISE+p.fragmentShader;put(p,'#include <lights_lambert_fragment>',`
   if(lv102>2.5){vec3 b=diffuseColor.rgb;float l=dot(b,vec3(.3,.6,.1));vec2 c=floor(vec2(at77.x,at77.z-meters76)/vec2(.6,.3));float a=h5(c),d=texture2D(lane77,vec2(at77.x,at77.z-meters76)/vec2(5.1,7.7)).b;
    diffuseColor.rgb=mix(vec3(l),b,1.15)*mix(.70,.98,a)*mix(.62,1.02,smoothstep(.25,.75,d))*.80;}`)}
 for(const m of [paving75,walk97])only(m,{},walk,'walk5')
 // 벽: 요철의 밝고 어두움을 키우고, 창 아래로 흐른 빗물 자국과 옥상 턱의 때를 짙게
 for(const [m,k] of [[brick77,1.25],[plaster77,1.1],[slate77,1.15],[concrete77,1.2]])only(m,{},p=>put(p,'#include <lights_lambert_fragment>',`
   if(lv102>2.5){float w=dot(wallc77,vec3(.33)),run=texture(wall77,vec3(uv77.x*.62,uv77.y*.045+.2,3.)).g;diffuseColor.rgb*=mix(1.,clamp(w/.55,.45,1.5),.62*${k.toFixed(2)})*mix(.74,1.04,smoothstep(.28,.60,run));}`))
 // 잎: 겉면의 왁스가 햇빛과 하늘을 반사한다. 해를 등지면 속이 비쳐 노랗게 밝다
 const leafy=p=>put(p,'#include <opaque_fragment>',`
   #if NUM_DIR_LIGHTS>0
   if(lv102>2.5){vec3 v=normalize(cameraPosition-at76),n=inverseTransformDirection(normalize(vNormal),viewMatrix);n=normalize(n+.55*(vec3(fract(leaf.r*37.),fract(leaf.g*53.),fract(leaf.b*71.))-.5));if(dot(n,v)<0.)n=-n;
    float g=pow(max(dot(normalize(v+sun76.xyz),n),0.),26.),f=.04+.5*pow(1.-max(dot(n,v),0.),5.);
    outgoingLight*=mix(.74,1.12,smoothstep(.12,.50,leaf.g));outgoingLight+=directLight.color*g*.026*shade77+sky76*f*.055*shade77;
    float back=pow(max(dot(-v,sun76.xyz),0.),2.);outgoingLight+=diffuseColor.rgb*directLight.color*vec3(1.05,1.,.30)*back*.22*shade77;}
   #endif`)
 only(leaf75,{},leafy);only(needle79,{},leafy)
 // 차 도장: 알갱이 하나하나가 반짝이는 펄. 정면은 밝고 옆으로 돌아갈수록 짙어지며, 겉칠은 아주 살짝 울렁인다
 const paint=p=>{p.fragmentShader=NOISE+p.fragmentShader
  // 겉칠에 비치는 그림은 원래 식을 그대로 쓰되, 바탕색을 먼저 깊게 만든다
  const s=p.fragmentShader,a='vec3 rr=reflect(-v,n);float f=';if(s.split(a).length!==2)throw Error('LEVEL 3: paint')
  p.fragmentShader=s.replace(a,`if(lv102>2.5){n=normalize(n+.0045*vec3(sin(low79.z*61.+low79.y*37.),sin(low79.x*53.+low79.z*29.),sin(low79.y*71.+low79.x*41.)));
     float nv=clamp(dot(v,n),0.,1.);float flop=mix(.66,1.16,pow(nv,1.3));outgoingLight*=flop;
     #if NUM_DIR_LIGHTS>0
      float far5=length(cameraPosition-at77),cell=exp2(floor(log2(max(far5,1.)*.55)))*.0026;vec3 c5=floor(low79/cell);float h=h5(c5.xy+c5.z*7.3);
      if(h>.80&&far5<26.){vec3 m=normalize(n+.62*(vec3(h5(c5.yz+1.),h5(c5.zx+2.),h5(c5.xy+3.))-.5));outgoingLight+=directLight.color*(.4+diffuseColor.rgb)*pow(max(dot(reflect(-v,m),sun77.xyz),0.),40.)*.055*(1.-far5/26.);}
     #endif
     }
    `+a)}
 const done=new Set()
 const paints=()=>{for(const m of finishes.values())if(!done.has(m)){done.add(m);only(m,{},paint,'paint5')}}
 paints()
 level102.add(3,{frame(){
  paints()
  const n=crossingPavement.userData.night;if(n&&!done.has(n)){done.add(n);only(n,{},road,'road5')}
 }})
}
