"""개발판 101 · 주소창이 보이는 가로 화면에서 거울과 단추, 방향 원과 글자가 겹치지 않게 한다."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    s=s.replace('</style></head>','</style><style>'+(r/'flat101.css').read_text()+'</style></head>',1)
    i=s.index('<script type=module');j=s.rindex('</script>',0,i);return s[:j]+'\n'+(r/'flat101.js').read_text()+s[j:]
