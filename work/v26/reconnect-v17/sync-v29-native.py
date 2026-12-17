from pathlib import Path
from hashlib import sha256
from difflib import SequenceMatcher
from tempfile import NamedTemporaryFile
import json,os,re,stat,sys
r=Path('work/v26'); w=r/'reconnect-v17'
b=r/'build.py'; out=Path('outputs/Doppler-v24-3D.html'); working=r/'v26.html'
v18_local='24494c8926f353ab5a0c335ebe944dcaafb8c59fa0edbe1ec122d2fc63892aff'
v18_build='81ff31da0d8040b3799651de3d34085a73804bebda44c51fb08276812239fece'
v19_site='33d8909367ecdded1b07f5d02e1d5102b8d12756a1f2954f7800480bb2a3dfdc'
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
site=read(w/'source-credits-v29'/'credits-candidate.html',v19_site)
a,b_lines=old.splitlines(keepends=True),site.decode().splitlines(keepends=True)
edits=[(i,j,''.join(b_lines[k:l])) for kind,i,j,k,l in SequenceMatcher(a=a,b=b_lines,autojunk=False).get_opcodes() if kind!='equal']
for i,j,txt in reversed(edits):a[i:j]=[txt]
assert ''.join(a).encode()==site
ed=w/'site-v29-edits.json'
record=json.dumps({'base':digest(old.encode()),'output':v19_site,'edits':edits},ensure_ascii=False,separators=(',',':')).encode()
if not ed.exists():
 with ed.open('xb') as f:f.write(record)
assert not ed.is_symlink() and ed.read_bytes()==record
marker="(r/'v26.html').write_text(s)"
assert src.count(marker)==1 and src.count('site-v28-edits.json')==1
new=src.replace('site-v28-edits.json','site-v29-edits.json').replace('Site v13–v28 edits','Site v13–v29 edits')
ns={};exec(compile(new.replace(marker,'ready=s'),str(b),'exec'),ns)
native=ns['ready'].encode()
assert font.sub('',native.decode(),1).encode()==site
if sys.argv[1]!='apply':
 print('Native compact attribution preflight passed; candidate',digest(native));sys.exit()
by={b:new.encode(),out:native,working:native}
for x in state:
 read(x,expected[x])
 bk=w/('pre-compact-credits-v28-'+x.name)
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
print('Installed native v29',digest(native),'builder',digest(by[b]),'matches private Site (font excluded)',v19_site)

