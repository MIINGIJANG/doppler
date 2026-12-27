"""개발판 76 · 낮은 시점, 거리가 비치는 차체와 유리, 노면과 하늘, 밤 장면과 빛 번짐."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(a[:90],s.count(a));s=s.replace(a,b)
    # 시점: 지평선과 거리가 보이도록 낮춘다. 고가 앞에서는 예전처럼 높이 올라간다
    R("const back=10.4+compact*2.55+bridgeFrame*(10.3+compact*2.35);","const back=9.7+compact*2.0+bridgeFrame*(11.0+compact*2.9);")
    R("high58=7.8+compact*.31+bridgeFrame*(3.4+compact*.70)","high58=4.75+compact*.25+bridgeFrame*(6.45+compact*.76)")
    R("const low58=5.15+Math.min(.38,compact*.22)","const low58=4.35+Math.min(.38,compact*.22)")
    R("cameraAhead.set(0,.53+bridgeFrame*2.45,-6.18-bridgeFrame*1.75)","cameraAhead.set(0,1.18+bridgeFrame*1.8,-9.2+bridgeFrame*1.27)")
    # 반사와 빛 번짐
    R("const wheelGeo=kit75('wheel').near.wheel",(r/'look.js').read_text()+"const wheelGeo=kit75('wheel').near.wheel")
    R("finishes.set(color,new T.MeshPhysicalMaterial({color,roughness:.36,metalness:.12,clearcoat:1,clearcoatRoughness:.05,envMapIntensity:1.05,vertexColors:true}))","finishes.set(color,reflect76(new T.MeshPhysicalMaterial({color,roughness:.34,metalness:.18,clearcoat:1,clearcoatRoughness:.04,envMapIntensity:1.05,vertexColors:true}),'.05','.9','p'))")
    R("r.render(scene,cam);g.drawImage(r.domElement,0,0,W,H)","r.render(scene,cam);g.drawImage(r.domElement,0,0,W,H)\nbloom76(g,W,H,night47?.72:tun?.5*warmth60:useDusk?.26:settings61.weather==='rain'?.3:.12)")
    R("const warmth60=adapt66(tun,exit,reduced)","const warmth60=adapt66(tun,exit,reduced)\nstreet76.meters.value=mx;street76.night.value=night47?1:useDusk?.45:0;street76.day.value=night47?.04:useDusk?.6:1;street76.tun.value=warmth60>.5?1:0")
    # 실내가 보이는 유리와 밝은 줄 등화
    R("const skin=g=>g==='paint'?paint75(color):","const skin=g=>g==='cabin'?cabin76:g==='led'?led76:g==='glass'&&k.near.cabin&&p.userData.nearing76?clear76:g==='paint'?paint75(color):")
    R("for(const [set,list,on] of [[k.near,near,true],[k.far,far,false]])for(const [g,geo] of Object.entries(set)){","for(const [set,list,on] of [[k.near,near,true],[k.far,far,false]])for(const [g,geo] of Object.entries(set)){p.userData.nearing76=on;")
    R("p.add(m);list.push(m)\n }","p.add(m);list.push(m)\n  if(g==='led')m.onBeforeRender=()=>{const b=p.getObjectByName('visual-ruby').material.emissiveIntensity;led76.emissiveIntensity=.9+b*.75+street76.night.value*1.5}\n }")
    # 건물 2종을 더한 여덟 칸, 간판 불빛, 창 안쪽 깊이
    R("bark:metal75}","bark:metal75,neon:neon76}")
    R("const LOTS75=['brick','retail','fins','homes','terrace','curtain']","const LOTS75=['brick','retail','fins','homes','terrace','curtain','arcade','tower']")
    R("k=(n*5+(s>0?2:0)+(n%4===3?1:0))%6","k=(n*3+(s>0?4:1)+(n%5===2?2:0))%8")
    R("palette75=[0xe9dcc6,0xb9694f,0xf1efe9,0xa9b9c3,0xd9c3a5,0xc98f6b,0xdfe4e6]","palette75=[0xe6d6bb,0xa4523c,0xf2efe8,0x8fa6b4,0xcfae86,0x7f4a3a,0xdde5e8,0xc9b7a4,0x6f8790]")
    R("palette75[Math.floor(rnd(11)*7)]","palette75[Math.floor(rnd(11)*9)]")
    i=s.index("pane75.onBeforeCompile=function(p,q){");j=s.index("pane75.customProgramCacheKey",i);s=s[:i]+(r/'pane.js').read_text()+s[j:]
    R("const metal75=new T.MeshStandardMaterial({color:0xffffff,roughness:.5","""const neon76=new T.MeshStandardMaterial({color:0xffffff,roughness:.45,vertexColors:true})
