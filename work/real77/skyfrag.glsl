 if(photo77>.5){c=skyAt77(d);float l=dot(c,vec3(.3,.6,.1)),b=clamp((c.b-c.r)/max(c.b,.01)*2.2,0.,1.);if(night75<.2)c=mix(c,c*vec3(.60,.86,1.22),b*smoothstep(.0,.30,d.y));}
 float haze77=exp(-max(d.y,0.)*mix(16.,13.,photo77));
 c=mix(c,horizon,haze77*mix(.0,.55,photo77));
 // 분지를 두른 산: 뒤쪽 큰 산줄기, 앞쪽 낮은 산과 언덕 위 전망 탑. 특정 산이나 건물을 그대로 옮긴 모양은 아니다
 {vec2 o=normalize(d.xz+vec2(1e-5));float el=asin(clamp(d.y,-1.,1.))*57.29578,az=atan(d.x,-d.z);
  float big=1.1+3.0*noise75(o*2.1+7.)+1.3*noise75(o*5.3+3.)+.55*noise75(o*13.+1.)+.22*noise75(o*34.)+2.6*exp(-pow((az+.16)/.30,2.));
  float low=.3+1.9*noise75(o*3.1+21.)+.9*noise75(o*8.7+5.)+.30*noise75(o*27.)+.12*noise75(o*70.)+1.25*exp(-pow((az-.034)/.075,2.));
  float w=max(fwidth(el),.02),dayk=1.-smoothstep(.1,.9,night75);
  // 골짜기: 등성이에서 아래로 갈라져 내려오는 주름. 해 쪽 비탈은 밝고 반대쪽은 그늘진다
  vec2 v1=vec2(az*26.+.7*noise75(vec2(az*40.,el*.6)),el*.20),v2=vec2(az*71.+.7*noise75(vec2(az*90.,el*1.1)),el*.42);
  #define RIDGE(q) (1.-abs(2.*noise75(q)-1.))
  float side=solar.x*(-(d.z))+.0001>0.?1.:-1.;
  float g1=RIDGE(v1),g2=RIDGE(v2),l1=(g1-RIDGE(v1+vec2(.07*side,0.)))*5.,l2=(g2-RIDGE(v2+vec2(.09*side,0.)))*3.4;
  float px=1.-smoothstep(.02,.12,w),tree=(noise75(vec2(az*900.,el*17.))-.5)*px+(noise75(vec2(az*340.,el*7.))-.5);
  float grove=noise75(vec2(az*150.,el*3.1+4.))-.5,crest=noise75(vec2(az*430.,el*9.+2.))-.5;float slope=clamp(.52+.17*l1+.07*l2+.34*tree+.38*grove+.26*crest+.10*(g1-.5),.0,1.3);
  // 도시 불빛이 분지 하늘에 번진다
  c+=night75*vec3(.185,.115,.070)*exp(-max(el,0.)*.16)+night75*vec3(.10,.06,.035)*exp(-max(el,0.)*.55);
  vec3 far=mix(horizon,mix(vec3(.030,.034,.050),vec3(.165,.245,.225)*(.62+.62*slope),dayk),mix(.50,.62,dayk));
  vec3 near=mix(horizon,mix(vec3(.013,.017,.024),mix(vec3(.050,.095,.050),vec3(.175,.235,.105),slope)*(.58+.62*slope),dayk),mix(.74,.76,dayk));
  far+=night75*vec3(.05,.030,.018)*exp(-max(el,0.)*.5);near+=night75*vec3(.09,.052,.028)*exp(-max(el,0.)*1.1);
  // 전망 탑: 가는 몸통 위에 둥근 전망대와 첨탑
  float tx=abs(az-.030)*57.29578,te=el-low;float tower=max(max(step(te,2.9)*(1.-smoothstep(.055-.010*te,.055-.010*te+w,tx)),step(abs(te-2.05),.22)*(1.-smoothstep(.17,.17+w,tx+.35*max(0.,te-2.05)))),step(te,4.0)*(1.-smoothstep(.012,.012+w,tx)));
  c=mix(c,far,1.-smoothstep(big-w,big+w,el));
  c=mix(c,mix(near,far,.35),tower*step(0.,te));
  c+=step(0.,te)*night75*(tower*(vec3(1.5,.95,.50)*step(abs(te-2.05),.22)+mix(vec3(.24,.20,.42),vec3(.62,.36,.16),step(1.,te)))+vec3(.55,.34,.18)*exp(-(tx*tx*5.+(te-2.05)*(te-2.05)*2.2))*.45);
  float m=1.-smoothstep(low-w,low+w,el);c=mix(c,near,m);
  // 산기슭의 집과 아파트 불빛, 산 위 산책로 등
  {vec2 q=vec2(az*1400.,el*26.),k=floor(q),u=fract(q);float r=hash75(k),town=smoothstep(2.3,.1,el)*smoothstep(.28,.60,noise75(vec2(az*60.,el*1.5+3.)))+.65*smoothstep(1.0,.0,el);
   c+=night75*step(1.-.30*town,r)*smoothstep(.5,.15,length(u-.5))*mix(vec3(1.,.66,.34),vec3(.80,.90,1.),step(.76,hash75(k+9.)))*(.35+.65*hash75(k+4.))*.85;
   float cell=floor(az*150.),hh=.45+1.0*hash75(vec2(cell,7.)),wx=fract(az*150.);float slab=step(.17,abs(az))*step(hash75(vec2(cell,2.)),.42)*step(.18,wx)*step(wx,.80)*step(el,hh)*step(-.2,el);
   vec3 flat_=mix(mix(horizon,vec3(.62,.61,.57),.42),vec3(.030,.033,.045),1.-dayk);c=mix(c,flat_,slab*.9);
   vec2 a=floor(vec2(az*1500.,el*15.));c+=slab*night75*step(.52,hash75(a+31.))*step(.25,fract(el*15.))*mix(vec3(1.,.70,.40),vec3(.85,.90,1.),step(.7,hash75(a)))*.42;}
 }
