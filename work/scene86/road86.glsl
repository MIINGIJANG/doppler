  // 노면 화살표, 급제동 자국, 덧씌운 아스팔트와 금을 메운 줄. 모두 달린 거리에 붙어 있다
  {
   float own=q77.x>-5.25?1.:-1.,lane=floor(q77.x/3.5+.5),u=q77.x-lane*3.5,ahead=-q77.y*own;
   float w=max(fwidth(u),.004),h=max(fwidth(ahead),.006),rough=texture2D(road77,q77/1.7).g;
   if(abs(q77.x+5.25)<10.4){
    // 직진 화살표: 72m마다, 길이 5m
    float v=mod(ahead+(own>0.?20.:52.),72.);
    if(open86>.5&&v<6.){float shaft=(1.-smoothstep(.085-w,.085+w,abs(u)))*smoothstep(0.,h*2.,v)*step(v,3.3),head=(1.-smoothstep(-w,w,abs(u)-.34*(5.2-v)/2.))*smoothstep(3.2,3.2+h*2.,v)*step(v,5.2);
     float worn=smoothstep(.16,.50,rough+.24*l77.g);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.50,.50,.475),max(shaft,head)*worn*.86);}
    // 바퀴가 지나는 두 줄은 닳아 짙고 매끈하며, 가운데에는 기름 자국이 얼룩져 이어진다
    float stain=texture2D(lane77,vec2(u/9.+lane*.37,ahead/23.)).b,drip=texture2D(road77,vec2(u/3.1+lane*.21,ahead/7.3)).g;
    float wheel=exp(-pow((abs(u+.10*sin(ahead*.035+lane*2.))-.80)/.34,2.)),oil=exp(-pow(u/.36,2.))*smoothstep(.36,.66,stain*.7+drip*.35);
    diffuseColor.rgb*=.90;diffuseColor.rgb*=1.-(.17*wheel*(.55+.9*stain)+.24*oil)*(1.-.6*wet77);
    // 3.5m 폭으로 나눠 깐 자리의 이음과, 가로로 이은 자리
    {float joint=abs(fract(ahead/61.+lane*.31+.5*step(own,0.))-.5)*61.;diffuseColor.rgb*=1.-.20*(1.-smoothstep(.015,.045+h,abs(joint-.4*sin(lane*5.))))*smoothstep(.15,.45,rough+.25);}
    float cell=floor(ahead/34.),luck=fract(sin(cell*12.9+lane*78.2+own*3.1)*4375.5),y=fract(ahead/34.)*46.;
    // 덧씌운 자리: 새 아스팔트라 더 짙고 고르다. 둘레는 검은 줄로 메운다
    if(luck<.30){vec2 q=abs(vec2(u,y-20.))-vec2(1.25,2.2+6.*min(luck,.22)*4.);float d=max(q.x,q.y),e=max(fwidth(d),.006);diffuseColor.rgb*=mix(1.,.76+.10*step(.17,luck),(1.-smoothstep(-e,e,d))*(1.-.5*wet77));diffuseColor.rgb*=1.-.30*(1.-smoothstep(.025,.025+e*1.5,abs(d+.03*sin(y*3.))));}
    // 급제동 자국 두 줄
    else if(luck>.78){float t=(y-8.)/(9.+10.*(luck-.78)*4.5),k=smoothstep(0.,.12,t)*smoothstep(1.,.55,t),x=abs(abs(u+.12*sin(y*.21))-.76);diffuseColor.rgb*=1.-.46*k*(1.-smoothstep(.07,.13+w,x))*(.55+.6*rough);}
    // 금을 메운 구불구불한 줄
    else if(luck>.50){float x=u-.7*sin(y*.17+luck*40.)-.10*abs(fract(y*.61+luck)-.5)*4.-.07*sin(y*5.3)-.05*sin(y*11.7+luck*7.);diffuseColor.rgb*=1.-.50*(1.-smoothstep(.014,.032+w,abs(x)))*smoothstep(.2,.5,rough+.2)*smoothstep(4.,9.,y)*smoothstep(42.,34.,y);}
   }}
