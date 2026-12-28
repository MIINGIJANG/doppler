// LEVEL 2 · 햇빛과 그늘
// 햇빛은 따뜻하게, 그늘은 하늘빛을 받아 푸르게. 햇빛이 닿은 길바닥과 벽이 옆의 물체를 되비추고, 물체가 맞닿은 곳은 넓고 부드럽게 어두워진다.
// 밤과 터널에서는 가로등과 천장 등이 정말 그 자리에서 비추듯 차와 사람의 한쪽만 밝힌다.
{
 const sky={value:new T.Vector3(1,1,1)},bounce={value:new T.Vector3()},rows={value:new T.Vector4()},rowAt={value:new T.Vector2()},glow={value:new T.Vector3()},nose={value:new T.Vector4()},throwing={value:0}
 level102.tool.every((p,m)=>{
  if(m.isMeshBasicMaterial)return
  p.fragmentShader='uniform vec3 sky104,bounce104,glow104;uniform vec4 rows104;uniform vec2 rowAt104;uniform vec4 nose104;uniform float throw104;\n'+p.fragmentShader.replace('#include <lights_fragment_begin>',`#include <lights_fragment_begin>
  #if defined(RE_IndirectDiffuse)
  if(lv102>1.5){
   vec3 n4=inverseTransformDirection(geometryNormal,viewMatrix),p4=cameraPosition+geometryPosition*mat3(viewMatrix);
   // 하늘에서 오는 빛은 위를 보는 면에, 햇빛 받은 길에서 튀어 오른 빛은 옆과 아래를 보는 면에. 건물 사이 낮은 곳일수록 하늘이 좁다
   float up=.5+.5*n4.y,open=mix(.70,1.,smoothstep(0.,14.,p4.y+up*6.));
   irradiance*=mix(vec3(1.),sky104,.35+.65*up)*open;
   irradiance+=bounce104*(1.-up)*exp(-max(p4.y,0.)*.10);
   // 등 줄: 가장 가까운 등 셋씩을 실제 자리에서 비춘다
   if(rows104.x>0.)for(int s=0;s<2;s++)for(int k=0;k<2;k++){
    vec3 l=vec3(-5.25+(s==0?-1.:1.)*rows104.y,rows104.z,rowAt104.x+rowAt104.y*(floor((p4.z-rowAt104.x)/rowAt104.y)+float(k)))-p4;float d=dot(l,l);l/=sqrt(d);
    irradiance+=glow104*rows104.x*max(0.,dot(n4,l)*.85+.15)*(.35+.65*max(0.,l.y))*40./(d+18.);}
   // 내 차의 전조등은 앞길 두 갈래로, 후미등은 바로 뒤 바닥에 은은하게
   if(throw104>0.){vec2 q4=p4.xz-nose104.xy;float f4=-(q4.y*nose104.w+q4.x*nose104.z),x4=q4.x*nose104.w-q4.y*nose104.z;
    if(f4>2.&&f4<70.){float a=f4-1.9,w=.42+a*.24,side4=exp(-pow((x4-.62-a*.012)/w,2.))+exp(-pow((x4+.62+a*.004)/w,2.));
     irradiance+=vec3(.90,.96,1.08)*throw104*side4*smoothstep(0.,4.5,a)/(1.+a*a*.010)*(1.-smoothstep(.55,1.05,p4.y-a*.006))*(.45+.55*abs(n4.z)+.25*n4.y);}
    else if(f4<-2.2&&f4>-12.){float a=-f4-2.2,w=.75+a*.42;irradiance+=vec3(1.,.05,.03)*throw104*.30*(exp(-pow((x4-.72)/w,2.))+exp(-pow((x4+.72)/w,2.)))*smoothstep(0.,.8,a)*exp(-a*.42)*(1.-smoothstep(.6,1.2,p4.y));}}
  }
  #endif`)
 },{sky104:sky,bounce104:bounce,rows104:rows,rowAt104:rowAt,glow104:glow,nose104:nose,throw104:throwing})
 const sheet=level102.tool.sheet(2),soft=level102.tool.sheet(2),eye=level102.tool.eye,u={...eye,map:{value:null},power:{value:1}},v={...eye,map:{value:null},gi:{value:sheet.texture},side:{value:new T.Vector2()}},w={...eye,map:{value:null},gi:{value:soft.texture},cell:{value:new T.Vector2()},mood:{value:new T.Vector3()}}
 // 둘레 3m 안의 화면 점을 훑어 얼마나 가려졌는지(a)와 그쪽에서 넘어오는 빛깔(rgb)을 함께 구한다
 const gather=level102.tool.pass(level102.tool.EYE+`uniform sampler2D map;uniform float power;
  void main(){
   float z=gap(at);if(z>150.){gl_FragColor=vec4(0.);return;}
   vec3 p=spot(at,z);vec2 e=1./size;
   float l=gap(at-vec2(e.x,0.)),r=gap(at+vec2(e.x,0.)),d=gap(at-vec2(0.,e.y)),u=gap(at+vec2(0.,e.y));
   vec3 dx=abs(l-z)<abs(r-z)?p-spot(at-vec2(e.x,0.),l):spot(at+vec2(e.x,0.),r)-p,dy=abs(d-z)<abs(u-z)?p-spot(at-vec2(0.,e.y),d):spot(at+vec2(0.,e.y),u)-p;
   vec3 n=normalize(cross(dx,dy));if(dot(n,p)>0.)n=-n;
   float spin=grain(floor(gl_FragCoord.xy))*6.2832,reach=clamp(2.6/(z*ray.y*2.),8.*e.y,.30);vec4 sum=vec4(0.);
   for(int i=0;i<14;i++){float k=(float(i)+.6)/14.,a=spin+float(i)*2.39996;vec2 q=at+vec2(cos(a)*size.y/size.x,sin(a))*reach*k*k+vec2(cos(a),sin(a))*e*1.5;
    if(q.x<0.||q.x>1.||q.y<0.||q.y>1.)continue;
    float qz=gap(q);vec3 v=spot(q,qz)-p;float len=length(v),c=max(0.,dot(n,v)/(len+.03)-.07),f=smoothstep(3.4,.2,len);
    sum.a+=c*f;sum.rgb+=min(texture2D(map,q).rgb,vec3(3.))*c*smoothstep(5.,.3,len);}
   gl_FragColor=vec4(sum.rgb/14.,sum.a/14.)*vec4(vec3(1.),smoothstep(150.,70.,z));
  }`,u)
 const blur=level102.tool.pass(level102.tool.EYE+`uniform sampler2D gi;uniform vec2 side;
  void main(){float z=gap(at),w=0.;vec4 s=vec4(0.);for(int i=-3;i<=3;i++){vec2 q=at+side*float(i);float k=exp(-float(i*i)*.16)*max(.0001,1.-abs(gap(q)-z)/(.04*z+.06));w+=k;s+=k*texture2D(gi,q);}gl_FragColor=s/w;}`,v)
 const lay=level102.tool.pass(level102.tool.EYE+`uniform sampler2D map,gi;uniform vec2 cell;uniform vec3 mood;
  void main(){vec3 c=texture2D(map,at).rgb;float z=gap(at),w=0.;vec4 s=vec4(0.);vec2 e=1./cell,o=(floor(at*cell-.5)+.5)*e;
   for(int y=0;y<=1;y++)for(int x=0;x<=1;x++){vec2 q=o+vec2(x,y)*e,f=1.-abs(at*cell-.5-floor(at*cell-.5)-vec2(x,y));float k=(f.x*f.y+.02)*(max(0.,1.-abs(gap(q)-z)/(.05*z+.05))+.0005);w+=k;s+=k*texture2D(gi,q);}
   s/=w;float l=dot(c,vec3(.3,.6,.1)),shade=clamp(1.-s.a*mood.x,0.,1.);shade=mix(shade,1.,smoothstep(1.4,4.,l));
   // 어두워지는 곳은 하늘빛 쪽으로 조금 물들고, 옆 물체의 빛깔이 스민다
   c*=mix(vec3(shade*shade*.94,shade*shade,shade*shade*1.05),vec3(1.),shade*.15);
   c+=s.rgb*mood.y*(c/(l+.20)*.75+.25*vec3(l/(l+.2)));
   gl_FragColor=vec4(c,1.);}`,w)
 level102.add(2,{
  on(){level102.shaded=true},off(){level102.shaded=false},
  frame(t,at){
   const tun=street76.tun.value>.5
   if(tun){sky.value.set(.66,.64,.66);bounce.value.set(.16,.13,.10);glow.value.set(1,.84,.62)}
   else if(at.rain){sky.value.set(.76,.82,1.22);bounce.value.set(.26,.15,.09);glow.value.set(1,.64,.32);sun.color.setHex(0xffb27c);sun.intensity*=1.7;scene.environment=env77('dusk');scene.environmentIntensity*=.62}
   else{sky.value.set(.84,.92,1.26);bounce.value.set(.62,.34,.16);glow.value.set(1,.62,.30);sun.color.setHex(0xffb267);sun.intensity*=1.25}
   rows.value.set(tun?1.5:at.rain?2.2:.7,tun?8.45:10.37,tun?6.97:6.27,0);rowAt.value.set(tun?tunnel.position.z%8+8:at.meters%16+8,tun?8:16)
   nose.value.set(ego.position.x,ego.position.z,Math.sin(ego.rotation.y),Math.cos(ego.rotation.y));throwing.value=tun?1.6:at.rain?3.4:1.8
   w.mood.value.set(tun?1.55:1.75,tun?.45:.85,0)
  },
  hdr(t,o){
   if(pace77.level>=2)return false
   for(const s of [sheet,soft])s.fit(o.width,o.height)
   u.map.value=w.map.value=o.input;w.cell.value.set(sheet.width,sheet.height);eye.size.value.set(sheet.width,sheet.height);gather(sheet)
   v.gi.value=sheet.texture;v.side.value.set(1.4/sheet.width,0);blur(soft);v.gi.value=soft.texture;v.side.value.set(0,1.4/sheet.height);blur(sheet)
   w.gi.value=sheet.texture;eye.size.value.set(o.width,o.height);lay(o.output)
  }
 })
}
