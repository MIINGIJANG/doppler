#!/usr/bin/env python3
"""Compare actual Chrome proof values; still inspect both image sets before publishing."""
from pathlib import Path
import json, statistics, sys
baseline, candidate, dest = map(Path, sys.argv[1:4])
a,b=(json.loads(p.read_text()) for p in (baseline,candidate))
assert a['source']=='33d8909367ecdded1b07f5d02e1d5102b8d12756a1f2954f7800480bb2a3dfdc'
assert a['source']!=b['source']
assert a['browser']==b['browser'] and a['device']==b['device'], 'capture mismatch: browser/graphics'
assert not a['exceptions'] and not b['exceptions']
A={(x['width'],x['height'],x['key']):x for x in a['rows']}
B={(x['width'],x['height'],x['key']):x for x in b['rows']}
assert A.keys()==B.keys() and len(A)==16
ds=[]
for key,old in A.items():
 new=B[key]
 for f in ['layout','camera','bridge','init','clip']:
  assert old[f]==new[f],(key, f, 'unexpected drift')
 if key[2].startswith('overpass'):
  assert new['overlaps']==0 and new['clearance']>=.9, ('overpass',new['overlaps'],new['clearance'])
  assert old['terrain']==new['terrain'],('overpass',key,'terrain geometry drift')
 row={'width':key[0],'scene':key[2],'geometryMatches':True,'drawCalls':[old['drawCalls'],new['drawCalls']],'triangles':[old['triangles'],new['triangles']]}
 if old.get('pace'):
  assert new.get('pace') and len(old['pace']['samples'])==len(new['pace']['samples'])
  row['cpuSubmissionMs']=[round(old['pace']['cpu'],3),round(new['pace']['cpu'],3)]
  row['cpuSubmissionP90Ms']=[round(old['pace']['cpu90'],3),round(new['pace']['cpu90'],3)]
  row['rAFCadenceMs']=[round(old['pace']['raf'],3),round(new['pace']['raf'],3)]
  row['rAFCadenceP90Ms']=[round(old['pace']['raf90'],3),round(new['pace']['raf90'],3)]
 ds.append(row)
p={'baseline':a['source'],'candidate':b['source'],'rows':ds,'note':'Actual short Mac samples only, not isolated GPU time or aggregate FPS. A visual review and actual controls smoke test are still required.'}
dest.write_text(json.dumps(p,indent=2,ensure_ascii=False))
print(json.dumps(ds,ensure_ascii=False))
