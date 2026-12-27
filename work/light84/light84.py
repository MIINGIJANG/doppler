"""개발판 84 · 빛: 밝기 그대로 그린 장면에 틈새 그늘을 얹는다."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(a[:110],s.count(a));s=s.replace(a,b)
    R("const rearPool=new Set();",(r/'post.js').read_text()+"const rearPool=new Set();")
    R("r.render(scene,cam);solid77();g.drawImage(r.domElement,0,0,W,H)","if(post84)post84(scene,cam,r.domElement.width,r.domElement.height);else{r.render(scene,cam);solid77()}\ng.drawImage(r.domElement,0,0,W,H)")
    R("  r.render(scene,mirror46);solid77()\n","  if(post84){r.setScissorTest(false);r.setViewport(0,0,W,H);post84Small(scene,mirror46,width,height,sw80,sh80)}else{r.render(scene,mirror46);solid77()}\n")
    R("const rearPool=new Set();","// 거울은 화면 왼쪽 아래에 작게 그린 뒤 옮긴다\nfunction post84Small(scene,cam,w,h,pw,ph){r.setViewport(0,0,w,h);r.setScissor(0,0,w,h);r.setScissorTest(true);post84(scene,cam,pw,ph,true)}\nconst rearPool=new Set();")
    # 예전에는 안개와 하늘을 색 보정 뒤의 밝기로 섞었다. 이제 보정 전에 섞으므로 같은 색이 나오게 되돌린 값을 쓴다
    undo="vec3 undo84(vec3 y){y=clamp(y,0.,.965);vec3 a=2.51-2.43*y,b=.03-.59*y;return (-b+sqrt(b*b+.56*a*y))/(2.*a)/.86;}"
    R(" gl_FragColor.rgb=mix(gl_FragColor.rgb,fogColor,fogFactor);"," gl_FragColor.rgb=HDR84?mix(gl_FragColor.rgb,undo84(pow(fogColor,vec3(2.2))),pow(fogFactor,1.30)):mix(gl_FragColor.rgb,fogColor,fogFactor);")
    R("T.ShaderChunk.fog_fragment=","T.ShaderChunk.fog_pars_fragment=T.ShaderChunk.fog_pars_fragment.replace('#ifdef USE_FOG',`#ifdef USE_FOG\n#ifdef TONE_MAPPING\n const bool HDR84=false;\n#else\n const bool HDR84=true;\n#endif\n"+undo+"`)\nT.ShaderChunk.fog_fragment=")
    R(" gl_FragColor=vec4(c,1.);\n #include <colorspace_fragment>\n }`"," gl_FragColor=vec4(SKYOUT(c),1.);\n #include <colorspace_fragment>\n }`")
    R("fragmentShader:'varying vec3 ray;uniform vec3 zenith,horizon,solar;","fragmentShader:'"+undo+"\\n#ifdef TONE_MAPPING\\n#define SKYOUT(c) c\\n#else\\n#define SKYOUT(c) undo84(c)\\n#endif\\nvarying vec3 ray;uniform vec3 zenith,horizon,solar;")
    # 유리와 길 안내 띠는 밝기 그대로 섞일 때의 비침에 맞춘다
    R("roughness:.12,transparent:true,opacity:.42","roughness:.12,transparent:true,opacity:.17")
    R("outgoingLight=mix(vec3(.005,.085,.50),vec3(.03,.20,.85),edge76)+vec3(.16,.32,.50)*arrow76;","outgoingLight=mix(vec3(.004,.12,.42),vec3(.015,.26,.86),edge76)+vec3(.10,.40,.62)*arrow76;")
    R("diffuseColor.a=fade76*(.20+.44*edge76+.42*arrow76)","diffuseColor.a=fade76*(.15+.40*edge76+.44*arrow76)")
    return s
