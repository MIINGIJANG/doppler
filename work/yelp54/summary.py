import json,glob
g=[[],[]]
for f in glob.glob('scores/*'):
 a=json.load(open(f));pair=list(zip(a,a[1:]))
 old=any(min(x[0],y[0])>1.85 and max(x[0],y[0])>2.25 for x,y in pair)
 g[int(f.split('/')[1])>80].append((old,max(min(x[1],y[1]) for x,y in pair)))
for vals in g:
 print(len(vals),sum(x for x,y in vals),[round(v,2) for v in sorted([y for x,y in vals if not x],reverse=True)[:18]])
