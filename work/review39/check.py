import sys,hashlib,re,subprocess
from pathlib import Path
D=Path(__file__).resolve().parent
s=Path(sys.argv[1]).read_text()
old=(D/'before.html').read_text()
for name,a,b in [('analysis','<script>\n{','const $ = (id)'),('paths','function scene(r, tv, M) {','function idleCars()'),('wheel','function roll(o,meters)','// Diffuse horizon'),('rescue','function rescueVan()','function dopplerWheelGeometry()')]:
 v=lambda q:q.split(a)[1].split(b)[0]
 assert len(v(old))>85 and v(s)==(v(old).replace("result:r,sir:!(typeof lv!=='undefined'&&lv.gS===0)", "result:r,signal:review?.turn||0,sir:(review?.active?!!review.frame?.siren:!(typeof lv!=='undefined'&&lv.gS===0))") if name=='paths' else v(old)),name
 print('unchanged',name)
for tag in ['<script>','<script type=module>']:
 js=s.split(tag)[1].split('</script>')[0]
 subprocess.run(['node','--input-type='+('module' if 'module' in tag else 'commonjs'),'--check'],input=js.encode(),check=True)
 print('syntax',tag,'OK')
for attr in ['data-s','data-o','data-lv','data-env','data-vt','data-chk','data-wall','data-p']:
 vals=lambda d: sorted(re.findall(' '+attr+'="([^"]+)"',d.split('<script>\n{')[0]))
 assert vals(s)==vals(old)
ids=re.findall(r'\sid="([^"]+)"',s.split('<script>\n{')[0]);assert len(set(ids))==len(ids)
print('IDs and options OK',len(ids))
