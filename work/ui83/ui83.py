"""개발판 83 · 화면 끝까지 채운 장면 위에 유리판으로 얹은 결과, 재생, 조작."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(a[:110],s.count(a));s=s.replace(a,b)
    R('</style></head>','</style><style>'+(r/'ui83.css').read_text()+'</style></head>')
    i=s.index('<script type=module');j=s.rindex('</script>',0,i);s=s[:j]+'\n'+(r/'ui83.js').read_text()+s[j:]
    R("globalThis.sceneShift77=()=>{\n","globalThis.sceneShift77=()=>{\n const own83=globalThis.sceneShift83?.();if(own83!=null)return own83\n")
    # 넓어진 장면만큼 점 수를 아껴 그리는 시간을 지킨다
    R("const cap77=()=>2150000","const cap77=()=>document.documentElement?.dataset?.im==='phone'?1000000:2150000")
    return s
