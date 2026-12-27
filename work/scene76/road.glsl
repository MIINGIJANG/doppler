diffuseColor.rgb*=1.-.13*trail62;
 {vec2 q76=vec2(asphalt62.x,z62);
  float a76=sin(q76.x*.41+sin(q76.y*.063)*2.1)*sin(q76.y*.087+sin(q76.x*.23)*1.3),b76=sin(q76.x*1.3+q76.y*.31)*sin(q76.y*.53-q76.x*.7);
  diffuseColor.rgb*=1.+.055*a76+.03*b76;
  // 긴 균열을 메운 검은 선과 네모난 보수 자국
  float w76=q76.x+.28*sin(q76.y*.19)+.10*sin(q76.y*.83+1.);
  float seal76=smoothstep(.045,.018,abs(mod(w76+4.4,10.5)-5.25))*smoothstep(-.1,.25,sin(q76.y*.037+floor((w76+4.4)/10.5)*2.));
  diffuseColor.rgb*=1.-.38*seal76;roughnessFactor*=1.-.35*seal76;
  vec2 cell76=vec2(floor((q76.x+15.75)/3.5),floor(q76.y/23.)),in76=vec2(fract((q76.x+15.75)/3.5),fract(q76.y/23.));
  float h76=fract(sin(dot(cell76,vec2(12.9,78.2)))*437.5),long76=.10+.20*fract(h76*7.);
  float box76=step(.80,h76)*step(.16,in76.x)*step(in76.x,.86)*step(.3,in76.y)*step(in76.y,.3+long76);
  diffuseColor.rgb*=1.-.11*box76;
  float v76=length(cameraPosition.xz-asphalt62);roughnessFactor*=mix(1.,.72,smoothstep(12.,70.,v76));}