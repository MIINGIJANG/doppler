"""개발판 79 · 대구 거리: 길마다 다른 상가와 아파트, 히말라야시다, 모노레일, 산자락 불빛, 늦은 오후 햇빛과 젖은 밤길."""
from pathlib import Path
import base64,json
r=Path(__file__).parent
def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(a[:110],s.count(a));s=s.replace(a,b)
    J=lambda n:(r/n).read_text()
    # 바늘잎 그림
    i=s.index('src77={');s=s[:i+7]+'needle:'+json.dumps('data:image/webp;base64,'+base64.b64encode((r/'maps/needle.webp').read_bytes()).decode())+','+s[i+7:]
    R("leaf:{c:1,clamp:1}})","leaf:{c:1,clamp:1},needle:{c:1,clamp:1}})");R("k==='leaf'?2:8","k==='leaf'||k==='needle'?2:8")
    # 길 분위기: 1 달구벌대로(고층과 히말라야시다), 2 번화가(교차로), 4 모노레일이 지나는 상가 길(고가도로)
    R("const LOTS75=['brick','retail','fins','homes','terrace','curtain','arcade','tower']","const LOTS75=['brick','retail','fins','homes','terrace','curtain','arcade','tower'],mood79={v:1},LOTS79={1:['homes','terrace','curtain','arcade','tower','homes','fins','arcade'],2:['arcade','retail','terrace','brick','arcade','terrace','retail','fins'],4:['brick','arcade','retail','brick','terrace','retail','arcade','homes']}")
    a=s.index("   const n=(j+4)/2,k=(n*3+(s>0?4:1)");b=s.index("  }else{\n   const t={half:1.4,at:z,tree:{side:s,inner:s*x+1.16}}",a)
    s=s[:a]+"""   const n=(j+4)/2,stop=j===10&&s>0||j===26&&s<0
   for(const M of [1,2,4]){
    const k=(n*3+(s>0?4:1)+(n%5===2?2:0)+M)%8,name=LOTS79[M][k],h=kit75(name).height,at={at:z,half:7.63,mood:M}
    prop75(name,x+s*7.45,0,z,{...at,turn:face,color:tone77(name,rnd(11+M))})
    put75(cube,ghost75,x+s*(7.45+5.95),h/2-.2,z,{...at,scale:[10.7,h-.4,13.5],cast:true})
    if(stop&&M!==2)continue
    const cone=M===1&&rnd(23)<.78,tall=!cone&&(M===2||rnd(23)>.9),kind=cone?'cedar':tall?'tree_tall':'tree_round',grow=(cone?.86:.92)+rnd(25)*.20,tree={side:s,inner:s*tx-(tall?1.2:cone?2.1:1.95)*grow},t={...at,tree}
    prop75(kind,tx,0,z,{...t,turn:rnd(5)*6.28,scale:[grow,grow*(.95+.12*rnd(6)),grow]})
    put75(crown75,ghostLeaf77,tx,(cone?5.1:tall?4.7:4.25)*grow,z,{...t,scale:cone?[1.3*grow,3.6*grow,1.3*grow]:tall?[1.15*grow,2.4*grow,1.15*grow]:[1.85*grow,1.6*grow,1.85*grow],cast:true})
   }
   const t={at:z,half:7.63,tree:{side:s,inner:s*tx-1.95}}
   if(stop)prop75('busstop',x+s*1.95,.116,z,{...t,mood:5,turn:face})
   for(const M of stop?[2]:[7]){prop75('planter',tx,.10,z,{...t,mood:M});for(const q of [-1,1])prop75('shrub',tx,.22,z+q*1.75,{...t,mood:M,turn:rnd(30+q)>.5?Math.PI:0,scale:[1,.85+.3*rnd(33+q),1]})}
   if(rnd(50)<.42)prop75('scooter',x+s*6.35,.116,z+3.2,{at:z,half:7.63,mood:6,turn:face+(rnd(51)-.5)*.5,color:[0xb8322a,0xe7e8e6,0x2b3036,0x3a7a9a][Math.floor(rnd(52)*4)]})
   if(rnd(53)<.30)prop75('cabinet',x+s*6.5,.116,z-4.4,{at:z,half:7.63,mood:5,turn:face})
"""+s[b:]
    R("   prop75('lamp',x,.11,z,{...t,turn:face})","   if(s>0&&(j===13||j===33))prop75('guide',x+s*.75,.11,z,{...t,mood:5})\n   prop75('lamp',x,.11,z,{...t,turn:face})")
    R("paving:!!o.paving,","paving:!!o.paving,mood:o.mood,")
    # 바늘잎 나무와 이른 화질 단계
    R("function prop75(name,x,y,z,o={}){","const needle79=leaf75.clone();needle79.onBeforeCompile=function(p,q){leaf75.onBeforeCompile.call(this,p,q);p.uniforms.leafMap75={value:maps77.needle};p.fragmentShader=p.fragmentShader.replace('vec3 tint77=mix(vec3(.80,.86,.74),vec3(1.05,.98,.80),hue75);','vec3 tint77=mix(vec3(2.15,2.25,2.05),vec3(2.5,2.45,1.95),hue75);').replaceAll('mix(vec3(1.),vec3(1.22,1.05,.62),step(.72,fract(vColor.b*91.)))','1.')};needle79.customProgramCacheKey=()=>'needle79'\nfunction prop75(name,x,y,z,o={}){")
    R("const skin77=(name,g)=>g==='wall'&&walls77[name]||","const skin77=(name,g)=>name==='cedar'&&g==='leaf'?needle79:name==='scooter'&&g==='wall'?metal75:g==='wall'&&walls77[name]||")
    R("put75(geo,skin77(name,g),x,y,z,g==='wall'?o:{...o,color:null})","put75(geo,skin77(name,g),x,y,z,g==='wall'?o:{...o,color:null,far:/^(sign|neon|rail)$/.test(g)})")
    R("put75(geo,skins75[g],x,y,z,{...o,color:null,lod:'near'});put75(thin76(geo),skins75[g],","put75(geo,skin77(name,g),x,y,z,{...o,color:null,lod:'near'});put75(thin76(geo),skin77(name,g),")
    R("mood:o.mood,","mood:o.mood,skip:o.far?-150:-1e9,")
    R("if(mat===leaf75&&geo.index)","if((mat===leaf75||mat===needle79)&&geo.index)")
    R("if(batch.material===leaf75){","if(batch.material===leaf75||batch.material===needle79){")
    # 보이는 분위기의 건물만, 모노레일 자리는 비운다
    R("gap,halfGap,rEdge,lEdge,Math.floor(base/8),","gap,halfGap,mood79.v,Math.round((rail79.w-base)/4),rEdge,lEdge,Math.floor(base/8),")
    R("for(const {m,z:center,half,tree,paving,color,lod} of records){","for(const {m,z:center,half,tree,paving,color,lod,mood,skip} of records){\n   if(mood&&!(mood&mood79.v)||center+base<skip||!paving&&railClear79(center+base,half===7.63&&!tree?7.2:0))continue")
    R("streetOpening(junction.visible,rx,ws,over,behind)","mood79.v=rx==null?1:over?4:2;railUpdate(mx,time76.value,city.position.z,rx,over,!!tun||isRiver61||!city.visible,night47?1:useDusk?.6:.06);streetOpening(junction.visible,rx,ws,over,behind)")
    R("const cityCut78={z:1e9}",J('rail.js')+"const cityCut78={z:1e9}")
    # 반사 띠는 길마다 따로 찍는다
    R("function strip77(kind){","function strip77(look){\n const kind=look+mood79.v")
    R("q.lod==='far'?","q.lod==='far'||q.mood&&!(q.mood&mood79.v)?")
    R("if(look77!==kind){look77=kind;u77.strip77.value=strips77.get(kind)?.texture||blank77}","look77=kind;u77.strip77.value=strips77.get(kind+mood79.v)?.texture||blank77")
    R("if(!tun&&city.visible&&rx==null)strip77(look77)","if(!tun&&city.visible)strip77(look77)")
    # 버스: 급행은 붉은색, 간선과 지선은 파란색
    R("const bus61=()=>vehicle75('bus',0x2b7c98)","let buses79=0;const bus61=()=>vehicle75('bus',buses79++%3===1?0xa8262b:0x1f5fa6)")
    # 도시 구간의 도로 표지는 파란 바탕
    R("c.fillStyle='#176854'","c.fillStyle='#1450a0'")
    # 늦은 오후: 해를 낮추고 빛을 따뜻하게, 공기에는 옅은 금빛
    R("night?34:-34,dusk?21:night?52:46,dusk?-58:night?-12:20)","night?34:-14,dusk?21:night?52:30,dusk?-58:night?-12:31)")
    R("useDusk?0xffb981:0xffe7c4","useDusk?0xffb981:0xffe0b4")
    R("scene.fog.color.setHex(night47?0x1c2540:useDusk?0xc79f8c:0xb5c8da)","scene.fog.color.setHex(night47?0x2a2836:useDusk?0xc79f8c:0xc9c9c0)")
    R("night?0x27365c:rain?0xb9c2c9:dusk?0xe6b594:0xbfd2e4)","night?0x2f3147:rain?0xb9c2c9:dusk?0xe6b594:0xd6d2c4)")
    # 밤길: 막 비가 그친 듯 젖어 가게와 가로등 빛이 길게 비친다
    R("duskRoad.roughness=.8","duskRoad.roughness=night47?.47:.8")
    return s
