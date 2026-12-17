import base64
s=open('work/view').read()
for k in ['core','module']:
 s=s.replace('@'+k,base64.b64encode(open('work/three.'+k+'.js','rb').read()).decode())
open('outputs/Doppler.html','w').write(s)
