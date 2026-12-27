"""개발판 90 · 크게 보기 화면과 해질녘 빛. 노을은 하늘과 건물 옆면, 해 쪽 노면 한 줄기에만 남기고 도로 전체가 주황으로 물들지 않게 한다."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b):
        nonlocal s
        assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
    s=s.replace('</style></head>','</style><style>'+(r/'dusk90.css').read_text()+'</style></head>',1)
    i=s.index('<script type=module');j=s.rindex('</script>',0,i);s=s[:j]+'\n'+(r/'dusk90.js').read_text()+s[j:]
    R("useDusk?3.6:7.0","useDusk?2.5:7.0");R("useDusk?0xffb981:0xffe9cb","useDusk?0xffcb98:0xffe9cb")
    R("useDusk?.42:.34,1.9","useDusk?.62:.34,1.9");R("useDusk?0x8d7c80:0xc4beb2","useDusk?0x8f8a8c:0xc4beb2")
    R("useDusk?0xf4efee:0xffffff)","useDusk?0xe2e6ee:0xffffff);duskRoad.envMapIntensity=useDusk?.55:1")
    return s
