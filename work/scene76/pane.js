pane75.onBeforeCompile=function(p,q){
 T.Material.prototype.onBeforeCompile.call(this,p,q);p.uniforms.night75=night75
 p.vertexShader='varying vec3 lot75,eye76,out76;\n'+p.vertexShader.replace('world61=modelMatrix*world61;',`world61=modelMatrix*world61;lot75=position;out76=normal;
  #ifdef USE_INSTANCING
  eye76=transpose(mat3(instanceMatrix))*(world61.xyz-cameraPosition);
  #else
  eye76=world61.xyz-cameraPosition;
  #endif`)
 p.fragmentShader='uniform float night75;varying vec3 lot75,eye76,out76;float r76(vec2 p){p=fract(p*vec2(.1031,.1130));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.y*31.);}\n'+p.fragmentShader.replace('#include <color_fragment>',`
  float lit75=vColor.r,room75=vColor.g,shop75=step(.8,vColor.b);
  // 창 안쪽: 보는 방향을 따라 커튼, 진열대, 뒷벽을 서로 다른 깊이에 놓는다
  bool side76=abs(out76.x)<.5;vec2 p76=side76?lot75.xy:lot75.zy,d76=(side76?eye76.xy:eye76.zy)/max(.08,abs(side76?eye76.z:eye76.x));
  d76=clamp(d76,-2.5,2.5);
  vec2 b76=p76+d76*mix(2.4,3.2,shop75),m76=p76+d76*mix(.9,1.5,shop75);
  float curtain75=(1.-shop75)*step(.55,fract(room75*7.3))*smoothstep(.02,.10,abs(fract(p76.x*.55+room75)-.5)-.24);
  vec3 wall76=mix(vec3(.80,.66,.50),vec3(.74,.78,.80),step(.5,fract(room75*3.7)))*(.55+.45*smoothstep(-.2,1.,fract(b76.y*.3)));
  // 진열대: 칸마다 다른 색 상자
  vec2 s76=vec2(m76.x*2.3,m76.y*1.9),c76=floor(s76),f76=fract(s76);float item76=shop75*step(r76(c76+7.),.62)*step(.12,f76.x)*step(f76.x,.86)*step(f76.y,.30+.5*r76(c76))*step(.25,m76.y)*step(m76.y,1.9);
  vec3 goods76=.52+.30*cos(6.28*(r76(c76*1.7)+vec3(0.,.33,.67)));
  float desk76=(1.-shop75)*step(fract(m76.y*.3+.02),.16)*step(.35,r76(vec2(floor(m76.x*.8),3.)));
  vec3 in76=mix(wall76,goods76*.8,item76);in76=mix(in76,vec3(.16,.13,.11),desk76*.8);in76=mix(in76,vec3(.86,.82,.74),curtain75*.85);
  // 천장 등
  vec2 l76=vec2(fract(b76.x*mix(.42,.62,shop75))-.5,shop75>.5?b76.y-2.75:fract(b76.y*.3)-.86);
  float bulb76=exp(-dot(l76*vec2(3.,9.),l76*vec2(3.,9.))*2.2);
  diffuseColor.rgb*=mix(.30,.55,room75);
 `).replace('#include <emissivemap_fragment>',`
  vec3 lamp75=mix(mix(vec3(1.,.68,.38),vec3(.88,.94,1.),step(.72,room75)),vec3(1.,.80,.56),shop75);
  float on76=lit75*lit75*(night75*(.62+.30*room75)+.05+.10*shop75)*mix(1.,.72,shop75);
  totalEmissiveRadiance+=in76*lamp75*on76*1.15+lamp75*bulb76*on76*1.3+in76*.035*(1.-night75*.7);
 `)
}
