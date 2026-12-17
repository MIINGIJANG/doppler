from pathlib import Path
p=Path(__file__).resolve().parent
def apply(s):
 a='</style>\n</head>'
 b='</script>\n<script type=module>'
 assert s.count(a)==s.count(b)==1
 return s.replace(a,(p/'motion.css').read_text()+a).replace(b,(p/'motion.js').read_text()+b)
if __name__=='__main__':
 f=p.parent/'v26/build.py'
 src=(p/'build-before.py').read_text()
 f.write_text(src.replace('s=_upgrade_view(s)',"""s=_upgrade_view(s)
_sys.path.insert(0,str(r.parent.joinpath('motion32').resolve()))
from install import apply as _motion
s=_motion(s)"""))
 (p/'candidate.html').write_text(apply((p/'before.html').read_text()))
