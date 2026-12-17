from pathlib import Path as P
from compose import render
from tempfile import NamedTemporaryFile
import os
root=P('work/design30')
src=(root/'baseline.html').read_text()
result=render(src)
assert result==(root/'Doppler-v24-3D.html').read_text()
build=(root/'base-build.py').read_text()
marker="(r/'v26.html').write_text(s)"
assert build.count(marker)==1
new=build.replace(marker, """# Local simulator interface, after the preserved v29 rendering and engine.
import sys as _sys
_sys.path.insert(0, str(Path('work/design30').resolve()))
from compose import render as _compose_interface
s=_compose_interface(s)
""".replace("Path('work/design30')","r.parent.joinpath('design30')")+marker)
paths={P('work/v26/build.py'):(build,new),P('work/v26/v26.html'):(src,result),P('outputs/Doppler-v24-3D.html'):(src,result)}
for p,(old,value) in paths.items():
 assert p.read_text()==old and not p.is_symlink(),p
check={}
exec(compile(new.replace(marker,'finished=s'),str(P('work/v26/build.py')),'exec'),check)
assert check['finished']==result
for p,(old,value) in paths.items():
 with NamedTemporaryFile(mode='w',dir=p.parent,delete=False) as temp:temp.write(value)
 os.chmod(temp.name,0o644);os.replace(temp.name,p)
(root/'current').touch()
print('Verified rebuild and deployed locally')
