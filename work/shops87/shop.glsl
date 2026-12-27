  // 가게 안: 가게마다 벽 색과 물건이 다르다. 진열대, 계산대, 손님 그림자
  float bay87=floor((p76.x+7.2)/4.8)+floor((at77.z-meters76)/16.+.5)*3.+step(at77.x,-5.25)*17.,kind87=r76(vec2(bay87*7.13+room75*3.,4.7));vec3 hue87=kind87<.25?vec3(.78,.60,.42):kind87<.45?vec3(.80,.78,.72):kind87<.62?vec3(.62,.44,.36):kind87<.80?vec3(.76,.82,.84):vec3(.80,.70,.70);
  if(shop75>.5)wall76=hue87*mix(.16,.62,smoothstep(.0,3.1,b76.y))*(.75+.25*r76(vec2(bay87,3.)))*(.94+.06*step(.04,fract(b76.x*.8)));
  float row87=floor(m76.y*2.),col87=floor(m76.x*(2.6+3.*r76(vec2(row87,kind87*9.))));
  float shelf76=shop75*step(.14,fract(m76.y*2.))*step(m76.y,1.92)*step(.40,r76(vec2(floor(m76.x*.7),2.)))*step(.10,fract(m76.x*(2.6+3.*r76(vec2(row87,kind87*9.)))));
  float pick87=r76(vec2(col87,row87));vec3 goods76=(.30+.70*r76(vec2(col87+7.,row87)))*mix(hue87*.55,pick87<.2?vec3(.62,.16,.13):pick87<.38?vec3(.75,.55,.16):pick87<.54?vec3(.16,.38,.24):pick87<.68?vec3(.16,.28,.50):vec3(.72,.70,.66),.75);
  float man76=shop75*step(.72,r76(vec2(floor(m76.x*.62),9.)))*smoothstep(.27,.20,abs(fract(m76.x*.62)-.5)/.62*(m76.y>1.42?1.75:1.))*step(m76.y,1.68);
  // 유리에 붙인 안내지와 아래쪽 띠
  vec4 film87=vec4(0.);
  if(shop75>.5){float pick=r76(vec2(floor(p76.x/1.15),kind87*31.));vec2 q=vec2(fract(p76.x/1.15)*1.15-.5,p76.y-1.42-.25*pick);
   if(pick>.62&&abs(q.x)<.21&&abs(q.y)<.30){vec3 paper=pick>.86?vec3(.72,.20,.16):pick>.74?vec3(.80,.78,.72):vec3(.15,.30,.48);float ink=step(.45,fract(q.y*9.))*step(abs(q.x),.15)*step(q.y,.10);film87=vec4(mix(paper,mix(vec3(.88),vec3(.16),step(.5,paper.g)),max(ink*.8,step(abs(q.y-.20),.045)*step(abs(q.x),.16)))*.85,1.);}
   if(p76.y>.62&&p76.y<.80&&kind87>.35)film87=vec4(mix(hue87,vec3(.85),.5)*.7,.72);}
