from pathlib import Path
import re,json,subprocess
d=Path(__file__).parent
s=(d/'ready.html').read_text()
b=(d/'before.html').read_text()
for tag,typ in [('<script>','commonjs'),('<script type=module>','module')]:
 subprocess.run(['node','--input-type='+typ,'--check'],input=s.split(tag)[1].split('</script>')[0].encode(),check=True)
assert b.split('<script>\n{')[1].split('const $ = (id)')[0]==s.split('<script>\n{')[1].split('const $ = (id)')[0]
assert (d/'guard.js').read_text() in s
ids=lambda h:sorted(re.findall(r'\sid="([^"]+)"',h.split('<script>\n{')[0]))
assert ids(s)==ids(b)
for key in ['pre','post']:
 cases=[json.loads(l) for l in (d/(key+'.log')).read_text().splitlines()[1:]]
 assert len(cases)==10
 print(key,'displayed',sum(a['shown'] for a in cases),'off>=90',sum(a['off'] for a in cases),'held',sum(a['held'] for a in cases))
 if key=='pre':base=cases
 else:
  for a,z in zip(base,cases):
   assert a['first']==z['first'] and a['detected']==z['detected'] and z['off']==0 and z['bad']==0
print('simulation engine, markup IDs, syntax, comparison OK')
