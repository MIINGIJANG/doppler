"""개발판 77 · 실사에 가깝게: 실제 하늘 사진과 환경광, 구운 재질, 거리가 비치는 도장과 유리, 필름 색감, 자동 품질."""
from pathlib import Path
import base64,json,re
r=Path(__file__).parent
MIME=dict(jpg='image/jpeg',webp='image/webp')
def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(a[:100],s.count(a));s=s.replace(a,b)
    def cut(a,b,new):
        nonlocal s
        assert s.count(a)==1,(a[:80],s.count(a));i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
    J=lambda n:(r/n).read_text()
    src={f.stem:f'data:{MIME[f.suffix[1:]]};base64,'+base64.b64encode(f.read_bytes()).decode() for f in sorted((r/'maps').iterdir()) if f.suffix[1:] in MIME}
    a="r=new T.WebGLRenderer({antialias:true})\nr.toneMapping=T.NeutralToneMapping;r.toneMappingExposure=1.02;"
    R(a,"r=new T.WebGLRenderer({antialias:true})\n"+J('maps.js').replace('__MAPS__',json.dumps(src,separators=(',',':')))+"\n")
    # 차: 금속 가루가 든 바탕 위에 투명한 겉칠
    R("const wheelGeo=kit75('wheel').near.wheel",J('world.js')+J('car.js')+"const wheelGeo=kit75('wheel').near.wheel")
    i=s.index("finishes.set(color,reflect76(");j=s.index("\n",i);s=s[:i]+"finishes.set(color,paint77(color))"+s[j:]
    R("const wheelMat=new T.MeshStandardMaterial({vertexColors:true,roughness:.42,metalness:.28,envMapIntensity:1.1})","const wheelMat=wheel77")
    R("==='cabin'?cabin76:","==='cabin'?cabin77:");R("?clear76:","?clear77:")
    R("detail:new T.MeshStandardMaterial({color:0xffffff,roughness:.52,metalness:.05,vertexColors:true})","detail:new T.MeshStandardMaterial({color:0xffffff,roughness:.42,metalness:.0,vertexColors:true})")
    R("const pearl=()=>vehicle75('sedan',0xd3dbe5)","const pearl=()=>vehicle75('sedan',0xbfc6cc)")
    # 거리
    R("const core75=matte76(",J('street.js')+"const core75=matte76(")
    R("const wall75=matte76({color:0xffffff,vertexColors:true})","const wall75=matte76({color:0xffffff,vertexColors:true})",1)
    R("function prop75(name,x,y,z,o={}){for(const [g,geo] of Object.entries(kit75(name).near)){","const skin77=(name,g)=>g==='wall'&&walls77[name]||g==='trim'&&trim77||skins75[g]\nfunction prop75(name,x,y,z,o={}){for(const [g,geo] of Object.entries(kit75(name).near)){")
    R("put75(geo,skins75[g],x,y,z,g==='wall'?o:{...o,color:null})}}","put75(geo,skin77(name,g),x,y,z,g==='wall'?o:{...o,color:null})}}")
    R("{geo,mat:skins75[g],wall:g==='wall',items:[]}","{geo,mat:skin77(name,g),wall:g==='wall',items:[]}")
    R("batch.receiveShadow=mat===paving75||mat===wall75","batch.receiveShadow=mat===paving75||mat===trim77||Object.values(walls77).includes(mat)||mat===pane75;if(mat===ghostLeaf77)batch.customDepthMaterial=dapple77")
    R("color:palette75[Math.floor(rnd(11)*9)]","color:tone77(name,rnd(11))")
    R("put75(crown75,ghost75,","put75(crown75,ghostLeaf77,")
    R("if(mat!==ghost75)rearCity75.add(back)","if(mat!==ghost75&&mat!==ghostLeaf77)rearCity75.add(back)")
    R("palette75=[0xe6d6bb,0xa4523c,0xf2efe8,0x8fa6b4,0xcfae86,0x7f4a3a,0xdde5e8,0xc9b7a4,0x6f8790]","palette75=[0xd6cfc2,0x8d6450,0xe0dcd2,0xa7a49d,0xc8b79f,0x7d5748,0xcdc9c1,0xb4a48f,0x9aa0a3]")
    cut("pane75.onBeforeCompile=function(p,q){","pane75.customProgramCacheKey",J('pane.js'))
    R("const pane75=new T.MeshStandardMaterial({color:0x6f93ab,roughness:.12,metalness:.15,envMapIntensity:1.15,vertexColors:true})","const pane75=new T.MeshLambertMaterial({color:0xffffff,vertexColors:true})")
    cut("leaf75.onBeforeCompile=function(p,q){","leaf75.customProgramCacheKey",J('leaf.js'))
    cut("const leafMap75=(()=>{","const leaf75=","")
    R("const leaf75=new T.MeshStandardMaterial({color:0xffffff,roughness:.82,vertexColors:true,side:T.DoubleSide,envMapIntensity:.5,alphaToCoverage:true})","const leaf75=new T.MeshStandardMaterial({color:0xffffff,roughness:.92,vertexColors:true,side:T.DoubleSide,envMapIntensity:.45,alphaToCoverage:true})")
    # 보도와 차선, 노면
    i=s.index("const paving75=matte76({color:0xdcdcd6})");j=s.index("// 보도 판의 윗면만",i);s=s[:i]+"const paving75=matte76({color:0xffffff,map:maps77.walk,normalMap:maps77.walk_n});paving75.normalScale.set(.8,.8);paving75.customProgramCacheKey=()=>'walk77'\n"+s[j:]
    R("new T.MeshStandardMaterial({color,roughness:.62}),items.length)","line77(color),items.length)")
    R("for(const mat of [duskRoad,wet61]){\n mat.onBeforeCompile=track62\n mat.customProgramCacheKey=()=> 'lane62'",J('road.js')+"for(const mat of [duskRoad,wet61]){\n mat.map=mat.bumpMap=null\n mat.onBeforeCompile=road77\n mat.customProgramCacheKey=()=> 'road77'")
    R("  crossingPavement.userData.night=night\n","  night.map=night.bumpMap=null;night.onBeforeCompile=road77;night.customProgramCacheKey=()=>'road77';crossingPavement.userData.night=night\n")
    R("duskRoad.color.setHex(night47?0x6c7079:useDusk?0x8b8c99:0x92959b)","duskRoad.color.setHex(night47?0xe6eaf2:useDusk?0xf4efee:0xffffff)")
    R("wet61.color.setHex(night?0x465069:dusk?0x645f68:0x606a74)","wet61.color.setHex(night?0xd8dfee:dusk?0xeae4e6:0xeef1f4)")
    R("wet61.roughness=T.MathUtils.lerp(duskRoad.roughness,night?.19:.29,amount)","wet61.roughness=T.MathUtils.lerp(.8,.28,amount)")
    R("wet61.metalness=T.MathUtils.lerp(duskRoad.metalness,.19,amount)","wet61.metalness=0")
    R("bumpMap:tex,bumpScale:.015,roughness:.76,metalness:.018","bumpMap:tex,bumpScale:.015,roughness:.8,metalness:0")
    R("duskRoad.roughness=night47?.59:useDusk?.68:.79","duskRoad.roughness=.8")
    R("roughness:(c===0x6f9b55||c===0x508561)?.91:.47","roughness:(c===0x6f9b55||c===0x508561)?.91:.74")
    R('0xd6d6d0,corner+side*44','0x9d9a93,corner+side*44');R('0xd9cbb9,corner+k*3.38','0xa09a8f,corner+k*3.38');R('0xbcbdba,corner+side*44','0xa3a39f,corner+side*44')
    # 하늘
    R("uniform float strength,drift75,night75,cloud75;","uniform float strength,drift75,night75,cloud75;'+skyAt77+`")
    R(" fragmentShader:`varying vec3 ray;uniform vec3 zenith,horizon,solar;"," fragmentShader:'varying vec3 ray;uniform vec3 zenith,horizon,solar;")
    R("strength:{value:1}},\n vertexShader:`varying vec3 ray;","strength:{value:1},...Object.fromEntries(['sky77','turn77','photo77','top77','low77','gain77'].map(k=>[k,u77[k]]))},\n vertexShader:`varying vec3 ray;")
    cut(" // 도시 너머의 산줄기\n"," float up=max(d.y,0.);","")
    R("if(up>.012&&cloud75>0.){","if(photo77<.5&&up>.012&&cloud75>0.){")
    cut(" float turn75=atan(d.x,-d.z)/6.2831853+.5;\n"," c+=strength*vec3(",J('skyfrag.glsl'))
    R("(.19*pow(a,32.)+.54*pow(a,520.)+2.5*smoothstep(.99973,.99986,a))","(.10*pow(a,24.)+.45*pow(a,420.)+2.5*smoothstep(.99973,.99986,a))")
    R("rain?0xb8c6d1:dusk?0xf7bd92:0xd9e9f6)","rain?0xb9c2c9:dusk?0xe6b594:0xbfd2e4)")
    R("cloud75.value=night?.5:rain?0:","cloud75.value=night?.5:rain?.5:")
    R("sun.position.set(dusk?-13:night?34:-31,dusk?34:night?52:51,dusk?-58:night?-12:22)","sun.position.set(dusk?-15:night?34:-34,dusk?21:night?52:46,dusk?-58:night?-12:20)")
    # 빛
    R("function lighting62(",J('light.js')+"function lighting62(")
    R("const warmth60=adapt66(tun,exit,reduced)\n","const warmth60=adapt66(tun,exit,reduced),rain77=document.getElementById('driveView').dataset.weather==='rain'&&!tun\npace77Tick(live);mood77(night47,useDusk,rain77,tun,warmth60)\n")
    R("Math.sqrt(2150000/(W*H))","Math.sqrt(cap77()/(W*H))")
    R("sun.intensity=T.MathUtils.lerp(night47?.55:useDusk?2.9:3.35,.42,warmth60)","sun.intensity=T.MathUtils.lerp(night47?.35:rain77?.5:useDusk?3.6:5.4,.35,warmth60)")
    R("ambient.intensity=T.MathUtils.lerp(night47?.92:useDusk?1.45:1.12,2.35,warmth60)","ambient.intensity=T.MathUtils.lerp(night47?1.0:rain77?.7:useDusk?.42:.32,1.9,warmth60)")
    R("scene.environmentIntensity=T.MathUtils.lerp(night47?.36:useDusk?.80:.62,.36,warmth60)","scene.environmentIntensity=T.MathUtils.lerp(night47?3.4:rain77?1.05:useDusk?.95:.95,.34,warmth60)")
    R("sky76.value.setRGB(...(useDusk?[.36,.32,.38]:[.42,.47,.55])).multiplyScalar(scene.environmentIntensity*Math.PI)","sky76.value.setRGB(...(night47?[.050,.056,.085]:rain77?[.40,.43,.47]:useDusk?[.27,.25,.33]:[.27,.33,.43])).multiplyScalar(T.MathUtils.lerp(1,.3,warmth60)*Math.PI)")
    R("useDusk?0xffba84:0xfff0d8).lerp(amber60","useDusk?0xffb981:0xfff0dc).lerp(amber60")
    R("scene.fog.color.setHex(night47?0x202c4b:useDusk?0xe3a582:0xd8e8f5)","scene.fog.color.setHex(night47?0x1c2540:useDusk?0xc79f8c:0xb5c8da)")
    R("if(!tun&&dusk&&!rain)scene.fog.color.setHex(0xefb48f)","if(!tun&&dusk&&!rain)scene.fog.color.setHex(0xc9a18c)")
    # 경광등: 온 화면을 물들이지 않고 가까운 면만 짧게 비춘다
    R("(night?86:54+32*warmth)*envelope","(night?46:9+30*warmth)*envelope");R("new T.PointLight(0xff1421,0,19,1.55)","new T.PointLight(0xff1421,0,17,1.9)")
    R("(night47||tun?.94:useDusk?.72:.48)*(.17+.83*pulse)","(night47||tun?.50:useDusk?.30:.13)*(.10+.90*pulse)")
    R("outgoingLight=mix(vec3(.02,.20,.80),vec3(.16,.52,1.),edge76)+vec3(.20,.42,.62)*arrow76;","outgoingLight=mix(vec3(.005,.085,.50),vec3(.03,.20,.85),edge76)+vec3(.16,.32,.50)*arrow76;")
    R("diffuseColor.a=fade76*(.40+.42*edge76+.40*arrow76)","diffuseColor.a=fade76*(.34+.40*edge76+.38*arrow76)")
    # PC에서는 내비게이션 창이 덮는 만큼 장면을 왼쪽으로 옮겨 오른쪽 차로가 가리지 않게 한다
    R("const lift=globalThis.sceneLift76?.()??0;if(lift!==(cam.userData.lift??0)||lift&&(","const lift=globalThis.sceneLift76?.()??0,side77=globalThis.sceneShift77?.()??0;if(lift!==(cam.userData.lift??0)||side77!==(cam.userData.side??0)||(lift||side77)&&(")
    R("cam.userData.lift=lift;if(lift)cam.setViewOffset(W,H,0,lift,W,H)","cam.userData.lift=lift;cam.userData.side=side77;const k77=side77?1.16:1;if(lift||side77)cam.setViewOffset(W,H,W*(1-k77)/2+side77*k77,H*(1-k77)*.35+lift*k77,W*k77,H*k77)")
    # 거리 띠 찍기와 색 마무리
    R("r.render(scene,cam);g.drawImage(r.domElement,0,0,W,H)","if(!tun&&city.visible&&rx==null)strip77(look77)\nr.render(scene,cam);solid77();g.drawImage(r.domElement,0,0,W,H)")
    R("r.render(scene,mirror46)","r.render(scene,mirror46);solid77()")
    R("bloom76(g,W,H,night47?.72:tun?.5*warmth60:useDusk?.26:settings61.weather==='rain'?.3:.12)","if(pace77.level<3)bloom76(g,W,H,night47?.62:tun?.42*warmth60:useDusk?.30:settings61.weather==='rain'?.2:.10)\nfinish77(g,W,H)")
    R("const mirror46=new T.PerspectiveCamera",J('finish.js')+"const mirror46=new T.PerspectiveCamera")
    return s
