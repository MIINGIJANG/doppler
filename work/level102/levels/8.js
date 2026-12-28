// LEVEL 8 · 렌즈 효과
// 밝은 빛이 카메라 안에서 번지는 모습을 밝기 그대로(HDR) 구한다. 달리는 동안 스쳐 가는 길과 거리만 움직인 만큼 흐려지고, 내 차와 다른 차, 멀리 있는 것은 또렷하다.
// 예전 번짐(bloom76)은 이 단계에서만 쉰다.
{
 const eye=level102.tool.eye,sheet=level102.tool.sheet,steps=[2,4,8,16,32,64].map(k=>sheet(k)),wide=steps.slice(0,5).map((_,i)=>sheet(2<<i)),beam=[sheet(8),sheet(8)],flow=sheet(2),still=sheet(1)
 const cars=Array.from({length:10},()=>new T.Vector4()),body=Array.from({length:10},()=>new T.Vector4())
 const f={...eye,cars:{value:cars},body:{value:body},count:{value:0},pace:{value:0},aspect:{value:1}},m={map:{value:null},flow:{value:null},size:eye.size}
 const d={map:{value:null},cell:{value:new T.Vector2()},first:{value:0},knee:{value:1}},u={map:{value:null},low:{value:null},cell:{value:new T.Vector2()},mixing:{value:.6}},b={map:{value:null},side:{value:new T.Vector2()}},e={...eye,map:{value:null},glow:{value:null},beam:{value:null},power:{value:new T.Vector4()},aspect:f.aspect}
 // 화면 점마다 셔터가 열린 동안 움직인 거리. 차는 상자 안이면 멈춘 것으로 본다
 const measure=level102.tool.pass(level102.tool.EYE+`uniform vec4 cars[10],body[10];uniform int count;uniform float pace,aspect;
  void main(){gl_FragColor=vec4(0.);float z=gap(at);if(z>150.||pace<=0.)return;
   vec3 w=world(spot(at,z));w-=bent(w);
   for(int i=0;i<10;i++){if(i>=count)break;vec2 q=w.xz-cars[i].xy;q=vec2(q.x*cars[i].z+q.y*cars[i].w,q.y*cars[i].z-q.x*cars[i].w);if(all(lessThan(abs(q),body[i].xy+vec2(.22,.18)))&&w.y>.10){gl_FragColor=vec4(0.,0.,1.,1.);return;}}
   if(told(w)>.5){gl_FragColor=vec4(0.,0.,1.,1.);return;}
   vec3 o=w-vec3(0.,0.,pace);o+=bent(o);vec3 v=(eyeView*vec4(o,1.)).xyz;if(v.z>-.2)return;
   vec2 s=at-paper(v).xy;s*=min(1.,.030/max(length(s*vec2(aspect,1.)),1e-5));gl_FragColor=vec4(s,0.,1.);}`,f)
 const smear=level102.tool.pass(`uniform sampler2D map,flow;uniform vec2 size;
  void main(){vec4 c=min(texture2D(map,at),vec4(30.));vec3 s=texture2D(flow,at).xyz;if(s.z>.5||length(s.xy*size)<.8){gl_FragColor=c;return;}
   float j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))-.5,w=1./(1.+dot(c.rgb,vec3(1.)));c*=w;
   for(int i=0;i<10;i++){vec2 q=at+s.xy*((float(i)+.5+j)/10.-.5);vec4 g=min(texture2D(map,q),vec4(30.));float k=(1.-step(.35,texture2D(flow,q).z))/(1.+dot(g.rgb,vec3(1.)));w+=k;c+=k*g;}
   gl_FragColor=c/w;}`,m)
 // 줄이면서 부드럽게 섞고(13점), 키우면서 다시 섞는다(9점). 첫 칸에서 밝은 곳만 남긴다
 const down=level102.tool.pass(`uniform sampler2D map;uniform vec2 cell;uniform float first,knee;
  vec3 t(float x,float y){vec3 c=min(texture2D(map,at+vec2(x,y)*cell).rgb,vec3(60.));return c;}float l(vec3 c){return dot(c,vec3(.25,.6,.15));}
  vec3 four(vec3 a,vec3 b,vec3 c,vec3 d){if(first<.5)return (a+b+c+d)*.25;vec4 w=1./(1.+vec4(l(a),l(b),l(c),l(d)));return (a*w.x+b*w.y+c*w.z+d*w.w)/dot(w,vec4(1.));}
  void main(){vec3 a=t(-2.,2.),b=t(0.,2.),c=t(2.,2.),d=t(-2.,0.),e=t(0.,0.),f=t(2.,0.),g=t(-2.,-2.),h=t(0.,-2.),i=t(2.,-2.),j=t(-1.,1.),k=t(1.,1.),m=t(-1.,-1.),n=t(1.,-1.);
   vec3 s=four(j,k,m,n)*.5+(four(a,b,d,e)+four(b,c,e,f)+four(d,e,g,h)+four(e,f,h,i))*.125;
   if(first>.5){float q=max(s.r,max(s.g,s.b)),r=clamp(q-knee*.6,0.,knee*.8);r=r*r/(knee*1.6+1e-4);s*=max(r,q-knee)/max(q,1e-4);}
   gl_FragColor=vec4(s,1.);}`,d)
 const up=level102.tool.pass(`uniform sampler2D map,low;uniform vec2 cell;uniform float mixing;
  void main(){vec3 s=vec3(0.);for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++)s+=texture2D(low,at+vec2(x,y)*cell).rgb*float((2-abs(x))*(2-abs(y)));gl_FragColor=vec4(mix(texture2D(map,at).rgb,s/16.,mixing),1.);}`,u)
 const sweep=level102.tool.pass(`uniform sampler2D map;uniform vec2 side;void main(){vec3 s=vec3(0.);float w=0.;for(int i=-9;i<=9;i++){float k=exp(-abs(float(i))*.26);w+=k;s+=k*texture2D(map,at+side*float(i)).rgb;}gl_FragColor=vec4(s/w,1.);}`,b)
 const lens=level102.tool.pass(level102.tool.EYE+`uniform sampler2D map,glow,beam;uniform vec4 power;uniform float aspect;
  void main(){vec2 o=at-.5;float r=dot(o*vec2(aspect,1.),o*vec2(aspect,1.))/(.25*(1.+aspect*aspect));vec2 s=o*r*power.z;
   vec3 c=vec3(texture2D(map,at-s).r,texture2D(map,at).g,texture2D(map,at+s).b);
   c+=texture2D(glow,at).rgb*power.x+texture2D(beam,at).rgb*vec3(.72,.86,1.12)*power.y;
   gl_FragColor=vec4(c*mix(1.,.80,smoothstep(.25,1.15,r)*power.w),1.);}`,e)
 level102.add(8,{
  off(){level102.lens=false},
  frame(t,at){
   level102.lens=pace77.level<2
   const c=t.cars;f.count.value=c?.count??0;if(c)for(let i=0;i<c.count;i++){cars[i].copy(c.at[i]);body[i].copy(c.half[i])}
   // 60분의 1초보다 조금 긴 셔터. 서 있으면 흐려지지 않는다
   f.pace.value=at.speed/3.6*.016
   const tun=street76.tun.value>.5;d.knee.value=tun||at.rain?1.0:1.25
   e.power.value.set(tun?.60:at.rain?.70:.55,tun||at.rain?.16:.10,.0016,1)
  },
  hdr(t,o){
   if(pace77.level>=2)return false
   const {width:w,height:h}=o;f.aspect.value=w/h;let map=o.input
   if(f.pace.value>.01){flow.fit(w,h);measure(flow);m.map.value=map;m.flow.value=flow.texture;still.fit(w,h);smear(still);map=still.texture}
   steps.forEach((s,i)=>{s.fit(w,h);d.map.value=i?steps[i-1].texture:map;d.cell.value.set(1/(i?steps[i-1].width:w),1/(i?steps[i-1].height:h));d.first.value=i?0:1;down(s)})
   let low=steps[5];for(let i=4;i>=0;i--){wide[i].fit(w,h);u.map.value=steps[i].texture;u.low.value=low.texture;u.cell.value.set(1/low.width,1/low.height);u.mixing.value=.62;up(wide[i]);low=wide[i]}
   for(const s of beam)s.fit(w,h);b.map.value=steps[2].texture;b.side.value.set(1/beam[0].width,0);sweep(beam[0]);b.map.value=beam[0].texture;b.side.value.set(2.6/beam[0].width,0);sweep(beam[1])
   e.map.value=map;e.glow.value=low.texture;e.beam.value=beam[1].texture;lens(o.output)
  }
 })
}
