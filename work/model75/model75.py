"""개발판 75 · Blender 모델 묶음과 새 거리, 하늘, 빛을 주행 화면에 넣는다."""
from pathlib import Path
import base64,json,re
r=Path(__file__).parent
def apply(s):
    n=lambda a:s.count(a)
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(a[:90],s.count(a));s=s.replace(a,b)
    def cut(a,b,put=''):
        nonlocal s
        assert s.count(a)==1,(a[:90],s.count(a));i=s.index(a);j=s.index(b,i);s=s[:i]+put+s[j:]
    head=json.loads((r/'kit.json').read_text());data=base64.b64encode((r/'kit.bin').read_bytes()).decode()
    kit=(r/'engine_kit.js').read_text().replace('__HEAD__',json.dumps(head,separators=(',',':'),ensure_ascii=False)).replace('__DATA__',data)
    # 차량과 바퀴
    cut('// Longitudinal clay buck. Each section','/* Compact one-draw-call tyre',kit)
    cut('/* Compact one-draw-call tyre','function rig(o,')
    R("const wheel=new T.Mesh(wheelGeo,wheelMat);","const tyre=o.userData.tyre75||wheelGeo,wheel=new T.Mesh(tyre,wheelMat);wheel.userData.cosmeticShell=true;")
    R("mount.userData.radius=radius;mount.userData.spin=spin;","mount.userData.radius=radius;mount.userData.spin=spin;mount.userData.tyre75=tyre;")
    R("truck=clay('truck',0xc1bab1,[-3,2,3],.47,1.142)","truck=vehicle75('truck',0x2f5d84)")
    R("amb.scale.set(1.025,1.045,.982)\n","")
    R("fire.scale.set(1.12,1.19,1.28)\n","")
    R("lamp.position.set(sign*.71,.706,2.36)\n lamp.scale.set(.143,.044,.061)","lamp.position.set(sign*.765,.735,2.235)\n lamp.scale.set(.10,.036,.075)")
    R("glow.position.set(sign*.72,.71,2.44)","glow.position.set(sign*.78,.735,2.40)")
    R("halo.position.set(.54*s,car===police?1.56:2.73,car===police?.09:.38);","halo.position.set((car===police?.29:.52)*s,car.userData.lamp75[0]+.03,car.userData.lamp75[1]);")
    cut("\n if(car===amb){\n  const obj=amb.getObjectByName('Beacon')","halo.scale.set(1.9,1.6,1)")
    cut("// Reuse the original normals and paint, sampling every third","const rain61=group(scene)","""// 가까운 형상과 먼 형상을 바꾼다. 경계에서 깜빡이지 않게 돌아오는 거리를 더 짧게 둔다.
function vehicleLOD45(obj,distance){
 const far=distance>(obj.userData.far45?43:50)
 if(far===!!obj.userData.far45)return
 obj.userData.far45=far
 for(const m of obj.userData.near75)m.visible=!far
 for(const m of obj.userData.far75)m.visible=far
 for(const part of obj.children){
  if(part.name==='wheel')part.userData.spin.children[0].geometry=far?farWheel45:part.userData.tyre75
  else if(part.geometry===footprint)part.visible=!far
 }
}
const bus61=()=>vehicle75('bus',0x2b7c98)
""")
    cut("const shadeColor=[0x778897","const x=q.x-(live?mx:0)","""const shadeColor=[0x24415f,0xe4e7ea,0x3b4148,0x9c2f2b,0xaab4bd,0x1d2126,0x52708a][key%7]
obj=fleet[key]=casts(transit?bus61():key%3===1?crossover(shadeColor):key%3===2?hatch(shadeColor):car(shadeColor));tirePads(obj);obj.userData.bus61=transit
}
""")
    R("casts(transit?bus61():car(0x89959d))","casts(transit?bus61():car(0x8d99a5))")
    R("place(ev,target[0],target[1]+my,h,target[2])","place(ev,target[0],target[1]+my,h,target[2]);vehicleLOD45(ev,Math.hypot(target[0],target[1]+my))")
    R("roll(truck,mx+tr.rel(t))}","roll(truck,mx+tr.rel(t));vehicleLOD45(truck,Math.abs(tr.rel(t)))}")
    R("visualMats.ambulanceBeacon.emissiveIntensity=amb.visible&&sir?(reduced?1.3:.45+2.8*Math.pow(Math.cos(t*9),4)):.09\nmats.get(0xfe3649).emissive.setHex(target&&sir&&(reduced||Math.cos(t*9)>0)?0xdd0015:0)",
      "{const on=sir&&(amb.visible||fire.visible||police.visible)\n visualMats.ambulanceBeacon.emissiveIntensity=on?(reduced?1.3:.45+2.8*Math.pow(Math.cos(t*9),4)):.09\n visualMats.beaconBlue.emissiveIntensity=on?(reduced?1.3:.45+2.8*Math.pow(Math.sin(t*9),4)):.09}")
    # 거리
    cut("const foliage=new T.IcosahedronGeometry(1,2)","const ground=group(scene)")
    tunnel=s[s.index("box(tunnel,0x9ba7b4,x,tunnelWallTop/2"):s.index("for(let j=-28;j<30;j++){\n box(marks,0xdce1e5")]
    cut("for(let s of [-1,1]){\nlet x=-5.25+s*11\nshoulders61","// Continuous side-street sidewalks",
        "for(let s of [-1,1]){\nlet x=-5.25+s*11\n"+tunnel+"}\n"+(r/'engine_city.js').read_text())
    R("for(let o of marks.children)o.visible=!junction.visible||Math.abs(o.position.z+marks.position.z+rx)>(o.scale.z===8?11.5:12.88)","lines75Update(junction.visible?rx+marks.position.z:null)")
    R("streetOpening(junction.visible,rx,ws,over)\n","streetOpening(junction.visible,rx,ws,over,behind)\n")
    # 교차로 모퉁이와 신호등
    cut(" const floors68=side===dir?4:side>0?3:5","const crossingPavement=box(junction",""" const turn=dir>0?-Math.PI/2:Math.PI/2,k75=(side>0?1:0)+(dir>0?2:0)
 crossProp75(['terrace','brick','retail','terrace'][k75],x,0,dir*11.5,{turn,scale:[.34,1,.80],color:palette75[k75+2]})
 for(let n=0;n<4;n++)crossProp75(LOTS75[(k75*2+n*5+1)%6],corner+side*(27.4+n*14.45),0,dir*11.5,{turn,color:palette75[(k75*3+n*2)%7]})
 for(let n=0;n<4;n++)crossProp75((n+k75)%3?'tree_round':'tree_tall',corner+side*(14+n*14.45),.06,dir*8.95,{turn:n*2.1+k75,scale:[.8,.86,.8]})
}
""")
    cut("box(junction,glass,x,2.9,s*9,.13,5.8,.13)","for(let k of [0,.5])mesh(junction,new T.SphereGeometry(.168",
        "crossProp75('signal_pole',x,.06,s*9);crossProp75('signal_head',x,5.4,s*9,{scale:[s,1,1]})\n for(const k of [-.6,.6])box(junction,dark,x-s*(2.81+k*.9),5.78,s*9,.035,.34,.035)\n")
    R("box(junction,0x536271,corner,.535,s*9,.296,1.07,.296)\nbox(junction,0x526170,corner-s*5,5.721,s*9,1.89,.069,.567)\n","")
    R("mesh(junction,foliage,0x468752,x,.701,z).scale.set(.79,.53,.7)","crossProp75('shrub',x,.52,z,{turn:Math.PI/2,scale:[.86,.8,.40]})")
    R("mesh(junction,foliage,0x718f60,x,.49,z).scale.set(1.52,.48,.88)","crossProp75('shrub',x,.24,z,{turn:Math.PI/2,scale:[1.3,.8,.82]})")
    R("const lenses58=junction.children","flushCross75()\nconst lenses58=junction.children")
    # 터널 환풍기: 48m마다 한 쌍. 터널 자체는 8m씩 되감기므로 그 차이만큼 옮긴다
    R("for(const end of [-255,235]){","""const fans75=group(tunnel)
{const geo=kit75('jetfan').near.metal,b=new T.InstancedMesh(geo,new T.MeshStandardMaterial({color:0xffffff,roughness:.55,metalness:.3,vertexColors:true}),18),m=new T.Matrix4();let i=0
 for(let k=-4;k<=4;k++)for(const q of [-1,1])b.setMatrixAt(i++,m.makeTranslation(-5.25+q*2.5,8.52,k*48))
 b.frustumCulled=false;fans75.add(b)}
for(const end of [-255,235]){""")
    R("junction.visible=rx!=null&&!over;","fans75.position.z=((mx-tunnel.position.z)%48+48)%48\njunction.visible=rx!=null&&!over;")
    # 창과 가로등의 밤 불빛
    cut(" for(const key of [0x6595ae,0x47798d"," visualMats.head.emissiveIntensity=night47",""" night75.value=night47?1.35:useDusk?.8:0
 sign75.emissiveIntensity=night47?.75:useDusk?.4:.12
 lamp75.emissiveIntensity=night47?2.6:useDusk?.95:0
 leaf75.envMapIntensity=night47?.25:.5
""")
    # 빛: 밝은 곳이 하얗게 날아가지 않는 톤 매핑과, 차체에 비치는 하늘과 땅
    R("const scene=new T.Scene(),","T.ColorManagement.enabled=true;const scene=new T.Scene(),")
    R("scene.background=new T.Color(0xf7f8fa)","r.toneMapping=T.NeutralToneMapping;r.toneMappingExposure=1.02;scene.background=new T.Color(0xf7f8fa)")
    cut(" let u=x/w,v=y/h,l=v<.49"," const env=new T.DataTexture","""  // v 0 바닥, 1 하늘. 지평선은 밝고 위로 갈수록 푸르다. 건물 띠와 구름이 차체에 비친다.
  const u=x/w,v=y/h,e=Math.max(0,(v-.5)*2),q=Math.sin(u*37)*.5+Math.sin(u*83+2)*.3
  let c
  if(v<.5){const k=.5-v;c=[.30-.20*k,.315-.20*k,.34-.20*k]}
  else{const k=1-Math.exp(-e*3.2);c=[.86-.62*k,.92-.47*k,1-.18*k]
   if(e<.13+.05*q)c=[.34+.10*q,.37+.10*q,.41+.10*q]
   const cloud=Math.max(0,Math.sin(u*19+Math.sin(v*31)*1.4)*Math.sin(v*27+u*9)-.35)*Math.min(1,e*3);c=c.map(a=>Math.min(1,a+cloud*.7))
   const s=Math.exp(-(((u-.30)*7)**2+((v-.80)*9)**2));c=c.map((a,i)=>Math.min(1,a+s*[1,.95,.85][i]))}
  data.set([c[0]*255,c[1]*255,c[2]*255,255],(y*w+x)*4)}
""")
    # 하늘: 천천히 흐르는 구름과 먼 도시의 윤곽
    R("uniforms:{zenith:{value:new T.Color()},","uniforms:{drift75:{value:0},night75,cloud75:{value:1},zenith:{value:new T.Color()},")
    R("fragmentShader:`varying vec3 ray;uniform vec3 zenith,horizon,solar;uniform float strength;","""fragmentShader:`varying vec3 ray;uniform vec3 zenith,horizon,solar;uniform float strength,drift75,night75,cloud75;
 float hash75(vec2 p){p=fract(p*vec2(.1031,.1130));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.y*31.);}
 float noise75(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hash75(i),hash75(i+vec2(1,0)),f.x),mix(hash75(i+vec2(0,1)),hash75(i+vec2(1,1)),f.x),f.y);}
 float fbm75(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*noise75(p);p=p*2.03+vec2(17.3,9.1);a*=.5;}return v;}
 // 먼 건물 한 겹. 방향각마다 높이가 다른 기둥으로 나눈다.
 vec2 row75(float a,float n,float seed){float c=floor(a*n),h=hash75(vec2(mod(c,n),seed));return vec2(h*h,hash75(vec2(mod(c,n),seed+7.)));}""")
    R(" c+=strength*vec3(1.,.68,.3)*(","""
 float up=max(d.y,0.);
 if(up>.012&&cloud75>0.){
  vec2 p=d.xz/(up+.16);float f=fbm75(p*1.05+vec2(drift75,drift75*.4)),g=fbm75(p*1.05+vec2(drift75,drift75*.4)+solar.xz*.22);
  float cover=smoothstep(.47,.74,f)*smoothstep(.012,.16,up)*cloud75;
  vec3 lit=mix(horizon,vec3(1.),.62)*mix(.80,1.09,clamp((f-g)*5.+.5,0.,1.));
  c=mix(c,lit,cover*.86);
 }
 float turn75=atan(d.x,-d.z)/6.2831853+.5;
 for(int k=0;k<2;k++){
  float far=float(1-k),n=mix(150.,104.,float(k));vec2 b=row75(turn75,n,3.+float(k)*11.);
  float top=mix(.030,.020,float(k))+mix(.085,.062,float(k))*b.x;
  if(d.y<top&&d.y>-.05){
   vec3 wall=mix(horizon,zenith*.55+vec3(.10,.11,.13),mix(.20,.36,float(k)));
   vec2 w=vec2(fract(turn75*n)*7.,d.y*330.);float on=step(.66,hash75(floor(w)+b*91.))*step(.25,fract(w.x))*step(.35,fract(w.y));
   c=wall*(1.+.05*b.y)+vec3(1.,.72,.40)*on*night75*.20*smoothstep(-.01,.02,d.y);
  }
 }
 c+=strength*vec3(1.,.68,.3)*(""")
    R(" sky.strength.value=night||rain?0:dusk?1.2:.73"," sky.strength.value=night||rain?0:dusk?1.2:.73;sky.cloud75.value=night?.22:rain?0:dusk?.62:1;sky.drift75.value=mx*.00006+t*.0012")
    # 해: 더 또렷하고 따뜻하게, 그늘은 또렷하게. 그림자는 앞쪽 72m까지
    R("Object.assign(sun.shadow.camera,{left:-19,right:19,top:19,bottom:-19,near:.1,far:74})","Object.assign(sun.shadow.camera,{left:-47,right:47,top:25,bottom:-25,near:2,far:140})")
    R("sun.shadow.mapSize.set(1024,1024);sun.shadow.normalBias=.035;sun.shadow.bias=-.00035","sun.shadow.mapSize.set(2048,1024);sun.shadow.normalBias=.05;sun.shadow.bias=-.0006")
    R("sun.position.set(-13,24,6);sun.target.position.set(0,0,-6)","sun.position.set(-13,24,-20);sun.target.position.set(0,0,-28)")
    R("sun.position.set(dusk?-4:night?14:-15,dusk?8:night?21:27,dusk?-36:night?-12:5)","sun.position.set(dusk?-13:night?34:-31,dusk?34:night?52:51,dusk?-58:night?-12:22).normalize().multiplyScalar(64).add(sun.target.position)")
    R("sun.intensity=T.MathUtils.lerp(night47?.47:useDusk?2.12:1.72,.42,warmth60)","sun.intensity=T.MathUtils.lerp(night47?.55:useDusk?2.9:3.35,.42,warmth60)")
    R("ambient.intensity=T.MathUtils.lerp(night47?.81:useDusk?1.7:1.94,2.15,warmth60)","ambient.intensity=T.MathUtils.lerp(night47?.81:useDusk?1.75:1.12,2.7,warmth60)")
    R("scene.environmentIntensity=T.MathUtils.lerp(night47?.28:useDusk?.84:.94,.32,warmth60)","scene.environmentIntensity=T.MathUtils.lerp(night47?.28:useDusk?.80:.62,.36,warmth60)")
    R("useDusk?0xb6ceff:0xdcefff).lerp(amber60,warmth60)","useDusk?0xb6ceff:0xe6f0ff).lerp(amber60,warmth60)")
    R("useDusk?0x997676:0xbabec7).lerp(bounce60,warmth60)","useDusk?0x997676:0xc4beb2).lerp(bounce60,warmth60)")
    R("useDusk?0xffbb76:0xfff1df).lerp(amber60,warmth60)","useDusk?0xffb070:0xfff0d8).lerp(amber60,warmth60)")
    R("useDusk?0x898fa7:0x909ca7)","useDusk?0x9a96a2:0x94969a)")
    R("duskRoad.color.setHex(night47?0x657790","duskRoad.color.setHex(night47?0x70757f")
    R("ambient.color.setHex(night47?0xa4c5ff:useDusk?0xb6ceff:0xe6f0ff).lerp(amber60,warmth60)","ambient.color.setHex(night47?0xb4c8f0:useDusk?0xc8d2f4:0xe6f0ff).lerp(amber60,warmth60)")
    R("ego.visible=route.visible=senseMarker.visible=false\n","ego.visible=route.visible=senseMarker.visible=false;rearCity75.visible=true;for(const {batch} of streetTiles)batch.visible=false\n")
    R("ego.visible=route.visible=true;senseMarker.visible=marker","ego.visible=route.visible=true;senseMarker.visible=marker;rearCity75.visible=false;for(const {batch} of streetTiles)batch.visible=true")
    R("top=W<620?53:15","top=W<620?64:18")
    return s
