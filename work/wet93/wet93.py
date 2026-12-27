"""개발판 93 · 비 웅덩이와 짙은 차 색."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b):
        nonlocal s
        assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
    s=s.replace('</style></head>','</style><style>'+(r/'roll93.css').read_text()+'</style></head>',1)
    i=s.index('<script type=module');j=s.rindex('</script>',0,i);s=s[:j]+'\n'+(r/'roll93.js').read_text()+s[j:]
    # 낮에 젖은 노면은 얼룩 대신 길가 건물과 하늘을 비춘다. 낮은 곳일수록 또렷하고, 가까이는 어두운 젖은 아스팔트다
    R("smoothstep(.36,.74,l77.b+.12*(texture2D(lane77,q77/vec2(31.,47.)).r-.5))","smoothstep(.38,.72,texture2D(lane77,q77/vec2(9.,30.),3.2).b+.45*(texture2D(lane77,q77/vec2(43.,61.),1.).r-.5)+.10*(l77.b-.5))")
    R("mix(.36,.07,pool77)","mix(.40,.31,pool77)")
    R("  // 밤에 젖은 노면: 거친 물막이라","""  if(night76<.5&&tun76<.5&&wet77>.02){
   vec3 v=normalize(cameraPosition-at77),n=normalize(vec3(0.,1.,0.)+(texture2D(roadN77,q77/2.6).rgb*2.-1.).xzy*vec3(.30,0.,.30)*exp(-away77/12.)*(1.-.75*pool77)),rr=reflect(-v,n);rr.y=abs(rr.y);rr=normalize(rr);
   float s=rr.x<0.?-1.:1.,run=(-5.25+s*16.6-at77.x)/(abs(rr.x)<.015?.015*s:rr.x);
   vec3 glow=min(world77(at77,rr,clamp(log2(max(1.,run*.09/max(.12,abs(rr.x))))-1.2*pool77,1.6,5.)),vec3(1.6));
   float f=.02+.98*pow(1.-clamp(dot(v,n),0.,1.),5.5);
   outgoingLight+=glow*f*wet77*(.36+.26*pool77);}
  // 밤에 젖은 노면: 거친 물막이라""")
    R("const wet61=duskRoad.clone()","const wet61=duskRoad.clone();wet61.envMapIntensity=.30")
    # 비칠 거리 그림은 첫 화면보다 먼저 굽는다. 그림자 지도가 아직 없으면 건물 벽이 통째로 빠지므로 함께 만들게 한다
    R("curve61.value.set(0,0,0,0);r.shadowMap.autoUpdate=false\n","curve61.value.set(0,0,0,0);r.shadowMap.autoUpdate=false;if(!sun.shadow.map)r.shadowMap.needsUpdate=true\n")
    # 붉은색만 깊게 낮추고, 남색과 회색은 그늘에서 까맣게 뭉치지 않게 덜 낮춘다
    R("c.setHSL(h.h,Math.min(1,h.s*1.12),h.l*.52)","c.setHSL(h.h,Math.min(1,h.s*1.12),h.l*(h.h<.07||h.h>.93?.52:.92))")
    return s
