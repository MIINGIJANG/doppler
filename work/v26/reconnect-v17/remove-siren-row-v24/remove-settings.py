from pathlib import Path
from hashlib import sha256
import sys,subprocess,re
path=Path(sys.argv[1]);out=Path(sys.argv[2]);base=path.read_bytes()
H=lambda a:sha256(a).hexdigest()
assert H(base)=="8eebd7b19aa7e1e4da6be143eb43906c18164352d255aac45a62e18d03debe8a"
original=base.decode()
edits=[
("""    <div class="field row"><p class="lab">사이렌 없이 틀어 보기</p>
    <div class="seg" role="group" aria-label="사이렌 없이 틀어 보기"><button data-s="horn">경적만</button><button data-s="noise">도로 소음만</button></div>
    <p class="help">사이렌이 없을 때 잘못 울리지 않는지 시험해요.</p></div>
""",""),
("""    <div class="field row"><p class="lab">내 차 속도<span class="unit">km/h</span></p>
    <div class="seg" role="group" aria-label="내 차 속도"><button data-o="my:0">정차</button><button data-o="my:40">40</button><button data-o="my:60" aria-pressed="true">60</button><button data-o="my:80">80</button></div></div>
""",""),
("const opt = { my: 60, ev: 80, siren: 'wail', win: 'closed', mics: 2, yaw: 'weave', traffic: true, wall: false };","const EGO_CRUISE_KMH = 60;\nconst opt = { get my() { return EGO_CRUISE_KMH; }, ev: 80, siren: 'wail', win: 'closed', mics: 2, yaw: 'weave', traffic: true, wall: false };"),
("""  const [k, v] = b.dataset.o.split(':'); opt[k] = k === 'my' || k === 'ev' || k === 'mics' ? +v : v; if (k === 'wall') opt.wall = v === 'none' ? false : v;""","""  const [k, v] = b.dataset.o.split(':');
  if (k === 'my') return;
  opt[k] = k === 'ev' || k === 'mics' ? +v : v; if (k === 'wall') opt.wall = v === 'none' ? false : v;"""),
("  if (k === 'my') setRoadSpeed();\n",""),
]
s=original
for a,b in edits:
 assert s.count(a)==1,a[:140]
 s=s.replace(a,b,1)
assert s.split('<script type=module>',1)[1]==original.split('<script type=module>',1)[1]
assert all(n not in s for n in ('data-s="horn"','data-s="noise"','data-o="my:','aria-label="내 차 속도"'))
for script in re.findall(r'<script\b[^>]*>(.*?)</script>',s,re.S):subprocess.run(['node','--input-type=module','--check'],input=script.encode(),check=True,capture_output=True)
blob=s.encode()
assert not out.exists() or not out.is_symlink() and out.read_bytes()==blob
out.write_bytes(blob)
print(H(blob),len(blob)-len(base))
