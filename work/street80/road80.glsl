  // 맨홀과 빗물받이: 44m마다 맨홀, 16m마다 길 가장자리 철망
  {vec2 m=vec2(q77.x-(q77.x<-5.25?-10.5:3.1),(fract(q77.y/44.+.31)-.5)*44.);if(q77.x>-5.25&&fract(floor(q77.y/44.+.31)*.5)>.2)m.x+=3.5;
   float d=length(m),w=max(fwidth(d),.004);if(d<.55){
    float lid=1.-smoothstep(.325-w,.325+w,d),rim=(1.-smoothstep(.40-w,.40+w,d))*(1.-lid),gap=smoothstep(.02+w,.0,abs(d-.33));
    vec2 k=abs(fract(m*9.)-.5);float stud=smoothstep(.12,.30,max(k.x,k.y))*exp(-w*30.);
    diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.060,.062,.066)*(.7+.75*stud),lid*.92);diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*.72,rim);diffuseColor.rgb*=1.-.75*gap;roughnessFactor=mix(roughnessFactor,.52,lid*.8);}
   vec2 g=vec2(abs(abs(q77.x+5.25)-10.44),abs((fract(q77.y/16.+.25)-.5)*16.));vec2 gw=max(fwidth(g),vec2(.004));
   float in80=(1.-smoothstep(.17-gw.x,.17+gw.x,g.x))*(1.-smoothstep(.42-gw.y,.42+gw.y,g.y));
   if(in80>.01){float bar=mix(smoothstep(.10,.32,abs(fract(g.y*12.)-.5)),.5,smoothstep(.02,.07,gw.y));float edge=max(smoothstep(.145,.155,g.x),smoothstep(.39,.40,g.y));diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(.012),vec3(.16,.165,.17),max(bar,edge)),in80);}
   // 가장자리에 쌓인 흙먼지와 낙엽 때
   float rim80=smoothstep(8.6,10.7,abs(q77.x+5.25));diffuseColor.rgb*=mix(vec3(1.),vec3(.72,.68,.60)*(.8+.5*l77.b),rim80*.75);}
