"""개발판 75 · 화면 구성. 감지 결과, 장면, 재생을 먼저 보이게 다시 배치한다."""
from pathlib import Path
import re
r=Path(__file__).parent
def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(a[:80],s.count(a));s=s.replace(a,b)
    R('</style></head>','</style><style>'+(r/'ui75.css').read_text()+'</style></head>')
    R('<div id="state" aria-live="polite">대기 중</div></div>','<div id="state" aria-live="polite">대기 중</div></div><p id="say75">출발하면 주변 소리를 들어요</p>')
    R('<div class="lens focusStatus"','<div id="hud75" aria-hidden="true"><b>60</b><span>km/h</span></div>\n<div class="lens focusStatus"')
    # 판단 상세: 값이 들어가는 칸(id)은 그대로 두고 배치만 바꾼다
    i=s.index('<p class="explainer" id="dirNote">');j=s.index('<p class="help">감지 점수는',i);new=(r/'detail.html').read_text()
    ids=lambda x:set(re.findall(r'id="(\w+)"',x))
    assert not ids(s[i:j])-ids(new),ids(s[i:j])-ids(new)
    s=s[:i]+new+s[j:]
    i=s.index('<script type=module');j=s.rindex('</script>',0,i);s=s[:j]+'\n'+(r/'ui75.js').read_text()+s[j:]
    R('구급차 차체 형상 참고 모델 생성 · Tripo H2.5 / 표면 재구성 · Blender','차량·건물·가로 시설 3D 모델 · Blender로 직접 제작 / 차량·간판 글자 <a href="https://github.com/orioncactus/pretendard">Pretendard</a> · SIL OFL 1.1')
    return s
