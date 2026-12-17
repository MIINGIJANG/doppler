from pathlib import Path
from hashlib import sha256
from difflib import SequenceMatcher
from tempfile import NamedTemporaryFile
import json,os,re,stat,sys
r=Path('work/v26'); w=r/'reconnect-v17'
b=r/'build.py'; out=Path('outputs/Doppler-v24-3D.html'); working=r/'v26.html'
v18_local='af759e90176c8ed85b7acf9e65d03f087fb24a9fbe897625fadd83f3ba37dcd6'
v18_build='b14f8d78fd338f33f42b3b774ac9996f3c29206685b502cc161d7bf9d3d225b4'
v19_site='4cafb50e560cb25e7c341d291627ed61928c7d5bcb9cd9b7c367957b2aa053fb'
expected={b:v18_build,out:v18_local,working:v18_local}
def digest(a):return sha256(a).hexdigest()
def read(p,sha):
 assert not p.is_symlink(),p
 a=p.read_bytes();assert digest(a)==sha,(p,digest(a),'no original overwritten')
 return a
state={p:read(p,h) for p,h in expected.items()}
src=state[b].decode()
font=re.compile(r'<link rel="stylesheet" href="https://cdn[.]jsdelivr[.]net/[^"]+">')
old=font.sub('',read(w/'pre-sync-Doppler-v24-3D.html','5f89e09c461395ef6778eb406d74ee4bd15d448ee7e697e7cf3fff062e5e7901').decode(),1)
assert digest(old.encode())=='413a3cd1e24a70c0ab82bcc92f9cc4378e6d20cb662b1346eb205c6e68735be4'
site=read(w/'first-screen-candidate.html',v19_site)
a,b_lines=old.splitlines(keepends=True),site.decode().splitlines(keepends=True)
edits=[(i,j,''.join(b_lines[k:l])) for kind,i,j,k,l in SequenceMatcher(a=a,b=b_lines,autojunk=False).get_opcodes() if kind!='equal']
for i,j,txt in reversed(edits):a[i:j]=[txt]
assert ''.join(a).encode()==site
ed=w/'site-v19-edits.json'
record=json.dumps({'base':digest(old.encode()),'output':v19_site,'edits':edits},ensure_ascii=False,separators=(',',':')).encode()
if not ed.exists():
 with ed.open('xb') as f:f.write(record)
assert not ed.is_symlink() and ed.read_bytes()==record
marker="(r/'v26.html').write_text(s)"
assert src.count(marker)==1 and src.count('site-v18-edits.json')==1
new=src.replace('site-v18-edits.json','site-v19-edits.json').replace('Site v13–v18 edits','Site v13–v19 edits')
ns={};exec(compile(new.replace(marker,'ready=s'),str(b),'exec'),ns)
native=ns['ready'].encode()
assert font.sub('',native.decode(),1).encode()==site
if sys.argv[1]!='apply':
 print('Native first-screen preflight passed; candidate',digest(native));sys.exit()
by={b:new.encode(),out:native,working:native}
for x in state:
 read(x,expected[x])
 bk=w/('pre-drive-link-v18-'+x.name)
 if not bk.exists():
  with bk.open('xb') as f:f.write(state[x])
 assert not bk.is_symlink() and bk.read_bytes()==state[x]
def replace(x,data):
 with NamedTemporaryFile(dir=x.parent,delete=False) as f:
  f.write(data);f.flush();os.fsync(f.fileno())
 os.chmod(f.name,stat.S_IMODE(x.stat().st_mode));os.replace(f.name,x)
changed=[]
try:
 for x,val in by.items():
  read(x,expected[x]);replace(x,val);changed.append(x)
  assert x.read_bytes()==val
except BaseException:
 for x in reversed(changed):
  if x.read_bytes()==by[x]:replace(x,state[x])
 raise
print('Installed native v19',digest(native),'builder',digest(by[b]),'matches private Site (font excluded)',v19_site)

