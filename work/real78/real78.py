"""개발판 78 · 나머지도 실사로: 끝까지 이어지는 거리, 큰 차 실내, 터널과 고가 재질, 낮 색감, 밤의 가로등 빛."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(a[:100],s.count(a));s=s.replace(a,b)
    J=lambda n:(r/n).read_text()
    # 공기: 거리 끝에서 뚝 끊기지 않고 900m까지 옅어진다. 터널 안(fogFar가 음수)은 예전 방식 그대로
    R("const maps77={}","""T.ShaderChunk.fog_fragment=`#ifdef USE_FOG
 float fogFactor=fogFar<0.?smoothstep(fogNear,-fogFar,vFogDepth):1.-exp(-pow(max(0.,vFogDepth-fogNear*.4)/(fogFar*1.74),1.2));
 gl_FragColor.rgb=mix(gl_FragColor.rgb,fogColor,fogFactor);
#endif`
const maps77={}""")
    R("gl_Position.z=gl_Position.w*.99999;","gl_Position.z=gl_Position.w*.9999999;")
    R("const mirror46=new T.PerspectiveCamera(19,4,.15,290)",J('far.js')+"const mirror46=new T.PerspectiveCamera(19,4,.15,900)")
    R("const settings61=document.getElementById('driveView').dataset\n","far78Update(mx,time76.value,tun&&portal66>150,night47?1:useDusk?.55:rain77?.3:0,rx,over,behind,isRiver61)\nconst settings61=document.getElementById('driveView').dataset\n")
    R("\nlighting62(mx,t,","\nif(tun&&warmth60>.5)scene.fog.far=-scene.fog.far\nlighting62(mx,t,")
    R("sun.shadow.normalBias=.05;sun.shadow.bias=-.0006","sun.shadow.normalBias=.10;sun.shadow.bias=-.0009")
    # 뒷램프: 낮에는 짙은 플라스틱 속 세로 결, 켜지면 밝아진다
    R("p.userData.brakeLamp=visualMats.ruby.clone()","p.userData.brakeLamp=ruby78()")
    R("lamp.emissiveIntensity=.68+3.6*brake","lamp.emissiveIntensity=.16+.5*night75.value+4.1*brake")
    R("const shadows75=new Map()","const ruby78=()=>coat77(Object.assign(visualMats.ruby.clone(),{color:new T.Color(0x5c0812)}),{key:'ruby',f0:'.06',lod:'.5',more:p=>{p.vertexShader='varying vec3 rib78;\\n'+p.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nrib78=position;');p.fragmentShader='varying vec3 rib78;\\n'+p.fragmentShader.replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\\n{vec3 e=at77-cameraPosition;vec2 q=rib78.xy+e.xy/max(.35,abs(e.z))*.045;float r=smoothstep(.10,.55,abs(fract(q.x*30.)-.5)*2.),s=smoothstep(.30,.0,abs(fract(q.y*17.)-.5));diffuseColor.rgb*=.22+.70*r+.35*s;totalEmissiveRadiance*=.25+.45*r+1.1*s;}')}})\nconst shadows75=new Map()")
    R("tailBlade.material=tailBlade.material.clone()\n","")
    R("emissiveIntensity=braking?4.4:1.14","emissiveIntensity=braking?4.6:.20+.55*night75.value")
    # 터널 안에서는 출구 밖의 거리만 남긴다
    R("streetOpening(junction.visible,rx,ws,over,behind)","cityCut78.z=tun?-portal66-2:1e9;streetOpening(junction.visible,rx,ws,over,behind)")
    # 구조물
    R("const ground=group(scene),city=group(ground),marks=group(ground),blocks=group(ground),junction=group(ground),tunnel=group(ground)",J('struct.js')+"const ground=group(scene),city=group(ground),marks=group(ground),blocks=group(ground),junction=group(ground),tunnel=group(ground);tunnel.userData.grit=blocks.userData.grit=true")
    R("let o=new T.Mesh(g,mats.get(c));o.position.set(x,y,z)","let o=new T.Mesh(g,p.userData.grit&&c!==white&&c!==0xeeb842&&c!==0xffc27e&&c!==0x858589?grit78(c,{tile:c===0xcad4d7}):mats.get(c));o.position.set(x,y,z)")
    R("const deckSurface55=new T.MeshStandardMaterial({color:0x687581,roughness:.87})","const deckSurface55=grit78(0x8a8f92)")
    R("ghost.transparent=true;ghost.depthWrite=false","ghost.onBeforeCompile=part.material.onBeforeCompile;ghost.customProgramCacheKey=part.material.customProgramCacheKey;ghost.transparent=true;ghost.depthWrite=false")
    R("  program.uniforms.tint66={value:bounce66}\n","  program.uniforms.tint66={value:bounce66};program.uniforms.wall77=u77.wall77\n")
    R("program.vertexShader='varying vec3 ceiling66;\\n'+program.vertexShader.replace(","program.vertexShader='varying vec3 ceiling66,raw78;\\n'+program.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nraw78=position;').replace(")
    R("program.fragmentShader='varying vec3 ceiling66;uniform vec3 beacon66,tint66;\\n'","program.fragmentShader='varying vec3 ceiling66,raw78;uniform vec3 beacon66,tint66;'+GRIT78+'\\n'")
    R("    outgoingLight+=tint66*exp(-dot(delta66,delta66)*.012);","""    {float arc=atan(raw78.x+5.25,max(.01,raw78.y-3.69))*8.4;vec3 c=concrete78(vec2(raw78.z,arc),9.);
     // 천장에서 벽으로 흘러내린 물자국
     float wet=smoothstep(.44,.30,texture(wall77,vec3(raw78.z*.25,arc*.017+.1,3.)).g)*smoothstep(1.,8.,abs(arc));
     outgoingLight*=mix(vec3(1.),c*2.1,.32)*mix(1.,.72,wet)*(1.-.35*seam78(arc/4.2,.003));}
    outgoingLight+=tint66*exp(-dot(delta66,delta66)*.012);""")
    # 낮: 맑은 날의 채도와 따뜻한 햇빛
    R("color=mix(vec3(l),color,.94);","color=max(mix(vec3(l),color,1.20),0.);")
    R("useDusk?0xffb981:0xfff0dc","useDusk?0xffb981:0xffe7c4")
    return s
