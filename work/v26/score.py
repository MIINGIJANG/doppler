import sys,json,statistics as st
from pathlib import Path as P
root=P('work/v26')
def score(dirname,a,b):
 groups={}
 for i in range(a,b):
  f=root/dirname/(str(i)+'.json')
  if not f.exists():continue
  row=json.loads(f.read_text());x=json.loads((root/'data'/f.name).read_text());truth=x['truth'];kind=row['kind'];negative=kind in ['horn','noise']
  group='cross' if kind.startswith('cross') else kind if kind in ('horn','noise','over') else 'straight'
  frames=row['frames'];js=[j for j,r in enumerate(frames) if r[0]]
  for g in [group,'negative' if negative else 'all']:
   d=groups.setdefault(g,dict(n=0,det=0,early=0,late=0,lead=[],labels=0,ok=0,shown=0,good=0,m=0,move=0,right=0,drops=0,multi=0))
   d['n']+=1
   if not js:continue
   d['det']+=1
   if negative:print('ALERT',dirname,i,kind);continue
   closest=min(range(len(truth)),key=lambda j:truth[j][2])
   lead=(closest-js[0])*256/22050
   d['lead'].append(lead);d['early']+=int(lead>=2);d['late']+=int(lead<0)
   d['multi']+=int(any(v-u>1 for u,v in zip(js,js[1:])))
   for j in js:
    th,v,rad=truth[j][:3];h=round(th*4/3.14159265359)%8
    _,mo,shown,pr=frames[j][:4]
    if pr:
     d['labels']+=1;d['ok']+=int(pr.index(max(pr))==h)
    if shown!=None and group=='straight':
     d['shown']+=1;d['good']+=int(shown==h)
    if abs(v)>2:
     d['m']+=1
     if mo in ['approach','pass','recede']:
      d['move']+=1;d['right']+=int((mo=='approach')==(v<0))
 for k,d in groups.items():
  def pct(u,v):return round(100*d[u]/d[v],1) if d[v] else '-'
  print(dirname,k,d['det'],'/',d['n'],'early',d['early'],'late',d['late'],'median',round(st.median(d['lead']),2) if d['lead'] else '-','raw',pct('ok','labels'),'shown',pct('good','shown'),pct('shown','labels'),'motion',pct('right','move'),pct('move','m'),'multi',d['multi'])
 (root/(dirname+str(a)+'metrics.json')).write_text(json.dumps(groups))
for name in sys.argv[3:]:score(name,int(sys.argv[1]),int(sys.argv[2]))
