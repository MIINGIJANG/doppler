// LEVEL 4 · 반사
// 도로가 거울처럼 앞차와 등불, 나무를 비춘다. 마른 길에서는 멀리 비스듬히 볼 때만 은은하게, 비 오는 길에서는 또렷하게.
// 맑은 날에도 길에는 물 뿌린 자국이 군데군데 남아 하늘과 거리를 비춘다(대구 큰길의 물 뿌리는 장치를 본떴다). 비가 오면 웅덩이에 동그란 물결이 인다.
// 차 도장과 유리에는 옆 차와 차선, 하늘이 흐르고, 건물 창에는 하늘과 맞은편 거리가 더 밝게 비친다.
{
 const only=level102.tool.only,near={value:Array.from({length:10},()=>new T.Vector4())},body={value:Array.from({length:10},()=>new T.Vector4())},tone={value:Array.from({length:10},()=>new T.Vector3())},count={value:0},base={value:new T.Vector4()}
 // 차에 비치는 것: 원래의 하늘과 길가에, 달려가는 차선과 옆 차를 더한다
 const mirror=`uniform vec4 near6[10],body6[10],base6;uniform vec3 tone6[10];uniform int count6;
  vec3 world6(vec3 p,vec3 d,float lod){
   vec3 c=world77(p,d,lod);if(lv102<3.5)return c;
   float hit=1e3;
   if(d.y<-.012){float k=p.y/-d.y;vec2 q=p.xz+d.xz*k;if(k<60.){
     float x=abs(q.x+5.25),z=q.y-meters76,soft=.03+k*.05,dash=step(fract(z/8.+.27),.46),line=0.;
     for(int i=1;i<3;i++)line=max(line,(1.-smoothstep(.07,.07+soft,abs(x-3.5*float(i))))*dash);line=max(line,1.-smoothstep(.07,.07+soft,abs(x-10.5)));
     float yellow=1.-smoothstep(.14,.14+soft,x);
     c=mix(c,mix(c,vec3(.75,.75,.72)*base6.x,.8),line*exp(-k*.05));c=mix(c,vec3(.70,.42,.08)*base6.x,yellow*exp(-k*.05)*.8);}hit=k;}
   for(int i=0;i<10;i++){if(i>=count6)break;vec4 a=near6[i],b=body6[i];vec2 o=p.xz-a.xy;if(dot(o,o)<b.y*b.y*.72)continue;
    vec3 e=vec3(o.x*a.z+o.y*a.w,p.y-b.z*.52,o.y*a.z-o.x*a.w),f=vec3(d.x*a.z+d.z*a.w,d.y,d.z*a.z-d.x*a.w),h=vec3(b.x,b.z*.46,b.y),g=1./(f+vec3(1e-5)),n=-e*g,m=abs(g)*h,t0=n-m,t1=n+m;
    float s=max(max(t0.x,t0.y),t0.z),l=min(min(t1.x,t1.y),t1.z);if(s>l||l<0.||s>hit||s<.2)continue;hit=s;
    vec3 q=e+f*s;float y=q.y/h.y,win=smoothstep(.10,.22,y)*smoothstep(.98,.80,y)*smoothstep(1.02,.72,abs(q.z)/h.z),front=step(.985*h.z,abs(q.z));
    vec3 k=tone6[i]*(base6.y+base6.x*.55*max(0.,y))*mix(.55,1.,smoothstep(-1.,-.2,y));k=mix(k,vec3(.02)+skyAt77(normalize(vec3(f.x,.5,f.z)))*.30,win);
    k+=front*base6.z*(q.z<0.?vec3(3.,3.,2.8):vec3(2.4,.12,.10))*smoothstep(.30,.10,length(vec2(abs(q.x)/h.x-.74,(y+.18)*.9)));
    c=mix(c,k,smoothstep(26.,12.,s));}
   return c;}
 `
 const values={near6:near,body6:body,tone6:tone,count6:count,base6:base}
 const swap=(p,pairs)=>{let s=p.fragmentShader;for(const [a,b,n=1] of pairs){if(s.split(a).length!==n+1)throw Error('LEVEL 4: '+a);s=s.replaceAll(a,b)}p.fragmentShader=s}
 const shine=f0=>p=>swap(p,[['void main() {',mirror+'void main() {'],['vec3 e=world77(at77,rr,','if(lv102>3.5)f=mix(f,1.,'+f0+');vec3 e=world6(at77,rr,']])
 only(clear77,values,shine('.10'),'glass6');only(visualMats.glass,values,shine('.10'),'glass6g');only(visualMats.gloss,values,shine('.05'),'gloss6')
 const done=new Set(),paints=()=>{for(const m of finishes.values())if(!done.has(m)){done.add(m);only(m,values,shine('.045'),'paint5')}}
 paints()
 // 건물 창: 하늘이 더 또렷하게 비치고, 해가 맞은편 창에서 번쩍인다
 only(pane75,{},p=>swap(p,[['#include <opaque_fragment>',`if(lv102>3.5){vec3 v=normalize(cameraPosition-at77),n=inverseTransformDirection(normalize(vNormal),viewMatrix);vec2 g=floor(p76*vec2(.74,.62)+room75*9.);n=normalize(n+vec3(r76(g)-.5,(r76(g+3.)-.5)*.7,r76(g+5.)-.5)*.022);
   vec3 rr=reflect(-v,n);float f=.10+.90*pow(1.-clamp(dot(v,n),0.,1.),3.6);outgoingLight=mix(outgoingLight,skyAt77(normalize(vec3(rr.x*.4,abs(rr.y)*.8+.22,rr.z)))*mix(.9,.35,night76),f*.55);}
  #include <opaque_fragment>`]]))
 // 물이 고인 자리. x는 거울처럼 고인 물, y는 그 둘레의 젖은 자국. 길가와 바퀴 골에 잘 고인다
 const POOL=`float hash6(vec2 p){p=fract(p*vec2(.1031,.1130));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.y*31.);}
  float soft6(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hash6(i),hash6(i+vec2(1,0)),f.x),mix(hash6(i+vec2(0,1)),hash6(i+vec2(1,1)),f.x),f.y);}
  uniform float dry6;vec2 pool6(vec2 q){float a=abs(q.x+5.25);if(a>10.9)return vec2(0.);q.y=mod(q.y,3000.);
   float n=soft6(q/vec2(1.9,5.6)+7.)*.62+soft6(q/vec2(.74,1.9)+31.)*.27+soft6(q*vec2(3.1,1.7))*.08+soft6(q*vec2(8.3,5.1))*.03;
   n+=.30*(soft6(q/vec2(9.,27.)+3.)-.62)+.13*smoothstep(7.6,10.6,a)-.05*smoothstep(1.9,1.2,abs(q.x));n-=dry6*(.30*smoothstep(10.3,8.9,a)+.035);
   return vec2(smoothstep(.665,.688,n),smoothstep(.60,.672,n));}
  // 빗방울이 만드는 동그란 물결
  vec2 ring6(vec2 q,float t){vec2 s=vec2(0.);for(int k=0;k<2;k++){vec2 g=q*(k==0?2.3:3.7)+float(k)*5.3,c=floor(g),f=fract(g)-.5;float h=fract(sin(dot(c,vec2(12.9,78.2))+float(k))*437.5),e=fract(t*1.35+h),r=length(f-(vec2(h,fract(h*7.))-.5)*.4);
   float w=sin((r-e*.5)*46.)*smoothstep(.09,.0,abs(r-e*.5))*(1.-e);s+=normalize(f+1e-4)*w;}return s;}
 `
 const damp={value:0},dry={value:1}
 const road=p=>{p.uniforms.time76=time76;p.uniforms.dry6=dry
  // 고인 물은 갈래 안에서 거리를 읽으므로, 이웃 점과의 차이 대신 비친 곳까지의 거리로 흐림을 정한다. 그래야 같은 순간이 늘 같은 그림이다
  p.fragmentShader=p.fragmentShader.replace('vec2 fw=fwidth(vec2(q.z*5.82,q.y*6.));','vec2 fw=vec2(length(q-p)*.035);')
  swap(p,[['void main() {','uniform float damp6,time76;'+POOL+'\nvoid main() {'],
   ['#include <metalnessmap_fragment>',`vec2 pud6=vec2(0.);
    if(lv102>3.5&&tun76<.5){pud6=pool6(q77)*(1.-smoothstep(70.,130.,away77));pud6.x=mix(pud6.x*damp6,max(pud6.x,pool77*.6),wet77);pud6.y*=damp6*(1.-wet77);
     diffuseColor.rgb*=mix(1.,.46,max(pud6.x,pud6.y));roughnessFactor=mix(roughnessFactor,.42,pud6.y*.7);}
    #include <metalnessmap_fragment>`],
   ['#include <clearcoat_normal_fragment_begin>',`vec2 rip6=vec2(0.);if(pud6.x>.01){if(wet77>.3&&away77<34.)rip6=ring6(q77,time76)*(1.-smoothstep(14.,34.,away77));normal=normalize(mix(normal,mat3(viewMatrix)*vec3(0.,1.,0.),pud6.x*.96));}
    #include <clearcoat_normal_fragment_begin>`],
   ['#include <opaque_fragment>',`if(pud6.x>.01){vec3 v=normalize(cameraPosition-at77),n=normalize(vec3(rip6.x*.10+.010*(soft6(q77*2.7+time76*.5)-.5),1.,rip6.y*.10+.014*(soft6(q77*vec2(3.3,1.9)-time76*.6+9.)-.5))),rr=reflect(-v,n);rr.y=abs(rr.y);
     float f=.025+.975*pow(1.-clamp(dot(v,n),0.,1.),4.4);vec3 e=min(world77(at77,rr,1.1),vec3(3.));
     outgoingLight=mix(outgoingLight,e,f*pud6.x*mix(1.,.55,night76));
     #if NUM_DIR_LIGHTS>0
      outgoingLight+=directLight.color*pud6.x*(2.4*pow(max(dot(rr,sun77.xyz),0.),900.)+.006*pow(max(dot(rr,sun77.xyz),0.),24.));
     #endif
    }
    #include <opaque_fragment>`]])}
 for(const m of [duskRoad,wet61])only(m,{damp6:damp},road,'road5')
 const eye=level102.tool.eye,sheet=level102.tool.sheet(2),soft=level102.tool.sheet(2),u={...eye,map:{value:null},wet:{value:new T.Vector4()},road77:u77.roadN77,meters62:distance62,dry6:dry},v={...eye,gi:{value:null},side:{value:new T.Vector2()}},w={...eye,map:{value:null},gi:{value:null},cell:{value:new T.Vector2()},wet:u.wet,meters62:distance62,pudOn:damp,dry6:dry}
 // 도로 화면 점에서 위로 튕긴 시선을 깊이 그림을 따라 걸으며, 무엇에 닿는지 찾는다
 const trace=level102.tool.pass(level102.tool.EYE+POOL+`uniform sampler2D map,road77;uniform vec4 wet;uniform float meters62;
  void main(){
   gl_FragColor=vec4(0.);float z=gap(at);if(z>210.)return;vec3 p=spot(at,z),q=world(p);vec3 flat_=q-bent(q);if(abs(flat_.y)>.05||abs(flat_.x+5.25)>10.95)return;
   vec3 d=normalize(q-eyeAt);float f=pow(1.-clamp(-d.y,0.,1.),5.);vec2 pud=pool6(vec2(flat_.x,q.z-meters62));if(f<mix(.05,.004,pud.x))return;
   // 거친 노면은 비친 그림을 위아래로 길게 흩뜨린다
   vec2 g=(textureLod(road77,vec2(q.x,q.z-meters62)/2.6,clamp(log2(z*.55),0.,7.)).rg*2.-1.)*wet.y*exp(-z/26.)*(1.-.95*pud.x);float j=grain(floor(gl_FragCoord.xy));
   vec3 n=normalize(vec3(g.x*.35,1.,g.y+(j-.5)*wet.z*(1.-.9*pud.x))),r=reflect(d,n);r.y=abs(r.y)+.004;r=normalize(r);
   vec3 rv=mat3(eyeView)*r;float run=.25+z*.012,s=run*(.35+j*.65),hit=0.;vec2 found=vec2(0.);
   for(int i=0;i<26;i++){vec3 a=p+rv*s;if(a.z>-.3)break;vec3 k=paper(a);if(k.x<0.||k.x>1.||k.y>1.)break;float e=gap(k.xy),thick=.35+s*.10;
    if(k.z>e&&k.z-e<thick+run*1.1){float lo=s-run,hi=s;for(int b=0;b<4;b++){float m=.5*(lo+hi);vec3 c=paper(p+rv*m);if(c.z>gap(c.xy))hi=m;else lo=m;}
     found=paper(p+rv*hi).xy;hit=1.;break;}
    run*=1.16;s+=run;}
   if(hit<.5)return;vec2 b=smoothstep(vec2(0.),vec2(.06),found)*smoothstep(vec2(0.),vec2(.05),1.-found);
   gl_FragColor=vec4(min(texture2D(map,found).rgb,vec3(6.)),b.x*b.y*exp(-s*.012));
  }`,u)
 const blur=level102.tool.pass(level102.tool.EYE+`uniform sampler2D gi;uniform vec2 side;void main(){float z=gap(at),w=0.;vec4 s=vec4(0.);for(int i=-4;i<=4;i++){vec2 q=at+side*float(i);float k=exp(-float(i*i)*.13)*max(.0001,1.-abs(gap(q)-z)/(.12*z+.3));vec4 c=texture2D(gi,q);w+=k;s+=vec4(c.rgb*c.a,c.a)*k;}gl_FragColor=vec4(s.rgb/max(s.a,1e-4),s.a/w);}`,v)
 const lay=level102.tool.pass(level102.tool.EYE+POOL+`uniform sampler2D map,gi;uniform vec4 wet;uniform float meters62,pudOn;
  void main(){vec3 c=texture2D(map,at).rgb;gl_FragColor=vec4(c,1.);float z=gap(at);if(z>210.)return;vec3 q=world(spot(at,z)),flat_=q-bent(q);if(abs(flat_.y)>.05||abs(flat_.x+5.25)>10.95)return;
   vec4 s=texture2D(gi,at);float f=pow(1.-clamp(normalize(eyeAt-q).y,0.,1.),5.);float pud=pool6(vec2(flat_.x,q.z-meters62)).x*(1.-smoothstep(70.,130.,z))*pudOn;f=(.02+.98*f)*mix(wet.x,1.15,pud);
   gl_FragColor.rgb=mix(c,s.rgb*wet.w,clamp(f*s.a,0.,.92)*(1.-.94*told(flat_)));}`,w)
 const ink=new T.Color()
 level102.add(4,{
  frame(t,at){
   paints();{const n=crossingPavement.userData.night;if(n&&!done.has(n)){done.add(n);only(n,{damp6:damp},road,'road5')}}const cars=t.cars;if(cars){count.value=cars.count;for(let i=0;i<cars.count;i++){near.value[i].copy(cars.at[i]);body.value[i].copy(cars.half[i]);body.value[i].z=({1:1.42}[cars.half[i].z]??cars.half[i].z*1.35)}
    let n=0;for(const o of [ego,...fleet,truck,amb,fire,police]){if(!o||!o.visible||o.position.y>1||o.position.z<-62||o.position.z>14||n>=10)continue
     const m=o.userData.near75.find(q=>/paint/.test(q.name))?.material;ink.copy(m?.color||ink.setHex(0x9aa0a6));tone.value[n++].set(ink.r,ink.g,ink.b)}}
   const tun=street76.tun.value>.5;base.value.set(tun?.30:at.rain?.36:.8,tun?.12:at.rain?.22:.42,1,0)
   damp.value=tun?0:1;dry.value=at.rain?0:.72
  // 등불이 길에 비친 모습을 직접 구하므로, 그림으로 얹던 빛줄기와 물보라는 옅게 한다
  glints61.material.opacity*=.85;sprays61.material.opacity*=.22
  // x 세기, y 노면 결에 흔들리는 정도, z 위아래로 번지는 정도, w 밝기
   if(at.rain&&!tun)u.wet.value.set(1.6,.10,.042,1);else if(tun)u.wet.value.set(.62,.06,.10,.9);else u.wet.value.set(tun?.62:.46,.06,.12,.95)
  },
  hdr(t,o){
   if(pace77.level>=2)return false
   sheet.fit(o.width,o.height);soft.fit(o.width,o.height);u.map.value=w.map.value=o.input;trace(sheet)
   v.gi.value=sheet.texture;v.side.value.set(0,1.6/sheet.height);blur(soft);v.gi.value=soft.texture;v.side.value.set(.9/sheet.width,0);blur(sheet);w.gi.value=sheet.texture;lay(o.output)
  }
 })
}
