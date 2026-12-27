"""개발판 81 · 자동차: 멀리 있는 차를 새 겉면과 그림으로, 유리와 뒷모습 다듬기."""
from pathlib import Path
import base64,json
r=Path(__file__).parent
def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(a[:110],s.count(a));s=s.replace(a,b)
    img='data:image/webp;base64,'+base64.b64encode((r.parent/'model75/far.webp').read_bytes()).decode()
    i=s.index('src77={');s=s[:i+7]+'far81:'+json.dumps(img)+','+s[i+7:]
    R("needle:{c:1,clamp:1}})","needle:{c:1,clamp:1},far81:{clamp:1}})")
    R("const shadows75=new Map()",(r/'shell.js').read_text().replace('__FAR__',(r.parent/'model75/far.json').read_text())+"const shadows75=new Map()")
    R("const skin=g=>g==='cabin'?","const skin=g=>g==='shell'?shell81(name,color):g==='cabin'?")
    # 지붕을 잇는 검은 유광 판
    R("const clear77=","visualMats.gloss=coat77(new T.MeshStandardMaterial({color:0x07090c,roughness:.3,envMapIntensity:.3,vertexColors:true}),{key:'gloss',f0:'.10',lod:'.4'})\nconst clear77=")
    # 겉면 그림이 충분히 또렷해 더 가까운 곳부터 가벼운 모델로 바꾼다
    R("distance>(obj.userData.far45?43:50)","distance>(obj.userData.far45?36:42)")
    # 250m 밖 차들도 같은 겉면을 쓴다
    a=s.index("const bodies78=[");b=s.index("\n",a);line=s[a:b]
    s=s[:a]+line.replace("['paint','glass']","['shell']").replace("g==='paint'?new T.MeshLambertMaterial({color:0xffffff,vertexColors:true}):new T.MeshLambertMaterial({color:0x1a2026})","shell81('hatch',0xffffff,'plain')").replace("if(g==='paint')","")+s[b:]
    return s
