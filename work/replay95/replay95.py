"""개발판 95 · 다시보기 막대를 다시 짠다: 경고 구간이 보이는 손잡이, 고른 단추, 쉬운 말."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b):
        nonlocal s
        assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
    s=s.replace('</style></head>','</style><style>'+(r/'replay95.css').read_text()+'</style></head>',1)
    i=s.index('<script type=module');j=s.rindex('</script>',0,i);s=s[:j]+'\n'+(r/'replay95.js').read_text()+s[j:]
    R('<button id="reviewExit">복기 종료</button>','<button id="reviewExit">끝내기</button>');R('aria-label="복기 위치"','aria-label="다시보기 위치"')
    R("녹화 구간 복기 중 · 실시간 제어 꺼짐","다시보기를 끝내면 바꿀 수 있어요")
    return s
