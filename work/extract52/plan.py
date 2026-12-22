from pathlib import Path
import json,secrets,random,hashlib
p=Path(__file__).parent
seed=secrets.randbits(48)
r=random.Random(seed)
rows=[]
seeds=iter(r.sample(range(420000,620000),240))
for i in range(240):
 pos=i<120
 kind='over' if pos or i<180 else 'horn' if i<210 else 'noise'
 opt=dict(seed=next(seeds),my=r.randint(45,85),ev=r.randint(60,105),siren='wail' if i<80 or not pos else 'yelp' if i<100 else 'hilo',sirenF=round(r.uniform(.94,1.06),4),sirenRate=round(r.uniform(.9,1.1),4),sirenDb=round(r.uniform(97,103),2),yaw=r.choice(['normal','weave']),truck=r.random()<.25)
 rows.append(dict(id=i+1,kind=kind,pos=pos,**opt))
for j,n in enumerate(r.sample(range(630000,750000),100)):
 rows.append(dict(id=241+j,kind='over',pos=True,seed=n,my=60,ev=80,siren='wail',yaw='weave',truck=False,sirenF=1,sirenRate=1,sirenDb=100))
data=dict(seed=seed,versions=['work/extract52/before.html','work/extract52/ready.html'],criterion='Any detected frame per drive. Primary final vs previous, two-sided exact McNemar. Closed windows, 22050 Hz, stereo fb, traffic on, music off. Secondary baseline settings, 100 fresh seeds. No edits after unblinding.',rows=rows)
with (p/'plan.json').open('x') as f:json.dump(data,f)
