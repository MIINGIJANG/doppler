from pathlib import Path
from hashlib import sha256
import sys
path=Path(sys.argv[1]);out=Path(sys.argv[2]);base=path.read_bytes()
H=lambda a:sha256(a).hexdigest()
assert H(base)=="8eebd7b19aa7e1e4da6be143eb43906c18164352d255aac45a62e18d03debe8a"
row="""    <div class="field row"><p class="lab">사이렌 없이 틀어 보기</p>
    <div class="seg" role="group" aria-label="사이렌 없이 틀어 보기"><button data-s="horn">경적만</button><button data-s="noise">도로 소음만</button></div>
    <p class="help">사이렌이 없을 때 잘못 울리지 않는지 시험해요.</p></div>
""".encode()
assert base.count(row)==1
result=base.replace(row,b"",1)
assert result.split(b'<script>',1)[1]==base.split(b'<script>',1)[1]
assert not out.exists() or out.read_bytes()==result
out.write_bytes(result)
print(H(result),len(result)-len(base))
