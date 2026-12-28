// LEVEL 5 · 공기와 빛줄기
// 멀어질수록 공기에 묻혀 옅어지고, 건물과 나무 사이로 햇살이 줄기로 내린다. 밤에는 가로등과 경광등 둘레의 공기가 뿌옇게 빛나고,
// 터널에서는 천장 등마다 옅은 안개가 끼며 출구 쪽이 환하게 번진다.
{
 const eye=level102.tool.eye,sheet=level102.tool.sheet(2),soft=level102.tool.sheet(2)
 const u={...eye,shade:{value:null},toShade:{value:new T.Matrix4()},sunAt:{value:new T.Vector3()},sunInk:{value:new T.Vector3()},skyInk:{value:new T.Vector3()},thick:{value:new T.Vector4()},rows:{value:new T.Vector4()},rowAt:{value:new T.Vector2()},lampInk:{value:new T.Vector3()},spark:{value:new T.Vector4()},sparkInk:{value:new T.Vector3()},exit:{value:new T.Vector2()}}
 const v={...eye,gi:{value:null},side:{value:new T.Vector2()}},w={...eye,map:{value:null},gi:{value:null},cell:{value:new T.Vector2()}}
 const march=level102.tool.pass(level102.tool.EYE+`uniform highp sampler2DShadow shade;uniform mat4 toShade;uniform vec3 sunAt,sunInk,skyInk,lampInk,sparkInk;uniform vec4 thick,rows,spark;uniform vec2 rowAt,exit;
  // 점 등불 둘레의 공기가 시선을 따라 얼마나 빛나는지: 적분을 식으로 푼다
  float halo(vec3 o,vec3 d,float len,vec3 l,float core){vec3 r=l-o;float m=dot(r,d),h=sqrt(max(dot(r,r)-m*m,0.)+core);return (atan((len-m)/h)+atan(m/h))/h;}
  void main(){
   float z=gap(at),far_=z>900.?1.:0.;vec3 p=world(spot(at,1.)),d=p-eyeAt;float k=length(d);d/=k;float len=min(z*k,far_>.5?320.:300.);
   vec3 glow=vec3(0.);float seen=exp(-len*thick.x);
   // 햇살: 시선을 따라 걸으며 그림자판에서 햇빛이 닿는 토막만 더한다
   if(thick.y>0.){float c=dot(d,sunAt),phase=.07+1.05*pow(max(c,0.),2.6)+3.*pow(max(c,0.),40.),j=grain(floor(gl_FragCoord.xy)),end=min(len,135.),sum=0.;
    for(int i=0;i<18;i++){float a=(float(i)+j)/18.;a*=a;float t=a*end,dt=2.*(float(i)+j)/324.*end;vec3 q=eyeAt+d*t;vec4 s=toShade*vec4(q,1.);s.z-=.0004;
     float lit=any(lessThan(s.xy,vec2(0.)))||any(greaterThan(s.xy,vec2(1.)))?1.:texture(shade,s.xyz);
     sum+=lit*dt*exp(-max(q.y,0.)*.055)*exp(-t*thick.x);}
    glow+=sunInk*phase*sum*thick.y*mix(1.,.55,far_);}
   // 하늘빛이 섞인 먼 공기
   glow+=skyInk*(1.-seen)*mix(1.,.35,far_);
   if(rows.x>0.){for(int s=0;s<2;s++)for(int i=0;i<9;i++){float n=float(i);vec3 l=vec3(-5.25+(s==0?-1.:1.)*rows.y,rows.z,rowAt.x-rowAt.y*(n-(rowAt.x>0.?0.:-1.)));
     vec3 b=bent(l);l+=b;float g=halo(eyeAt,d,len,l,.05),low=halo(eyeAt,d,len,l-vec3(0.,1.7,0.),2.4);glow+=lampInk*rows.x*(g*.16+low*.30)*exp(-n*rowAt.y*thick.x);}}
   if(spark.w>0.)glow+=sparkInk*spark.w*halo(eyeAt,d,len,spark.xyz,.30);
   if(exit.x>0.){vec3 l=vec3(-5.25,3.4,-exit.x);l+=bent(l);float m=max(0.,dot(normalize(l-eyeAt),d));if(z>exit.x+2.)glow+=vec3(1.75,1.10,.62)*exit.y*2.4;glow+=vec3(1.,.80,.55)*exit.y*(pow(m,60.)*.5+pow(m,700.)*1.2)*exp(-exit.x*.006);}
   gl_FragColor=vec4(glow,seen);
  }`,u)
 const blur=level102.tool.pass(level102.tool.EYE+`uniform sampler2D gi;uniform vec2 side;void main(){float z=gap(at),w=0.;vec4 s=vec4(0.);for(int i=-3;i<=3;i++){vec2 q=at+side*float(i);float k=exp(-float(i*i)*.14)*max(.0002,1.-abs(gap(q)-z)/(.10*z+.4));w+=k;s+=k*texture2D(gi,q);}gl_FragColor=s/w;}`,v)
 const lay=level102.tool.pass(level102.tool.EYE+`uniform sampler2D map,gi;uniform vec2 cell;
  void main(){vec3 c=texture2D(map,at).rgb;float z=gap(at),w=0.;vec4 s=vec4(0.);vec2 e=1./cell,b=at*cell-.5,o=(floor(b)+.5)*e;b=fract(b);
   for(int y=0;y<=1;y++)for(int x=0;x<=1;x++){vec2 q=o+vec2(x,y)*e,f=1.-abs(b-vec2(x,y));float k=(f.x*f.y+.02)*(max(0.,1.-abs(gap(q)-z)/(.10*z+.2))+.0005);w+=k;s+=k*texture2D(gi,q);}
   s/=w;gl_FragColor=vec4(c*mix(1.,s.a,z>900.?.25:1.)+s.rgb,1.);}`,w)
 level102.add(5,{
  frame(t,at){
   const tun=street76.tun.value>.5,q=sky62.material.uniforms.solar.value;u.sunAt.value.copy(q)
   // x 멀어지며 묻히는 정도, y 햇살의 세기
   if(tun){u.thick.value.set(.0019,0,0,0);u.skyInk.value.set(.105,.092,.074);u.lampInk.value.set(1,.80,.55)}
   else if(at.rain){u.thick.value.set(.0020,.0007,0,0);u.sunInk.value.set(1.1,.70,.44);u.skyInk.value.set(.17,.145,.17);u.lampInk.value.set(1,.68,.38)}
   else{u.thick.value.set(.0008,.0013,0,0);u.sunInk.value.set(1.35,.72,.34);u.skyInk.value.set(.36,.27,.33);u.lampInk.value.set(1,.68,.38)}
   const m=at.meters;u.rows.value.set(at.rain?.013:.012,tun?8.45:10.37,tun?6.90:6.15,0);u.rowAt.value.set(tun?(tunnel.position.z%8+8)%8:m%16-8+(m%16<8?16:0)-8,tun?8:16)
   const p=pulse62;u.spark.value.set(p.position.x,p.position.y,p.position.z,p.intensity>0?p.intensity*(tun?.0016:.0010):0);u.sparkInk.value.set(p.color.r,p.color.g,p.color.b)
   // 터널 끝: 바깥이 환한 만큼 출구 둘레가 번진다
   u.exit.value.set(tun?Math.max(1,255-tunnel.position.z):0,.35)
  },
  hdr(t,o){
   if(pace77.level>=2||!sun.shadow.map)return false
   u.shade.value=sun.shadow.map.depthTexture;u.toShade.value.copy(sun.shadow.matrix)
   sheet.fit(o.width,o.height);soft.fit(o.width,o.height);march(sheet)
   v.gi.value=sheet.texture;v.side.value.set(1.3/sheet.width,0);blur(soft);v.gi.value=soft.texture;v.side.value.set(0,1.3/sheet.height);blur(sheet)
   w.map.value=o.input;w.gi.value=sheet.texture;w.cell.value.set(sheet.width,sheet.height);lay(o.output)
  }
 })
}
