 if(photo77>.5)c=skyAt77(d);
 float haze77=exp(-max(d.y,0.)*mix(16.,13.,photo77));
 c=mix(c,horizon,haze77*mix(.0,.55,photo77));
 // 먼 도시: 가까운 겹일수록 짙고 먼 겹은 안개에 묻힌다
 {float e=asin(clamp(d.y,-1.,1.))*57.29578/22.5;
  if(e<.98){vec3 t=texture2D(town77,vec2(atan(d.x,-d.z)/6.2831853+.31,max(e,.006))).rgb;float on=smoothstep(.10,.30,t.b);
   vec3 wall=mix(horizon,mix(zenith*.5+vec3(.05),vec3(.36,.37,.39),.6)*mix(.7,1.25,t.r),t.b*(.25+.75*smoothstep(.02,.30,e))*mix(.46,.72,smoothstep(.9,1.2,night75)));
   if(night75>1.)wall=mix(horizon,zenith*1.4,.35+.5*t.b)*(.6+.5*t.r);
   c=mix(c,wall+mix(vec3(1.,.70,.40),vec3(.75,.85,1.),step(.75,t.r))*t.g*night75*.26*smoothstep(.03,.07,e),on);}}
