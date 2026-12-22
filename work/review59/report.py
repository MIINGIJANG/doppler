from pathlib import Path
import csv,json,statistics
d=Path(__file__).parent
out=Path('outputs/Doppler-59.csv')
with out.open('w',encoding='utf-8-sig') as f:
 w=csv.writer(f)
 w.writerow('시드,도로,창문,음악,터널,음원,입력,첫감지(s),첫감지거리(m),감지프레임,보류프레임,경고횟수,방향평균오차(도),최근접거리(m),접근프레임,이탈프레임,자차경로최대차이(m)'.split(','))
 for mode in ['filtered','raw']:
  rows=[]
  for i in range(24):
   r=json.loads(((d/'filtered' if mode=='filtered' else d)/f'{i}.json').read_text())
   rows.append(r);v=list(r.values());w.writerow([5901+i]+[round(x,3) if type(x)==float else x for x in v[1:6]+[mode]+v[6:]])
  p=[r for r in rows if r['tone']!='none'];n=[r for r in rows if r['tone']=='none']
  print(mode,'positive',sum(r['events']>0 for r in p),'of',len(p),'false',sum(r['events']>0 for r in n),'of',len(n),'max dx',max(r['delta'] for r in rows))
  print('medians',*[round(statistics.median(r[k] for r in p if r[k]!=None),2) for k in ['first','dist']])
  print('hold',sum(r['held'] for r in p)/sum(r['n'] for r in p),'mae',sum((r['mae'] or 0)*(r['n']-r['held']) for r in p)/sum(r['n']-r['held'] for r in p))
  print('miss',[(r['k'],r['tone']) for r in p if not r['events']])
