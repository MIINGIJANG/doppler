"""개발판 100 · 주소창이 보이는 휴대폰 높이에서 방향 화살표가 가리지 않게 카드를 낮춘다."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    s=s.replace('</style></head>','</style><style>'+(r/'fit100.css').read_text()+'</style></head>',1)
    i=s.index('<script type=module');j=s.rindex('</script>',0,i);return s[:j]+'\n'+(r/'fit100.js').read_text()+s[j:]
