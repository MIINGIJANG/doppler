import hashlib,sys,re
from pathlib import Path as P
d=P('work/design30')
raw=(d/'baseline.html').read_text()
ui=P(sys.argv[1]).read_text()
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
for name,a,b in [('engine','<script>\n{','const $ = (id)'),('webgl','<script type=module>','</script>'),('scene','  function scene(r, tv, M) {','function idleCars()')]:
 v=lambda x:x.split(a)[1].split(b)[0]
 assert len(v(raw))>100 and v(raw)==v(ui)
 print(name,sha(v(ui)))
for attr in ['data-lv','data-s','data-chk','data-wall','data-env','data-p','data-vt','data-o']:
 def vals(s):return sorted(re.findall(' '+attr+'="([^"]+)"',s.split('<script>\n{')[0]))
 assert vals(raw)==vals(ui),(attr,vals(raw),vals(ui))
print('all option values retained')
ids=re.findall(r'\sid="([^"]+)"',ui.split('<script>\n{')[0]);assert len(set(ids))==len(ids)
print('unique markup IDs',len(ids))
