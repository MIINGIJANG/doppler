import json,secrets,random
r=random.Random(secrets.randbits(64));rows=[]
for i,n in enumerate(r.sample(range(1200000,1450000),300)):
 k='over' if i<160 else 'horn' if i<180 else 'noise' if i<200 else 'steady' if i<220 else 'sweep'
 opts=dict(id=i+1,kind=k,seed=n,pos=i<120)
 if i<200:
  opts.update(my=r.randint(45,85),ev=r.randint(60,105),siren='yelp' if i<80 else 'wail' if i<100 else 'hilo' if i<120 else 'wail',sirenF=round(r.uniform(.94,1.06),4),sirenRate=round(r.uniform(.90,1.10),4),sirenDb=round(r.uniform(97,103),2),yaw=r.choice(['normal','weave']),truck=r.random()<.25)
 else:
  f=r.randint(410,1780) if k=='steady' else r.randint(370,640)
  end=f if k=='steady' else r.randint(1550,1980)
  if r.random()<.5:f,end=end,f
  opts.update(start=f,end=end,duration=round(r.uniform(2.35,5),4),snr=r.choice([12,24,36,60]),phase=r.random()*6.28)
 rows.append(opts)
with open('plan.json','x') as f:json.dump(dict(rows=rows,primary='any alarm per trial, yelp improvement and zero additional false alerts, exact paired two-sided McNemar, same stereo at 22050 Hz, overpass windows closed, other groups secondary'),f)
