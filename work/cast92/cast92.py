"""개발판 92 · 보행자와 거리 물건의 실제 그림자."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b):
        nonlocal s
        assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
    # 걷는 자세 그대로 그림자를 드리운다. 몸을 움직이는 꼭짓점 식을 그림자 재질에도 똑같이 쓴다
    R("people78.forEach((q,i)=>{q.kind=","""const veil92=Object.fromEntries(['wall','trim'].map(g=>{const m=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking});m.onBeforeCompile=function(p,q){wear82[g].onBeforeCompile.call(this,p,q)};m.customProgramCacheKey=()=>'veil92'+g;return [g,m]}))
for(const lods of crowd82)for(const m of lods[0]){m.castShadow=true;m.customDepthMaterial=veil92[Object.keys(wear82).find(g=>wear82[g]===m.material)]}
people78.forEach((q,i)=>{q.kind=""")
    # 정류장, 가로등, 의자, 화분, 분리수거함도 햇빛을 가린다. 비치는 유리는 뺀다
    R("batch.castShadow=!!opt.cast;","batch.castShadow=!!opt.cast&&!mat.transparent&&mat!==pane75;")
    for name in('busstop','planter','scooter','cabinet','guide','lamp','bench'):R(f"prop75('{name}',",f"solid92('{name}',")
    R("function prop75(name,x,y,z,o={}){","const solid92=(name,x,y,z,o={})=>prop75(name,x,y,z,{...o,cast:true})\nfunction prop75(name,x,y,z,o={}){")
    # 한낮 해를 앞 왼쪽으로 옮긴다. 차와 나무 그림자가 화면 쪽으로 떨어져 바닥에 제대로 붙어 보인다
    R("night?-12:24)","night?-12:-7)")
    R("useDusk?.62:.34,1.9","useDusk?.62:.46,1.9")
    return s
