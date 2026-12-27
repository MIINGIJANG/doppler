"""개발판 89 · 실제 사람 몸으로 만든 보행자(몸은 body.py, 옷은 model75/folk.py)와 출발 전 화면 정리."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    return s.replace('</style></head>','</style><style>'+(r/'ui89.css').read_text()+'</style></head>',1)
