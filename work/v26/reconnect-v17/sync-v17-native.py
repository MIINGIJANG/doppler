from pathlib import Path
from hashlib import sha256
from tempfile import NamedTemporaryFile
import os,stat,sys
r=Path('work/v26')
restore=r/'reconnect-v17'
b=r/'build.py'
output=Path('outputs/Doppler-v24-3D.html')
working=r/'v26.html'
v12_build='3c6adfa0822b21d22ad149836598f6af7b37cdb171c255d5d1a28e73b26e4a18'
v12_local='5f89e09c461395ef6778eb406d74ee4bd15d448ee7e697e7cf3fff062e5e7901'
v17_site='97fa7192937a6826981d79b0d0961deb5766ee38f85616818f9111849962c9c5'
paths={b:v12_build,output:v12_local,working:v12_local}
def digest(a): return sha256(a).hexdigest()
def read_guard(p,v):
 if p.is_symlink(): raise SystemExit('Unsafe link; left original untouched: '+str(p))
 got=p.read_bytes()
 assert digest(got)==v,(str(p),digest(got),'Original unchanged')
 return got
state={p:read_guard(p,sha) for p,sha in paths.items()}
site=read_guard(restore/'site-v17.html',v17_site)
marker="(r/'v26.html').write_text(s)"
src=state[b].decode()
assert src.count(marker)==1
overlay=r"""
# Replay validated private Site v13–v17 edits, preserving the native font link.
import json as _json, re as _re, hashlib as _hashlib
def _sha(x): return _hashlib.sha256(x.encode()).hexdigest()
_rev=_json.loads((r/'reconnect-v17'/'site-v17-edits.json').read_text())
_font=_re.search(r'<link rel="stylesheet" href="https://cdn[.]jsdelivr[.]net/[^"]+">',s)
assert _font, "Native stylesheet link missing"
_before=s[:_font.start()]
_clean=s[:_font.start()]+s[_font.end():]
assert _sha(_clean)==_rev['base'], "Pre-v17 source changed; regenerate the checked delta rather than applying it blindly"
_lines=_clean.splitlines(keepends=True)
for _a,_b,_new in reversed(_rev['edits']):
    _lines[_a:_b]=[_new]
_clean=''.join(_lines)
assert _sha(_clean)==_rev['output'] and _clean.startswith(_before)
s=_clean[:len(_before)]+_font.group()+_clean[len(_before):]
"""
new=src.replace(marker,overlay+'\n'+marker)
a={};exec(compile(src.replace(marker,'ready=s'),str(b),'exec'),a)
assert a['ready'].encode()==state[output], "Old builder source has diverged; preserved"
a={};exec(compile(new.replace(marker,'ready=s'),str(b),'exec'),a)
native=a['ready'].encode()
font=a['_font'].group().encode()
assert native.count(font)==1 and native.replace(font,b'',1)==site
if sys.argv[1]!='apply':
 print('Preflight passed; expected Mac v17:',digest(native));sys.exit()
to={b:new.encode(),output:native,working:native}
# Re-check all original and input files immediately before all three atomic replacements.
for x,v in paths.items():read_guard(x,v)
read_guard(restore/'site-v17.html',v17_site)
for x,prior in state.items():
 bak=restore/('pre-sync-'+x.name)
 if not bak.exists():
  with bak.open('xb') as f:f.write(prior)
 assert not bak.is_symlink() and bak.read_bytes()==prior
def replace(x,data):
 with NamedTemporaryFile(dir=x.parent,delete=False) as f:
  f.write(data); f.flush(); os.fsync(f.fileno())
 os.chmod(f.name,stat.S_IMODE(x.stat().st_mode));os.replace(f.name,x)
changed=[]
try:
 for x,data in to.items():
  read_guard(x,paths[x]);replace(x,data);changed.append(x)
  assert x.read_bytes()==data
except BaseException:
 for x in reversed(changed):
  if x.read_bytes()==to[x]:replace(x,state[x])
 raise
print('Installed native v17',digest(native),'builder',digest(to[b]),'and exact fontless Site v17',digest(site))

