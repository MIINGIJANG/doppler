"""히말라야시다 가지 그림 두 번째(needle88.webp). 짧은 잎 다발이 곁가지마다 촘촘히 붙고 끝으로 갈수록 가늘고 밝다. 직접 그린 그림이다.
python needles.py <출력.webp>"""
import sys,math,random
import numpy as np
from PIL import Image,ImageDraw
S=1536;o=np.zeros((1024,1024,4),'f4')
for k in range(4):
    random.seed(190+k);R=random.random;im=Image.new('RGBA',(S,S),(0,0,0,0));d=ImageDraw.Draw(im);L=[];N=[0]
    def twig(x,y,a,l,depth,far):
        step=11;N[0]+=1;n=max(3,int(l/step));px,py=x,y;turn=(R()-.5)*.010
        for i in range(n):
            t=i/n;a+=turn+(R()-.5)*.05;qx,qy=px+math.sin(a)*step,py-math.cos(a)*step
            L.append((-1,px,py,qx,qy,max(2,int((9-6*t)/(depth+1))),.3))
            # 잎 다발: 곁가지 양쪽으로 짧게, 끝에서는 앞으로 모인다
            if depth or t>.8:
                for s in(-1,1):
                    for _ in range(3):
                        b=a+s*(1.05-.62*t+.45*(R()-.5));ln=(20+10*R())*(1-.45*t);h=min(1,.22+.42*R()+.42*max(far,t)*R()+.10*t);L.append((N[0]+h*.9,qx,qy,qx+math.sin(b)*ln,qy-math.cos(b)*ln,3 if R()<.6 else 4,h))
            if depth==0 and i>3 and i%6==0:
                for s in(-1,1):
                    if R()<.93:twig(qx,qy,a+s*(1.02-.50*t+.22*(R()-.5)),l*(.40*(1-t)**.7+.07)*(.62+.55*R()),1,t)
            elif depth==1 and l>170 and i>4 and i%6==0:
                for s in(-1,1):twig(qx,qy,a+s*(.72+.2*R()),l*.26*(1-t)+30,2,max(far,t))
            px,py=qx,qy
    twig(S/2,S-10,(R()-.5)*.06,S*.90,0,0);L.sort(key=lambda q:q[0])
    for kind,a,b,c,e,w,h in L:d.line((a,b,c,e),fill=(92,74,56,255) if kind<0 else (int(12+122*h),int(22+138*h),int(20+96*h),255),width=w)
    q=np.asarray(im.resize((512,512),Image.LANCZOS),'f4');o[k//2*512:k//2*512+512,k%2*512:k%2*512+512]=q
a=o[...,3:]/255;c=o[...,:3]*a;w=a.copy()
for s in(1,2,4,8,16,32,64):
    for ax in(0,1):c=c+.5*(np.roll(c,s,ax)+np.roll(c,-s,ax));w=w+.5*(np.roll(w,s,ax)+np.roll(w,-s,ax))
o[...,:3]=np.where(a>.6,o[...,:3],c/np.maximum(w,1e-6))
Image.fromarray(np.clip(o,0,255).astype('u1')).save(sys.argv[1],quality=68,alpha_quality=62,method=6,exact=True);print([(o[k//2*512:k//2*512+512,k%2*512:k%2*512+512,3]>90).mean().round(2) for k in range(4)])
