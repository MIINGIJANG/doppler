
  // 젖은 보도: 물을 머금어 짙고, 낮은 자리에 고인 물은 거울처럼 비친다
  if(wet99>.5){vec2 q99=vec2(at77.x,at77.z-meters76);float low99=texture2D(lane77,q99/vec2(6.3,9.7)).b+.35*(texture2D(lane77,q99/vec2(2.3,3.1)).r-.5);
   float pool99=smoothstep(.44,.66,low99)*step(.5,inverseTransformDirection(normal,viewMatrix).y);vec3 v99=normalize(cameraPosition-at77);
   vec3 n99=normalize(mix(inverseTransformDirection(normalize(normal),viewMatrix),vec3(0.,1.,0.),.80+.19*pool99));float f99=.03+.97*pow(1.-clamp(dot(v99,n99),0.,1.),5.);
   outgoingLight*=mix(.60,.42,pool99);outgoingLight+=world77(at77,reflect(-v99,n99),1.)*f99*mix(.35,.95,pool99);}
