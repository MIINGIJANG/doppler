from pathlib import Path
from PIL import Image
import subprocess,sys
w,h=map(int,sys.argv[1:3])
s=Path('work/check.mjs').read_text().split('for(let k of')[0].replace('globalThis.p=amb.position','preview(scene,c)').replace("s.replace(", "s.replace('const ego=',fs.readFileSync('work/raster','utf8')+';const ego=').replace(")
s=s.replace("const s=html","globalThis.pearlStatus={};const s=html")
s+=f"""globalThis.fs=fs;globalThis.W0={w};globalThis.H0={h};
pearlStatus.onclick();dopplerGL({{g,W:W0,H:H0,dpr:1,mx:24,my:0,t:1,live:true,rx:null,ws:null,target:[{sys.argv[3]},3.5,0],h:[1,0],list:[[35,0],[34,3.5],[13,-3.5],[0,10.5],[20,7],[45,14]].map(([x,y])=>({{x:x+24,y,h:[y>5?-1:1,0]}})),VT:'amb',psi:0,sir:true}})"""
Path('work/p.mjs').write_text(s)
subprocess.run(['node','work/p.mjs'],check=True)
Image.frombytes('RGB',(w,h),Path('work/pixels').read_bytes()).save('work/p.png')
