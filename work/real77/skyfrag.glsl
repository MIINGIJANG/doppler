 if(photo77>.5){c=skyAt77(d);float l=dot(c,vec3(.3,.6,.1)),b=clamp((c.b-c.r)/max(c.b,.01)*2.2,0.,1.);if(night75<.2)c=mix(c,c*vec3(.60,.86,1.22),b*smoothstep(.0,.30,d.y));}
 float haze77=exp(-max(d.y,0.)*mix(16.,13.,photo77));
 c=mix(c,horizon,haze77*mix(.0,.55,photo77));
 // 분지를 두른 산: 뒤쪽 큰 산줄기, 앞쪽 낮은 산과 언덕 위 전망 탑. 특정 산이나 건물을 그대로 옮긴 모양은 아니다
 {vec2 o=normalize(d.xz+vec2(1e-5));float el=asin(clamp(d.y,-1.,1.))*57.29578,az=atan(d.x,-d.z);
  float big=1.1+3.0*noise75(o*2.1+7.)+1.3*noise75(o*5.3+3.)+.55*noise75(o*13.+1.)+.22*noise75(o*34.)+2.6*exp(-pow((az+.16)/.30,2.));
  float low=.3+1.9*noise75(o*3.1+21.)+.9*noise75(o*8.7+5.)+.30*noise75(o*27.)+.12*noise75(o*70.)+1.3*exp(-pow((az-.24)/.20,2.));
  float w=max(fwidth(el),.02),dayk=1.-smoothstep(.1,.9,night75);
  float slope=noise75(vec2(az*46.+el*2.5,el*2.2))*.6+noise75(vec2(az*110.-el*4.,el*5.))*.4;
  vec3 far=mix(horizon,mix(vec3(.020,.026,.045),vec3(.23,.33,.36)*(.80+.4*slope),dayk),mix(.38,.50,dayk));
  vec3 near=mix(horizon,mix(vec3(.010,.014,.026),vec3(.13,.21,.15)*(.62+.75*slope),dayk),mix(.58,.60,dayk));
  // 전망 탑: 가는 몸통 위에 둥근 전망대와 첨탑
  float tx=abs(az-.215)*57.29578,te=el-low;float tower=max(max(step(te,2.9)*(1.-smoothstep(.055-.010*te,.055-.010*te+w,tx)),step(abs(te-2.05),.22)*(1.-smoothstep(.17,.17+w,tx+.35*max(0.,te-2.05)))),step(te,4.0)*(1.-smoothstep(.012,.012+w,tx)));
  c=mix(c,far,1.-smoothstep(big-w,big+w,el));
  c=mix(c,mix(near,far,.35),tower*step(0.,te));
  c+=tower*step(0.,te)*night75*(vec3(.9,.55,.30)*step(abs(te-2.05),.22)*.5+vec3(.16,.13,.12));
  float m=1.-smoothstep(low-w,low+w,el);c=mix(c,near,m);
  // 산기슭 마을 불빛
  c+=m*night75*vec3(1.,.72,.42)*step(.93,hash75(floor(vec2(az*1500.,el*24.))))*smoothstep(.6,.0,el)*.22;
 }
