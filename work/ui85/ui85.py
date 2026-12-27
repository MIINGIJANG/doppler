"""개발판 85 · 끌어서 닫는 창, 답부터 보이는 리포트, 읽기 쉬운 소리 표."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    s=s.replace('</style></head>','</style><style>'+(r/'ui85.css').read_text()+'</style></head>',1)
    i=s.index('<script type=module');j=s.rindex('</script>',0,i);s=s[:j]+'\n'+(r/'ui85.js').read_text()+s[j:]
    a=s.index(''' g.font='500 11px "Pretendard Variable"''',s.index('function draw(arr,tNow,span){'));b=s.index('\n// the time of the sound now coming out',a)
    return s[:a]+(r/'chart.js').read_text().lstrip()+s[b:]
