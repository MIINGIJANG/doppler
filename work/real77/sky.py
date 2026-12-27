"""하늘 그림. 낮은 Blouberg Sunrise 2, 노을은 Venice Sunset (모두 Poly Haven, CC0. 앞은 three.js 예제 저장소, 뒤는 Blender에 든 파일)을 잘라 색을 맞춘다.
python sky.py <원본 폴더> <출력 폴더>"""
import sys,os,numpy as np
from PIL import Image
src,out=sys.argv[1:3]
def hdr(p):
    import bpy
    i=bpy.data.images.load(os.path.abspath(p));w,h=i.size;return np.array(i.pixels[:]).reshape(h,w,-1)[::-1,:,:3]
def resample(a,w,h,lo,hi,roll=0):
    """높이각 lo..hi(도)를 세로로 편다. 위가 hi"""
    H,W=a.shape[:2];e=np.linspace(hi,lo,h);y=(90-e)/180*H-.5;x=(np.arange(w)+.5)/w*W-.5+roll*W
    def bic(v,ax,q):
        i=np.floor(q).astype(int);f=q-i;r=0
        for k in(-1,0,1,2):
            t=np.abs(k-f);c=np.where(t<1,1.5*t**3-2.5*t**2+1,np.where(t<2,-.5*t**3+2.5*t**2-4*t+2,0));j=i+k;j=np.clip(j,0,v.shape[ax]-1) if ax==0 else j%v.shape[ax];r=r+np.take(v,j,ax)*(c[:,None,None] if ax==0 else c[None,:,None])
        return r
    return bic(bic(a,0,y),1,x)
srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-9)**(1/2.4)-.055)
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def floor(a,deg,high=()):
    """지평선 근처의 땅과 건물은 바로 위 하늘색으로 이어 준다. high는 (시작, 끝, 높이각)"""
    H,W=a.shape[:2];d=np.full(W,deg,float)
    for u,v,h in high:d[int(u*W):int(v*W)]=h
    D=np.stack([np.roll(d,s) for s in range(-40,41,4)]).max(0);k=np.hanning(81);k/=k.sum();d=np.convolve(np.concatenate([D[-40:],D,D[:40]]),k,'valid');row=(H*(1-d/72)).astype(int)
    b=np.stack([a[row[x]-9:row[x],x].mean(0) for x in range(W)]);k=np.hanning(121);k/=k.sum();b=np.stack([np.convolve(np.concatenate([b[-60:,c],b[:,c],b[:60,c]]),k,'valid') for c in range(a.shape[-1])],-1)
    y=np.arange(H)[:,None];m=np.clip((y-(row[None]-46))/46,0,1);m=m*m*(3-2*m);m=m[...,None];return a*(1-m)+b[None]*m
def save(n,a,q,s=2):Image.fromarray(np.clip(np.round(a*255),0,255).astype('u1')).save(f'{out}/{n}',quality=q,subsampling=s);print(n,os.path.getsize(f'{out}/{n}'))
# 낮: 해가 등 뒤에 오도록 돌려 둔다. 푸른 쪽을 조금 더 짙게
W,H=2048,512;a=np.maximum(resample(hdr(src+'/blouberg_sunrise_2_1k.hdr'),W,H,0,72,.0),0);l=a.mean(-1,keepdims=True)
c=a/(a+.62)*1.32;L=c.mean(-1,keepdims=True);c=L+(c-L)*1.45;e=np.linspace(1,0,H)[:,None,None]
cloud=np.clip((c.min(-1,keepdims=True)-.44)/.44,0,1);blue=np.array([.05,.185,.54])*(1-.38*e)+np.array([.24,.36,.42])*(1-e)**5;c=c*.24+(blue*(1-cloud)+np.array([1.0,.985,.96])*(.42+.60*np.clip(L/.95,0,1))*cloud)*.76
g=np.random.default_rng(1);f=np.fft.irfft2(np.fft.rfft2(g.standard_normal((H,W)))*(np.hypot(np.fft.fftfreq(H)[:,None]*H,np.fft.rfftfreq(W)[None]*W)+1)**-1.15*(np.hypot(np.fft.fftfreq(H)[:,None]*H,np.fft.rfftfreq(W)[None]*W)>60),(H,W));f/=f.std()
HI=((.0,.17,7.5),(.17,.245,20),(.84,1,16))
c=c*(1+.035*f[...,None]*cloud);c=floor(c,4.5,HI);day=(c,floor(cloud,4.5,HI));save('day.jpg',srgb(np.clip(c,0,1)),84)
# 노을: Venice Sunset의 해 진 뒤 하늘에 낮 그림의 구름을 얹어 아래쪽을 붉게 물들인다
a=np.maximum(resample(hdr(src+'/sunset.exr'),W,H,0,72,.0),0);c=a/(a+.75)*1.25;L=c.mean(-1,keepdims=True);c=L+(c-L)*1.5;c=floor(c,13,((0,.09,34),(.09,.17,17),(.85,1,38)));e=np.linspace(1,0,H)[:,None,None]
u=(np.arange(W)+.5)/W;near=np.exp(-(((u-.625+.5)%1-.5)/.17)**2)[None,:,None];c=c*(.62+.30*(1-e))*np.array([1.0,.93,.98])+(1-e)**3*(.20+.50*near)*np.array([1,.42,.10])-(1-e)**2*.20*np.array([.1,.5,1.0])
k=np.clip(np.roll(day[1],int(.32*W),1)-.10,0,1)*np.clip(e*5,0,1);t_=np.clip(np.roll(day[0],int(.32*W),1).mean(-1,keepdims=True),0,1)
c=c*(1-.62*k)+k*.62*(np.array([.20,.13,.19])*(1-t_)+np.array([1.05,.50,.27])*t_**1.6*(.30+.85*near)*(1.2-.55*e));save('dusk.jpg',srgb(np.clip(c,0,1)),84)
