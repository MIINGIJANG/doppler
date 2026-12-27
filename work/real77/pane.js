pane75.onBeforeCompile=function(p,q){
 T.Material.prototype.onBeforeCompile.call(this,p,q);share77(p);p.uniforms.night75=night75;AT77(p)
 p.vertexShader='varying vec3 lot75,eye76,out76;\n'+p.vertexShader.replace('at77=world61.xyz;',`at77=world61.xyz;lot75=position;out76=normal;
  #ifdef USE_INSTANCING
  eye76=transpose(mat3(instanceMatrix))*(world61.xyz-cameraPosition);
  #else
  eye76=world61.xyz-cameraPosition;
  #endif`)
 p.fragmentShader='uniform float night75;varying vec3 lot75,eye76,out76;float r76(vec2 p){p=fract(p*vec2(.1031,.1130));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.y*31.);}\n'+world77+'\n'+p.fragmentShader.replace('#include <color_fragment>',`
  float lit75=max(vColor.r,.62*step(.74,fract(vColor.g*11.3))),room75=vColor.g,shop75=step(.8,vColor.b);
  // 창 안쪽: 커튼과 블라인드, 책상, 진열대, 뒷벽을 서로 다른 깊이에 놓는다
  bool side76=abs(out76.x)<.5;vec2 p76=side76?lot75.xy:lot75.zy,d76=(side76?eye76.xy:eye76.zy)/max(.08,abs(side76?eye76.z:eye76.x));
  d76=clamp(d76,-2.5,2.5);
  vec2 b76=p76+d76*mix(2.6,4.2,shop75),m76=p76+d76*mix(1.,1.9,shop75),n76=p76+d76*.10;
  float kind76=fract(room75*7.3),fold76=.80+.20*sin(n76.x*38.+sin(n76.x*9.)*2.);
  float curtain75=(1.-shop75)*step(.52,kind76)*step(kind76,.80)*smoothstep(.02,.05,abs(fract(p76.x*.55+room75)-.5)-.20);
  float blind76=(1.-shop75)*step(.80,kind76)*step(fract(p76.y*.3+room75*.6),.35+.6*fract(room75*13.7));
  vec3 wall76=mix(vec3(.62,.56,.48),vec3(.56,.58,.59),step(.5,fract(room75*3.7)))*(.42+.42*smoothstep(-.2,1.,fract(b76.y*.3)));
  // 가게 안: 어두운 선반 줄과 사람 키만 한 그림자
  float shelf76=shop75*step(.18,fract(m76.y*2.2))*step(m76.y,2.05)*step(.35,r76(vec2(floor(m76.x*1.1),2.)));
  vec3 goods76=vec3(.34,.29,.24)*(.35+.6*r76(floor(vec2(m76.x*7.,m76.y*2.2))));
  float man76=shop75*step(.80,r76(vec2(floor(m76.x*.62),9.)))*smoothstep(.27,.20,abs(fract(m76.x*.62)-.5)/.62*(m76.y>1.42?1.75:1.))*step(m76.y,1.68);
  float desk76=(1.-shop75)*step(fract(m76.y*.3+.02),.20)*step(.35,r76(vec2(floor(m76.x*.8),3.)));
  vec3 in76=mix(wall76,goods76,shelf76*.85);in76=mix(in76,vec3(.07,.07,.08),max(desk76*.8,man76*.9));
  in76=mix(in76,vec3(.74,.71,.65)*fold76,curtain75*.92);in76=mix(in76,vec3(.70,.70,.67)*(.70+.30*step(.3,fract(p76.y*17.))),blind76*.95);
  vec2 l76=vec2(fract(b76.x*mix(.42,.62,shop75))-.5,shop75>.5?b76.y-2.75:fract(b76.y*.3)-.86);
  float bulb76=exp(-dot(l76*vec2(3.,9.),l76*vec2(3.,9.))*2.2)*(1.-curtain75)*(1.-blind76);
  // 멀리서는 커튼과 창틀이 흰 막대처럼 어른거리지 않게 안쪽을 고르게 가라앉힌다
  in76=mix(in76,vec3(.27,.28,.30),.80*smoothstep(22.,70.,length(at77-cameraPosition))*(1.-.45*step(.3,night75)));
  diffuseColor.rgb=in76*.10;
 `).replace('#include <emissivemap_fragment>',`
  vec3 lamp75=mix(mix(vec3(1.,.66,.36),vec3(.86,.92,1.),step(.72,room75)),vec3(1.,.78,.54),shop75);
  float on76=lit75*lit75*(night75*(1.05+.55*room75)+.035+.06*shop75)*mix(1.,.80,shop75);
  totalEmissiveRadiance+=in76*lamp75*on76*1.25+lamp75*bulb76*on76*1.6+in76*day76*(.040+.055*curtain75+.055*blind76);
 `).replace('#include <opaque_fragment>',`
  {vec3 v=normalize(cameraPosition-at77),n=inverseTransformDirection(normalize(vNormal),viewMatrix);
   // 판유리마다 아주 조금씩 다른 각도와 울렁임
   vec2 g=floor(p76*vec2(.74,.62)+room75*9.);n=normalize(n+vec3(r76(g)-.5,(r76(g+3.)-.5)*.7,r76(g+5.)-.5)*.030+.006*vec3(sin(at77.y*3.1+g.x),sin(p76.x*4.3+g.y),0.));
   vec3 rr=reflect(-v,n);float f=.075+.925*pow(1.-clamp(dot(v,n),0.,1.),4.2);
   outgoingLight=outgoingLight*(1.-f)+mix(world77(at77,rr,4.2),skyAt77(normalize(vec3(rr.x*.5,abs(rr.y)+.30,rr.z))),.42)*f*vec3(.90,.97,1.04);
   #if NUM_DIR_LIGHTS>0
    outgoingLight+=directionalLights[0].color*9.*pow(max(dot(rr,sun77.xyz),0.),900.);
   #endif
  }
  #include <opaque_fragment>`)
}
