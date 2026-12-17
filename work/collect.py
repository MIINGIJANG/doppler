from pathlib import Path as P
import subprocess,sys
s=P('work/check.mjs').read_text().split('for(let k of')[0].replace('globalThis.p=amb.position','capture(scene,c)').replace("s.replace(", "s.replace('const ego=',fs.readFileSync('work/dump','utf8')+';const ego=').replace(").replace('getContext:()=>','getContext:()=>')
s=s.replace('setSize(){},','domElement:{height:450},getPixelRatio:()=>1,setViewport(){},setSize(){},')
s=s.replace("const s=html","globalThis.fs=fs;globalThis.pearlStatus={};const s=html")
s+="""
globalThis.prefix=process.argv[2]
for(globalThis.which=0;which<3;which++){
const cross=which===1,rx=cross?16:null,ws=cross?sim('crossL',44100,'fb',{live:true}).SC:null
dopplerGL({g,W:760,H:450,dpr:1,mx:24,my:0,t:1,live:true,rx,ws,behind:which===2,target:cross?[14.25,3,0]:which===2?[-16,3.5,0]:[5,3.5,0],h:cross?[0,-1]:[1,0],list:[[32,0],[21,3.5],[9,-3.5],[0,10.5],[18,7],[45,14],[-17,-3.5]].filter(([x])=>!cross||x<4).map(([x,y])=>({x:x+24,y,h:[y>5?-1:1,0]})),VT:'amb',psi:0,sir:true})}
"""
P('work/collect.mjs').write_text(s)
subprocess.run(['node','work/collect.mjs',sys.argv[1]],check=True)
