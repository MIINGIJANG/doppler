  // 가까이서 본 뒷줄 건물
  {float near97=1.-smoothstep(.02,.09,max(fwidth(g78),fwidth(y78)));
   if(near97>0.){vec2 a97=vec2(mix(.20,.03,ribbon78),.24),b97=vec2(mix(.80,.97,ribbon78),.80),q97=(in97-a97)/(b97-a97);
    vec2 e97=min(q97,1.-q97);float frame97=1.-smoothstep(.03,.05,min(min(e97.x,e97.y),abs(q97.x-.5)+.012)),blind97=step(1.-.75*r78(cell78+13.),q97.y)*step(.45,r78(cell78+17.));
    float up97=clamp(q97.y+.35*sin(cell78.x*1.7+cell78.y),0.,1.);vec3 glass97=mix(diffuseColor.rgb*mix(.28,.95,up97*up97),vec3(.42,.41,.38)*(.85+.15*step(.5,fract(q97.y*9.))),blind97*.55)*mix(1.,.45,smoothstep(.80,1.,q97.y));
    diffuseColor.rgb=mix(diffuseColor.rgb,mix(glass97,vec3(.33,.34,.35),frame97),pane78*near97);
    vec2 w97=vec2(u78,spot78.y);float grain97=texture(wall77,vec3(w97/2.7,1.)).g,run97=texture(wall77,vec3(u78*.31,spot78.y*.035,3.)).g;
    float sill97=band78(y78,.17,.24)*band78(g78,mix(.16,.0,ribbon78),mix(.84,1.,ribbon78)),drop97=band78(g78,mix(.20,.05,ribbon78),mix(.80,.95,ribbon78))*smoothstep(-.5,.17,in97.y)*step(in97.y,.17);
    float wall97=(1.-pane78)*(1.-up78)*near97;
    diffuseColor.rgb*=mix(1.,(.62+.85*grain97)*(.70+.62*smoothstep(.25,.62,run97)),wall97*.8);
    diffuseColor.rgb*=mix(1.,.80,drop97*wall97)*mix(1.,1.16,sill97*wall97*tall78);
    diffuseColor.rgb*=mix(1.,mix(.50,.62,band78(u78/1.2,.02,.98)*band78(spot78.y/.9,.02,.98)),near97*(1.-up78)*step(spot78.y,3.9)*(1.-shop78));
    diffuseColor.rgb*=1.-.35*near97*tall78*(1.-smoothstep(.0,.022,abs(fract(y78+.02)-.02)));}}
