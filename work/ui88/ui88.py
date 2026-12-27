"""개발판 88 · 가로 화면과 어두운 화면 다듬기, 히말라야시다 잎."""
import base64,json
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b):
        nonlocal s
        assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
    s=s.replace('</style></head>','</style><style>'+(r/'ui88.css').read_text()+'</style></head>',1)
    # 잎 그림을 바꾸고 색을 덜 짙은 풀빛에서 회청색 도는 바늘잎으로 옮긴다
    i=s.index("needle:\"data:image/webp;base64,")+7;j=s.index('"',i+1)
    s=s[:i]+json.dumps('data:image/webp;base64,'+base64.b64encode((r/'maps/needle88.webp').read_bytes()).decode())+s[j+1:]
    R("mix(vec3(.86,.98,.86),vec3(1.10,1.14,.90),hue75)","mix(vec3(.80,.92,.92),vec3(1.12,1.10,.88),hue75)")

    # 한낮: 햇빛의 노란기와 그늘의 파란기를 함께 줄인다
    R("useDusk?0xffb981:0xffe2ba","useDusk?0xffb981:0xffe9cb")
    R("useDusk?0xc8d2f4:0xccdcf6","useDusk?0xc8d2f4:0xdfe3ea")

    R("mix(vec3(.985,1.,1.02),vec3(1.012,1.,.982),smoothstep(.05,.75,l))","mix(vec3(1.,1.,1.),vec3(1.008,1.,.988),smoothstep(.05,.75,l))")
    return s