neon76.onBeforeCompile=function(p,q){T.Material.prototype.onBeforeCompile.call(this,p,q);p.uniforms.night75=night75;p.fragmentShader='uniform float night75;\\n'+p.fragmentShader.replace('#include <emissivemap_fragment>','totalEmissiveRadiance+=vColor.rgb*(.10+1.25*night75);')}
neon76.customProgramCacheKey=()=>'neon76'
const metal75=new T.MeshStandardMaterial({color:0xffffff,roughness:.5""")
    # 잎: 바람에 흔들리고 햇빛이 비친다
    R("  hue75=0.;\n","  hue75=0.;\n  {float s76=transformed.y*.35;transformed.x+=.035*s76*sin(time76*1.7+position.x*2.1+position.z*1.3);transformed.z+=.03*s76*cos(time76*1.3+position.y*1.9);}\n")
    R("p.vertexShader='varying float hue75;\\n'+p.vertexShader","p.uniforms.time76=time76;p.uniforms.sun76=sun76;p.vertexShader='varying float hue75;varying vec3 at76;uniform float time76;\\n'+p.vertexShader.replace('world61=modelMatrix*world61;','world61=modelMatrix*world61;at76=world61.xyz;')")
    R("p.fragmentShader='varying float hue75;uniform sampler2D leafMap75;\\n'+p.fragmentShader","p.fragmentShader='varying float hue75;varying vec3 at76;uniform vec4 sun76;uniform sampler2D leafMap75;\\n'+p.fragmentShader.replace('#include <emissivemap_fragment>','{vec3 e76=normalize(at76-cameraPosition);totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.05,1.,.45)*sun76.w*(.16+1.1*pow(max(dot(e76,sun76.xyz),0.),3.));}')")
    R("const night75={value:0}","const night75={value:0},time76={value:0},sun76={value:new T.Vector4(0,1,0,0)}")
    R("street76.meters.value=mx;","street76.meters.value=mx;time76.value=reduced?0:(live?t:mx*.06);{const q=sky62.material.uniforms.solar.value;sun76.value.set(q.x,q.y,q.z,(night47?0:useDusk?.9:.55)*(1-warmth60))};")
    # 밤: 회색 구름 대신 짙은 남색 하늘과 도시 불빛, 갈색이던 가로등 빛은 전구색으로
    R("night?0x061127:rain?0x627789:dusk?0x454876:0x428cd0","night?0x050b1e:rain?0x627789:dusk?0x39508a:0x3b86d2")
    R("night?0x1b2b46:rain?0xb8c6d1:dusk?0xffaa72:0xd8e8f5","night?0x27365c:rain?0xb8c6d1:dusk?0xf7bd92:0xd9e9f6")
    R("sky.cloud75.value=night?.22:rain?0:dusk?.62:1","sky.cloud75.value=night?.5:rain?0:dusk?.8:1")
    R("vec3 lit=mix(horizon,vec3(1.),.62)*mix(.80,1.09,clamp((f-g)*5.+.5,0.,1.));","vec3 lit=mix(mix(horizon,vec3(1.),.62)*mix(.80,1.09,clamp((f-g)*5.+.5,0.,1.)),mix(zenith,horizon,.55)*mix(.9,1.5,clamp((f-g)*4.+.5,0.,1.)),smoothstep(.2,1.,night75));if(night75>.5&&night75<1.)lit=mix(vec3(.50,.42,.56),vec3(1.,.72,.52),clamp((f-g)*6.+.45,0.,1.));")
    R("vec3 c=mix(horizon,zenith,1.-exp(-max(d.y,0.)*4.3));","""vec3 c=mix(horizon,zenith,1.-exp(-max(d.y,0.)*mix(4.3,3.1,step(.5,night75))));
 // 도시 불빛이 낮은 하늘을 물들이고, 맑은 곳에는 별이 보인다
 c+=vec3(.30,.19,.12)*smoothstep(1.,1.3,night75)*exp(-max(d.y,0.)*9.);
 if(night75>1.&&d.y>.12){vec2 s=d.xz/(d.y+.3)*46.;float h=hash75(floor(s));c+=vec3(.85,.9,1.)*step(.982,h)*smoothstep(.34,.0,length(fract(s)-.5))*(h-.98)*42.*smoothstep(.12,.4,d.y);}
 // 도시 너머의 산줄기
 float hill75=atan(d.x,-d.z);float ridge=.052+.040*noise75(vec2(hill75*5.+3.,1.))+.018*noise75(vec2(hill75*17.,4.));
 c=mix(c,mix(horizon,zenith,.38)*mix(.93,.55,step(1.,night75)),smoothstep(ridge+.003,ridge-.003,d.y)*(1.-smoothstep(.02,-.04,d.y))*.75);""")
    R("vec3(1.,.72,.40)*on*night75*.20*smoothstep(-.01,.02,d.y)","mix(vec3(1.,.72,.40),vec3(.8,.9,1.),step(.6,b.y))*on*night75*.34*smoothstep(-.01,.02,d.y)")
    R("new T.Color(night47?0x17253f:0xd8e8f5)","new T.Color(night47?0x1a2543:0xd8e8f5)")
    R("scene.fog.color.setHex(night47?0x17253f:useDusk","scene.fog.color.setHex(night47?0x202c4b:useDusk")
    R("if(!tun&&dusk&&!rain)scene.fog.color.setHex(0xf4b48a)","if(!tun&&dusk&&!rain)scene.fog.color.setHex(0xefb48f)")
    R("duskRoad.color.setHex(night47?0x70757f:useDusk?0x9a96a2:0x94969a)","duskRoad.color.setHex(night47?0x6c7079:useDusk?0x8b8c99:0x92959b)")
    R("night47?.81:useDusk?1.75:1.12,2.7","night47?.92:useDusk?1.45:1.12,2.35")
    R("night47?0x6c7391:useDusk?0x997676:0xc4beb2","night47?0x6c7391:useDusk?0x8d7c80:0xc4beb2")
    R("useDusk?0xffb070:0xfff0d8).lerp(amber60","useDusk?0xffba84:0xfff0d8).lerp(amber60")
    R("patch62(halos62,x,6.27,z,3.3,3.3,0xffcc77,strength*.74)","patch62(halos62,x,6.27,z,2.9,2.9,0xffdfae,strength*.8)")
    R("patch62(pools62,x-side*1.75,.053,z,11.6,17,0xffad50,strength*(rain?.23:.135))","patch62(pools62,x-side*1.75,.053,z,13,19,0xffd3a0,strength*(rain?.17:.125))")
    R("patch62(pools62,x-side*.63,.056,z+3.8,.83,10,0xffba66,.31*strength)","patch62(pools62,x-side*.63,.056,z+3.8,.83,12,0xffd9a8,.34*strength)")
    # 터널: 갈색 한 가지 대신 밝은 회백색 벽, 전구색 등, 푸른 안내 띠
    R("amber60=new T.Color(0xffbc71),bounce60=new T.Color(0xc58658),haze60=new T.Color(0xb19273),deep60=new T.Color(0x392b28)","amber60=new T.Color(0xffe6c8),bounce60=new T.Color(0xa9a19a),haze60=new T.Color(0xb9b6b1),deep60=new T.Color(0x33363d)")
    R("const dark=new T.Color(0x45382e),glow=new T.Color(0xff9b32)","const dark=new T.Color(0x4b5058),glow=new T.Color(0xffd6a0)")
    R("new T.MeshBasicMaterial({color:0xffdc94}),tunnelDiffusers","new T.MeshBasicMaterial({color:0xfff3da}),tunnelDiffusers")
    R("0xffab42,.5)","0xffe0b4,.55)");R("0xff942a,.072)","0xffdcb0,.085)")
    R("tunnelBoxes(new T.MeshStandardMaterial({color:0x737d89,roughness:.91}),tunnelSeams);","""tunnelBoxes(new T.MeshStandardMaterial({color:0x7d8894,roughness:.6}),tunnelSeams);
{const strip=[],exit=[],plate=[];for(let j=-29;j<=31;j++)for(const side of [-1,1]){const x=-5.25+side*10.76;strip.push([x-side*.03,3.80,-8*j,.05,.075,8]);if(j%4===0){plate.push([x-side*.05,2.55,-8*j+2,.05,.62,1.5]);exit.push([x-side*.08,2.55,-8*j+2,.02,.46,1.3])}}
 tunnelBoxes(new T.MeshBasicMaterial({color:0x6fc4ff}),strip);tunnelBoxes(new T.MeshStandardMaterial({color:0x27323b,roughness:.6}),plate);tunnelBoxes(new T.MeshBasicMaterial({color:0x2fd08a}),exit)}""")
    # 안내 경로: 가장자리가 밝은 유리 띠와 앞으로 흐르는 화살
    R("const ribbon=new T.Mesh(ribbonGeo,new T.MeshBasicMaterial({vertexColors:true,transparent:true,depthWrite:false,side:T.DoubleSide}))",(r/'route.js').read_text())
    # 노면: 큰 얼룩과 메운 자국, 멀리 갈수록 하늘이 비치는 결
    R("diffuseColor.rgb*=1.-.145*trail62;",(r/'road.glsl').read_text())
    # 차체 움직임: 감속하면 앞이 숙고, 굽은 길에서 살짝 기운다. 바퀴는 그대로 있다
    R("tailBlade.material.emissiveIntensity=braking?4.4:1.14","""tailBlade.material.emissiveIntensity=braking?4.4:1.14
{const x76=paths?.key?.myX,a76=live&&x76&&t>.3?Math.max(-4,Math.min(3,(x76(t+.15)-2*x76(t)+x76(t-.15))/.0225)):0
 for(const list of [ego.userData.near75,ego.userData.far75])for(const m of list){m.rotation.x=reduced?0:a76*.0052;m.rotation.z=reduced?0:curve61.value.x*5.5;m.position.y=reduced?0:.0016*Math.sin(mx*1.9)*Math.min(1,speed/30)}}""")
    R(" lamp.emissiveIntensity=.68+3.6*brake"," lamp.emissiveIntensity=.68+3.6*brake\n if(!obj.userData.far45)for(const m of obj.userData.near75)m.rotation.x=reduced?0:-.013*brake*Math.min(1,Math.abs(q.brake64??1))")
    R("scene.environmentIntensity=T.MathUtils.lerp(night47?.28:","scene.environmentIntensity=T.MathUtils.lerp(night47?.36:")
    R("const pearl=()=>vehicle75('sedan',0xe9eef4)","const pearl=()=>vehicle75('sedan',0xd3dbe5)")
    # 멀리 있는 나무는 잎 판을 절반만, 대신 크게 그린다
    R("function prop75(name,x,y,z,o={}){for(const [g,geo] of Object.entries(kit75(name).near))put75(geo,skins75[g],x,y,z,g==='wall'?o:{...o,color:null})}",(r/'thin.js').read_text())
    R("tree:o.tree,paving:!!o.paving","tree:o.tree,lod:o.lod,paving:!!o.paving")
    R("for(const {m,z:center,half,tree,paving,color} of records){","for(const {m,z:center,half,tree,paving,color,lod} of records){\n   const deep76=center+base<-58,near76=!lod||(lod==='far')===deep76")
    R("if(center-half<near){if(color)","if(center-half<near&&near76){if(color)")
    R("if(rear&&center+half>mid){if(color)","if(rear&&center+half>mid&&lod!=='near'){if(color)")
    # 하늘은 맨 나중에, 비어 있는 자리만 칠한다
    R("sky62.renderOrder=-20","sky62.renderOrder=40")
    R("for(int i=0;i<5;i++){v+=a*noise75(p)","for(int i=0;i<4;i++){v+=a*noise75(p)")
    # 벽과 보도처럼 거친 면은 가벼운 재질로 그린다. 하늘빛은 한 가지 값으로 더한다
    R("const wall75=new T.MeshStandardMaterial({color:0xffffff,roughness:.86,vertexColors:true})",(r/'matte.js').read_text()+"const wall75=matte76({color:0xffffff,vertexColors:true})")
    R("const trim75=new T.MeshStandardMaterial({color:0xffffff,roughness:.62,vertexColors:true})","const trim75=matte76({color:0xffffff,vertexColors:true})")
    R("const core75=new T.MeshStandardMaterial({color:0xffffff,roughness:1,vertexColors:true,envMapIntensity:.3})","const core75=matte76({color:0xb0b0b0,vertexColors:true})")
    R("const metal75=new T.MeshStandardMaterial({color:0xffffff,roughness:.5,metalness:.2,vertexColors:true})","const metal75=matte76({color:0xe4e4e4,vertexColors:true})")
    R("const paving75=new T.MeshStandardMaterial({color:0xdcdcd6,roughness:.88})","const paving75=matte76({color:0xdcdcd6})")
    R("scene.fog.near=night47?78:94","sky76.value.setRGB(...(useDusk?[.36,.32,.38]:[.42,.47,.55])).multiplyScalar(scene.environmentIntensity*Math.PI)\nscene.fog.near=night47?78:94")
    return s
