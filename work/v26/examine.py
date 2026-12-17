import json,glob,sys,math,statistics as st
for fn in sorted(glob.glob('work/v26/base/*.json')):
 a=json.load(open(fn));i=a['i']
 if i>=4896:continue
 d=json.load(open('work/v26/data/%s.json'%i));q=a['frames'];truth=d['truth'];o=d['opts'];kind=d['kind']
 if kind not in sys.argv[1:]:continue
 at=max(range(len(q)),key=lambda k:q[k][4])
 def ma(j):return max(x[j] or 0 for x in q)
 def stats(w):
  return max(sum(x[14] for x in q[k:k+w])/w for k in range(0,len(q)-w,8))
 def run(j):
  r=m=0
  for x in q:
   if x[j] and x[j]>.6:r+=1
   else:r=0
   m=max(m,r)
  return m
 print(i,kind,o['siren'],o['win'],o['my'],int(ma(0)),'|',round(ma(4),2),run(4),round(stats(76),2),round(stats(160),2),round(ma(6),1),round(ma(7),2),round(ma(10),2), round(at/86,2))
