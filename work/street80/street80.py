"""개발판 80 · 가장 크게 보이는 것부터: 낮 햇빛과 푸른 그늘, 길 위로 떨어지는 그림자, 맨홀과 빗물받이, 스스로 낮추는 화질."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(a[:110],s.count(a));s=s.replace(a,b)
    J=lambda n:(r/n).read_text()
    # 해: 왼쪽 뒤에서 비스듬히. 건물과 나무 그림자가 길에 사선으로 떨어진다
    R("night?34:-14,dusk?21:night?52:30,dusk?-58:night?-12:31)","night?34:-21,dusk?21:night?52:33,dusk?-58:night?-12:24)")
    R("night47?.35:rain77?.5:useDusk?3.6:5.4","night47?.35:rain77?.5:useDusk?3.6:7.0")
    R("useDusk?0xffb981:0xffe0b4","useDusk?0xffb981:0xffe2ba")
    R("useDusk?.42:.32,1.9,","useDusk?.42:.34,1.9,")
    R("useDusk?0xc8d2f4:0xe6f0ff","useDusk?0xc8d2f4:0xbcd6ff")
    R("rain77?1.05:useDusk?.95:.95","rain77?1.05:useDusk?.95:.96")
    R("[.27,.25,.33]:[.27,.33,.43]","[.27,.25,.33]:[.195,.262,.385]")
    R("useDusk?0xc79f8c:0xc9c9c0","useDusk?0xc79f8c:0xb9c8d6")
    R("dusk?0xe6b594:0xd6d2c4","dusk?0xe6b594:0xc9d8e4")
    # 그림자가 닿는 길을 더 멀리까지
    R("{left:-47,right:47,top:25,bottom:-25,near:2,far:140}","{left:-62,right:62,top:31,bottom:-31,near:2,far:170}")
    # 길 가장자리
    R("  roughnessFactor*=mix(1.,.80,smoothstep(14.,80.,away77));","  roughnessFactor*=mix(1.,.80,smoothstep(14.,80.,away77));\n"+J('road80.glsl'))
    # 잎과 외장 부재는 화면에서 가장 넓게 겹쳐 그려진다. 반사 환경을 읽지 않는 가벼운 재질로 바꾸고 하늘빛을 직접 더한다
    R("const leaf75=new T.MeshStandardMaterial({color:0xffffff,roughness:.92,vertexColors:true,side:T.DoubleSide,envMapIntensity:.45,alphaToCoverage:true})","const leaf75=new T.MeshLambertMaterial({color:0xffffff,vertexColors:true,side:T.DoubleSide,alphaToCoverage:true})")
    R("p.uniforms.leafMap75={value:maps77.leaf}\n","p.uniforms.leafMap75={value:maps77.leaf};p.uniforms.sky76=sky76;p.fragmentShader='uniform vec3 sky76;\\n'+p.fragmentShader.replace('#include <lights_fragment_maps>','#include <lights_fragment_maps>\\nirradiance+=sky76*(.82+.40*inverseTransformDirection(normal,viewMatrix).y);')\n")
    R("const trim77=stone77(1,{key:'trim',lift:'1.35',bump:'.35'})","const trim77=stone77(1,{key:'trim',lift:'1.35',bump:null,flat:true})")
    R("  .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>\n   {vec2 b=texture(wallN77","  .replace(o.flat?'//none80':'#include <normal_fragment_maps>',`#include <normal_fragment_maps>\n   {vec2 b=texture(wallN77")
    # 겹쳐 그리기 줄이기: 앞의 나무를 먼저, 길바닥은 건물 다음에. 작은 거울 속 나무는 잎 판을 하나 걸러 그린다
    R("{batch.renderOrder=.5;back.renderOrder=.5}","{batch.renderOrder=-.5;back.renderOrder=-.5;if(batch.userData.lite){batch.userData.lite.renderOrder=-.4;back.geometry=batch.userData.lite.geometry}}")
    # 거울은 달리는 동안 두 장에 한 번 새로 그리고 그 사이는 앞 장을 보여 준다
    R("  r.setViewport(0,0,width,height);r.setScissor(0,0,width,height);r.setScissorTest(true)\n  r.shadowMap.autoUpdate=false\n  r.render(scene,mirror46);solid77()\n","  const sh80=Math.round(height*pixels),sw80=Math.round(width*pixels),fresh80=!live||mirror80.width!==sw80||mirror80.height!==sh80||(mirror80.turn^=1)\n  if(fresh80){\n  r.setViewport(0,0,width,height);r.setScissor(0,0,width,height);r.setScissorTest(true)\n  r.shadowMap.autoUpdate=false\n  r.render(scene,mirror46);solid77()\n  if(mirror80.width!==sw80||mirror80.height!==sh80){mirror80.width=sw80;mirror80.height=sh80}\n  mirror80.getContext('2d').drawImage(r.domElement,0,r.domElement.height-sh80,sw80,sh80,0,0,sw80,sh80)}\n")
    R("  const sh=Math.round(height*pixels)\n  g.drawImage(r.domElement,0,r.domElement.height-sh,Math.round(width*pixels),sh,0,0,width,height)","  g.drawImage(mirror80,0,0,width,height)")
    R("const mirror46=new T.PerspectiveCamera","const mirror80=document.createElement('canvas');mirror80.turn=0\nconst mirror46=new T.PerspectiveCamera")
    # 잎 색: 실제 나뭇잎처럼 채도를 낮추고 윗면에 하늘빛을 조금 섞는다
    R("diffuseColor.rgb*=mix(.66,1.42,smoothstep(.16,.52,leaf.g));","diffuseColor.rgb*=mix(.66,1.42,smoothstep(.16,.52,leaf.g));{float l80=dot(diffuseColor.rgb,vec3(.25,.62,.13));diffuseColor.rgb=mix(vec3(l80)*vec3(1.02,1.,.94),diffuseColor.rgb,.60)*1.04;}")
    # 화질 조절
    a=s.index("// 기기가 버거워하면 해상도");b=s.index("const cap77=",a);s=s[:a]+J('pace80.js')+s[b:]
    R("[2150000,1350000,850000,520000][pace77.level]","2150000")
    R("Math.min(dpr,Math.max(1,Math.min(2,Math.sqrt(cap77()/(W*H)))))","Math.min(dpr,Math.max(1,Math.min(2,Math.sqrt(cap77()/(W*H)))))*scale80()")
    return s
