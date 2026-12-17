from pathlib import Path
from hashlib import sha256
import sys,re
source,out=map(Path,sys.argv[1:])
base=source.read_bytes()
H=lambda x:sha256(x).hexdigest()
assert H(base)=="408ebc1a25ea2f2fc450bc92bbe0b0e4c029e2b0518e77fceb5c61213ea320ea"
s=base.decode()
start=s.index('    <div class="vehicleBody">\n')+len('    <div class="vehicleBody">\n')
mid=s.index('      <div class="vehicleGroup vehicleInner"',start)
end=s.index('    </div>\n  </div>\n  </div>\n</section>',mid)
outside=s[start:mid];inside=s[mid:end]
assert outside.startswith('      <div class="vehicleGroup vehicleOuter"') and outside.endswith('      </div>\n')
assert inside.startswith('      <div class="vehicleGroup vehicleInner"') and inside.endswith('      </div>\n')
s=s[:start]+inside+outside+s[end:]
edits=[
(".vehicleSetup .vehicleInner{padding-block-start:14px;border-block-start:1px solid #e2e9f0}",
 ".vehicleSetup .vehicleInner{padding-block-end:14px;border-block-end:1px solid #e2e9f0}\n.vehicleSetup .vehicleInner>.field.row{max-inline-size:420px}"),
("""@media (min-width:1060px){
 .vehicleSetup .vehicleBody{grid-template-columns:minmax(0,1fr) minmax(215px,24%)}
 .vehicleSetup .vehicleInner{padding-block-start:0;padding-inline-start:16px;border-block-start:0;border-inline-start:1px solid #e2e9f0}
}
""","")
]
for a,b in edits:
 assert s.count(a)==1
 s=s.replace(a,b,1)
res=s.encode()
js=lambda x:re.findall(rb'<script\b[^>]*>[\s\S]*?</script>',x)
assert js(res)==js(base)
for k in [b'data-p=',b'data-s=',b'data-o=',b'data-vt=',b'data-env=',b'data-wall=',b'data-lv=']:
 assert sorted(re.findall(k+rb'"[^"]+"',base))==sorted(re.findall(k+rb'"[^"]+"',res))
assert all(n not in res for n in [b'data-s="horn"',b'data-s="noise"',b'data-o="my:'])
assert not out.exists() or out.read_bytes()==res
out.write_bytes(res)
print(H(res),len(res)-len(base))
