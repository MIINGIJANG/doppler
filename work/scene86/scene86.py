"""개발판 86 · 거리와 차 다듬기: 유리의 햇빛, 짙은 도장, 비 웅덩이."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(a[:110],s.count(a));s=s.replace(a,b)
    # 유리의 햇빛은 겉칠 계산의 작은 점 하나만 남긴다
    R("const clear77=coat77(new T.MeshStandardMaterial({color:0x0a1012,roughness:.2,","const clear77=coat77(new T.MeshStandardMaterial({color:0x0a1012,roughness:.85,")
    # 짙은 색 도장은 한낮 햇빛에서 분홍으로 바래지 않게 바탕을 낮춘다
    R("const c=new T.Color(color),h={};c.getHSL(h);const solid=h.l>.85||h.s>.5","const c=new T.Color(color),h={};c.getHSL(h);const solid=h.l>.85||h.s>.5;color=rich86(color)")
    R("mix(diffuseColor.rgb,vec3(.20,.185,.165),dust79*.42)","mix(diffuseColor.rgb,diffuseColor.rgb*.55+vec3(.034,.031,.027),dust79*.62)")
    R("const finishes=new Map()","// 짙은 색은 한낮에도 바래지 않게 바탕을 낮춘다(선형 밝기 기준)\nfunction rich86(color){const c=new T.Color(color),h={};c.getHSL(h);return h.s>.6&&h.l>.10&&h.l<.6?c.setHSL(h.h,Math.min(1,h.s*1.12),h.l*.52):color}\nconst finishes=new Map()")
    R(":new T.MeshStandardMaterial({color,roughness:.55,envMapIntensity:1})\n m.onBeforeCompile",":new T.MeshStandardMaterial({color:rich86(color),roughness:.55,envMapIntensity:1})\n m.onBeforeCompile")
    # 비 웅덩이: 가장자리를 부드럽게, 멀리서는 고르게 젖은 길로 보이게 한다
    R("float pool77=wet77*smoothstep(.40,.60,l77.b+.12*(texture2D(lane77,q77/vec2(31.,47.)).r-.5));","float pool77=wet77*mix(smoothstep(.36,.74,l77.b+.12*(texture2D(lane77,q77/vec2(31.,47.)).r-.5)),.30,smoothstep(16.,60.,away77));")
    R("  roughnessFactor*=mix(1.,.80,smoothstep(14.,80.,away77));","  roughnessFactor*=mix(1.,.80,smoothstep(14.,80.,away77));\n"+(r/'road86.glsl').read_text())
    R("uniform sampler2D road77,roadN77,lane77;'+world77","uniform sampler2D road77,roadN77,lane77;uniform float open86;'+world77")
    R("Object.assign(program.uniforms,{meters62:distance62,road77:u77.road77,roadN77:u77.roadN77,","Object.assign(program.uniforms,{open86,meters62:distance62,road77:u77.road77,roadN77:u77.roadN77,")
    R("const curve61={value:new T.Vector4()}","const curve61={value:new T.Vector4()},open86={value:1}")
    R("mood79.v=rx==null?1:over?4:2;","mood79.v=rx==null?1:over?4:2;open86.value=rx==null?1:0;")
    # 한낮 그늘이 남색으로 물들지 않게 하늘빛의 푸른 기를 덜어 낸다
    R(":[.195,.262,.385])).multiplyScalar",":[.222,.262,.328])).multiplyScalar")
    R("useDusk?0xc8d2f4:0xbcd6ff)","useDusk?0xc8d2f4:0xccdcf6)")
    return s
