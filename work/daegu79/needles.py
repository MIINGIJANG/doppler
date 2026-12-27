"""히말라야시다 가지 그림(needle.webp)을 그린다. 사진을 쓰지 않고 바늘잎을 하나씩 긋는다.
python needles.py <출력.webp>"""
import sys,math,random
import numpy as np
from PIL import Image,ImageDraw
S=1024;o=np.zeros((1024,1024,4),'f4')
for k in range(4):
    random.seed(90+k);R=random.random;im=Image.new('RGBA',(S,S),(0,0,0,0));d=ImageDraw.Draw(im);L=[]
    def spray(x,y,a,l,depth):
        n=int(l/9);px,py=x,y
        for i in range(n):
            a+=(R()-.5)*.09;qx,qy=px+math.sin(a)*9,py-math.cos(a)*9;t=i/n;L.append((0,px,py,qx,qy,max(2,int((7-5*t)/(depth+1))),None))
            if depth and i>1 or not depth and i>3:
                for s in(-1,1):
                    for _ in range(1+(i%2)):
                        b=a+s*(.62+.60*R());ln=(34+22*R())*(1-.35*t);h=.45+.70*R();L.append((1,qx,qy,qx+math.sin(b)*ln,qy-math.cos(b)*ln,3,h))
            if depth<1 and i>4 and i%6==0:
                for s in(-1,1):spray(qx,qy,a+s*(.75+.25*R()),l*(.46*(1-t)+.10)*(.8+.4*R()),depth+1)
            px,py=qx,qy
    spray(S/2,S-6,(R()-.5)*.1,S*.93,0);L.sort(key=lambda q:(q[0],q[6] or 0))
    for kind,a,b,c,e,w,h in L:d.line((a,b,c,e),fill=(86,68,50,255) if not kind else (int(70*h+10),int(104*h+16),int(84*h+16),255),width=w)
    q=np.asarray(im.resize((512,512),Image.LANCZOS),'f4');o[k//2*512:k//2*512+512,k%2*512:k%2*512+512]=q
a=o[...,3:]/255;c=o[...,:3]*a;w=a.copy()
for s in(1,2,4,8,16,32,64):
    for ax in(0,1):c=c+.5*(np.roll(c,s,ax)+np.roll(c,-s,ax));w=w+.5*(np.roll(w,s,ax)+np.roll(w,-s,ax))
o[...,:3]=np.where(a>.6,o[...,:3],c/np.maximum(w,1e-6))
Image.fromarray(np.clip(o,0,255).astype('u1')).save(sys.argv[1],quality=66,alpha_quality=60,method=6,exact=True);print([(o[k//2*512:k//2*512+512,k%2*512:k%2*512+512,3]>90).mean().round(2) for k in range(4)])
