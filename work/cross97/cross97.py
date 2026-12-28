"""개발판 97 · 교차로 모서리와 옆길 끝: 보도블록, 점자블록, 화분, 그림자, 가까이서 본 뒷줄 건물."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b):
        nonlocal s
        assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
    R("// Continuous side-street sidewalks and corner facades.\n",(r/'cross97.js').read_text()+"// Continuous side-street sidewalks and corner facades.\n")
    R(" box(junction,0x9d9a93,corner+side*44,.032,dir*9.47,88,.135,3.86)\n"," pave97(corner+side*44,.032,dir*9.47,88,.135,3.86)\n")
    R("  box(junction,0xa09a8f,corner+k*3.38,.061,11.48*s,6.78,.13,7.72)\n","  pave97(corner+k*3.38,.061,11.48*s,6.78,.13,7.72)\n")
    R("  box(junction,0xe1c482,corner+k*.37,.134,8.97*s,.56,.024,2.2)\n  box(junction,0xe1c482,corner+k*1.55,.134,8.02*s,2.32,.024,.47)\n","  tactile97(corner+k*.62,.128,8.97*s,.60,2.4);tactile97(corner+k*2.12,.128,8.07*s,2.4,.60)\n")
    R("   box(junction,0x899599,x,.29,z,1.24,.58,1.23)\n   crossProp75('shrub',x,.52,z,{turn:Math.PI/2,scale:[.86,.8,.40]})\n","   if(m>0){crossProp75('planter',x-.64*k,.10,z,{turn:Math.PI/2});for(const q of [-1,1])crossProp75('shrub',x-.64*k+q*1.1,.22,z,{turn:Math.PI/2,scale:[.86,.9,.7]})}\n")
    # 모서리에 놓였던 납작한 원판은 없앤다
    R("  const island=mesh(junction,new T.CylinderGeometry(1,1.06,.18,20),0x9ca398,x,.19,z)\n  island.scale.set(1.77,1,1.08)\n  crossProp75('shrub',x,.24,z,{turn:Math.PI/2,scale:[1.3,.8,.82]})\n","")
    R("  b.receiveShadow=wall;junction.add(b)\n","  b.receiveShadow=wall;b.castShadow=cast97(mat);junction.add(b)\n")
    # 뒷줄 건물: 가까이서는 창틀, 창 위 그늘, 블라인드, 벽의 얼룩이 보인다
    R("vec2 cell78=vec2(floor(g78),floor(y78));float fine78=","vec2 cell78=vec2(floor(g78),floor(y78)),in97=vec2(fract(g78),fract(y78));float fine78=")
    R("  diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.10,.095,.09),shop78*open78);\n",(r/'wall97.glsl').read_text()+"  diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.10,.095,.09),shop78*open78);\n")
    R("Object.assign(p.uniforms,{sky76,night75})\n p.vertexShader='varying vec3 spot78,face78,size78;","Object.assign(p.uniforms,{sky76,night75,wall77:u77.wall77})\n p.vertexShader='varying vec3 spot78,face78,size78;")
    R(" p.fragmentShader='varying vec3 spot78,face78,size78;varying float seed78;"," p.fragmentShader='precision highp sampler2DArray;uniform sampler2DArray wall77;varying vec3 spot78,face78,size78;varying float seed78;")
    return s
