"""개발판 77 재질 그림. 전부 이 코드로 만든 원본이며 이음매 없이 이어진다. python bake.py <출력 폴더>"""
import sys,numpy as np
from PIL import Image
out=sys.argv[1]
G=np.random.default_rng(77)
def spec(h,w,fn,seed):
    """주파수 공간에서 만든 이어지는 잡음, 평균 0 표준편차 1. fn(주기 수)로 결을 정한다"""
    g=np.random.default_rng(seed);fy=np.fft.fftfreq(h)*h;fx=np.fft.rfftfreq(w)*w;k=np.hypot(fy[:,None],fx[None]);k[0,0]=1
    a=np.fft.irfft2(np.fft.rfft2(g.standard_normal((h,w)))*fn(k,fx[None],fy[:,None]),(h,w));a-=a.mean();return a/a.std()
pink=lambda p,lo=0,hi=1e9:lambda k,x,y:k**-p*(k>=lo)*(k<=hi)
def cells(n,h,w,seed,jit=.9,aspect=1):
    """격자를 흔든 보로노이. 가장 가까운 점까지 거리, 둘째 거리, 번호"""
    g=np.random.default_rng(seed);ny,nx=n;P=np.stack(np.meshgrid(np.arange(ny),np.arange(nx),indexing='ij'),-1)+.5+(g.random((ny,nx,2))-.5)*jit
    Y,X=np.meshgrid((np.arange(h)+.5)/h*ny,(np.arange(w)+.5)/w*nx,indexing='ij');cy,cx=Y.astype(int),X.astype(int);d1=np.full((h,w),9.);d2=d1.copy();I=np.zeros((h,w),int)
    for a in(-1,0,1):
        for b in(-1,0,1):
            j,i=cy+a,cx+b;q=P[j%ny,i%nx];d=np.hypot(q[...,0]+(j-j%ny)-Y,(q[...,1]+(i-i%nx)-X)*aspect);n_=(j%ny)*nx+i%nx
            m=d<d1;d2=np.where(m,d1,np.minimum(d2,d));I=np.where(m,n_,I);d1=np.where(m,d,d1)
    return d1,d2,I
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def normal(h,s):
    """높이 → 접선 방향 기울기"""
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s;n=1/np.sqrt(1+dx*dx+dy*dy);return -dx*n,dy*n
def save(name,a,q=86,**k):Image.fromarray(np.clip(np.round(a),0,255).astype('u1')).save(f'{out}/{name}',quality=q,**k)
N=1024
# 아스팔트 3m: 골재 알갱이, 역청, 닳은 윗면
d1,d2,I=cells((330,330),N,N,1);e1,e2,J=cells((170,170),N,N,2)
g=np.random.default_rng(5);tone=g.normal(0,1,330*330)[I];big=g.normal(0,1,170*170)[J];pick=g.random(170*170)[J]<.34
edge=np.clip((d2-d1)*2.2,0,1);edgeb=np.clip((e2-e1)*2.6,0,1)
hgt=.55*edge+.35*np.where(pick,edgeb*1.15,0)+.07*spec(N,N,pink(1),3)
v=.40+.050*tone*edge+np.where(pick,.055*big*edgeb+.035*edgeb,0)-.16*(1-edge)**2+.016*spec(N,N,pink(1.2,2),4)
warm=g.normal(0,1,170*170)[J]*np.where(pick,.012,0)
save('road.jpg',np.stack([v+warm+.004,v,v-warm*.8-.004],-1)*255,84)
nx,ny=normal(hgt,1.0);rough=.80-.10*edge*(hgt>.6)+.06*(1-edge)
save('road_n.jpg',np.stack([nx*.5+.5,ny*.5+.5,rough],-1)*255,82,subsampling=0)
# 노면 전체 22m x 88m: 바퀴 길, 기름, 균열, 메운 자국, 보수 포장
H,W=2048,1024;x=(np.arange(W)+.5)/W*22-16.25;z=(np.arange(H)+.5)/H*88;X,Z=np.meshgrid(x,z)
lane=np.abs((X+1.75)%3.5-1.75);wob=.10*spec(H,W,lambda k,a,b:np.exp(-(b/6)**2)*(a<1),8)
wheel=np.exp(-((np.abs(lane+wob*.5)-.80)/.27)**2);oil=np.exp(-((lane)/.30)**2)
big=spec(H,W,lambda k,a,b:1/(1+(a/2.5)**2+(b/8)**2),9);mid=spec(H,W,lambda k,a,b:np.maximum(np.hypot(a*4,b),1)**-1.1*(np.hypot(a,b)>4),10);streak=spec(H,W,lambda k,a,b:np.exp(-(b/14)**2)*(a>18)*(a+1)**-.55,11)
t=1+.045*big+.045*mid+.030*streak+.060*wheel*(1+.3*mid)-.13*oil*(.8+.35*mid)
gloss=.5+.10*big-.16*wheel+.10*mid
g=np.random.default_rng(21)
for _ in range(7):   # 보수 포장: 가장자리에 역청 띠
    l=int(g.integers(0,6));w=g.uniform(1.1,3.1);a=-15.75+3.5*l+g.uniform(.1,3.4-w);b=g.uniform(2,78);h=g.uniform(1.6,7.5)
    q=np.maximum(np.maximum(a-X,X-a-w),np.maximum(b-Z,Z-b-h))+.02*mid;m=sm(.03,-.03,q);t=t*(1-m)+m*(.80+.05*mid+g.uniform(-.05,.09));gloss=gloss*(1-m)+m*(.62+.05*mid)
    r=np.exp(-(q/.055)**2);t*=1-.17*r;gloss-=.12*r
crack=np.ones((H,W))
def path(pts,wd,depth):
    global crack
    for (x0,z0),(x1,z1) in zip(pts,pts[1:]):
        i0,i1=int(max(0,(min(x0,x1)-.3+16.25)/22*W)),int(min(W,(max(x0,x1)+.3+16.25)/22*W));j0,j1=int((min(z0,z1)-.3)/88*H),int((max(z0,z1)+.3)/88*H)+1
        if i1<=i0:continue
        jj=np.arange(j0,j1);xx=X[0,i0:i1][None];zz=((jj+.5)/H*88)[:,None];L=max(1e-6,(x1-x0)**2+(z1-z0)**2);u=np.clip(((xx-x0)*(x1-x0)+(zz-z0)*(z1-z0))/L,0,1);d=np.hypot(xx-x0-u*(x1-x0),zz-z0-u*(z1-z0))
        c=1-depth*np.exp(-(d/wd)**2);J=jj%H;crack[J,i0:i1]=np.minimum(crack[J,i0:i1],c)
def walk(x0,z0,a,n,st=.35,turn=.5):
    p=[(x0,z0)]
    for _ in range(n):a+=g.normal(0,turn)*.6;a*=.93;x0+=math.sin(a)*st;z0+=math.cos(a)*st;p.append((x0,z0))
    return p
import math
for _ in range(9):path(walk(g.uniform(-15.5,5),g.uniform(0,88),g.normal(0,.25),int(g.integers(20,70)),.4,.38),.020,.55)
for _ in range(12):   # 가로 균열
    x0,z0=-15.75+3.5*g.integers(0,6),g.uniform(0,88);p=[(x0,z0)]
    for k in range(int(g.integers(5,12))):x0+=.35;z0+=g.normal(0,.10);p.append((x0,z0))
    path(p,.018,.5)
for _ in range(4):path(walk(g.uniform(-15,4.5),g.uniform(0,88),0,int(g.integers(50,150)),.45,.20),.055,.62)   # 메운 균열은 굵고 짙다
seam=np.minimum.reduce([np.abs(X-c-.05*wob) for c in(-12.32,-1.68)]);crack=np.minimum(crack,1-.30*np.exp(-(seam/.03)**2))
wear=np.clip(.5+.17*spec(H,W,pink(.7,8),31)+.12*mid,0,1)
g2=np.random.default_rng(40)
for _ in range(26):  # 떨어진 기름 얼룩
    a,b,s=g2.uniform(-15.5,5),g2.uniform(1,87),g2.uniform(.05,.26);t*=1-.22*np.exp(-(((X-a)/s)**2+((Z-b)/(s*1.6))**2))
save('lane.jpg',np.stack([t*128,crack*255,np.clip(gloss*.5+wear*.5,0,1)*255],-1),80,subsampling=0)
save('wear.jpg',np.stack([wear*255]*3,-1)[::1,::1],70) if False else None
# 벽 네 가지: 벽돌, 미장, 석재 판, 콘크리트. 한 칸 512, 2.4m
M=512;U,V=np.meshgrid((np.arange(M)+.5)/M,(np.arange(M)+.5)/M);cols=[];nrm=[]
def layer(c,h,s,r):
    a,b=normal(h,s);cols.append(np.repeat(c[...,None],3,-1) if c.ndim==2 else c);nrm.append(np.stack([a*.5+.5,b*.5+.5,r],-1))
row=V*36;ri=np.floor(row).astype(int);uu=U*10+(ri%2)*.5;ci=np.floor(uu).astype(int)%10;fu,fv=uu%1,row%1
g=np.random.default_rng(3);tb=.62*g.normal(0,1,(36,10))[ri,ci];hu=.6*g.normal(0,1,(36,10))[ri,ci];n1=spec(M,M,pink(.8,6),6);n2=spec(M,M,pink(1.6,1),7)
jx=np.minimum(fu,1-fu)*2.4/10;jy=np.minimum(fv,1-fv)*2.4/36;j=np.minimum(jx,jy)+.0012*n1;br=sm(.003,.0085,j)
b=.60+.085*tb+.035*n1+.03*n2;col=np.stack([b*(1.06+.03*hu),b*(.97-.01*hu),b*(.93-.03*hu)],-1);mort=(.72+.04*n1+.03*n2)[...,None]*np.array([1,.98,.94]);layer(col*br[...,None]+mort*(1-br[...,None]),br*.8+.12*n1*br+.05*tb*br,1.3,.86-.05*br)
n3=spec(M,M,pink(.35,30,240),8);n4=spec(M,M,pink(1.5,1),9);layer(.80+.022*n3+.030*n4,.16*n3+.05*n4,1.6,np.full((M,M),.92))
gx,gy=U*2,V*4;fx,fy=gx%1,gy%1;jj=np.minimum(np.minimum(fx,1-fx)*1.2,np.minimum(fy,1-fy)*.6);q=sm(.002,.006,jj);ts=np.random.default_rng(4).normal(0,1,(4,2))[np.floor(gy).astype(int),np.floor(gx).astype(int)]
s1,s2,sI=cells((150,150),M,M,14);sp=np.random.default_rng(9).normal(0,1,150*150)[sI];layer((.74+.028*ts+.050*sp+.022*n4)*(.55+.45*q),q*.9+.02*sp,1.2,.42+.4*(1-q))
n5=spec(M,M,pink(1.25,2),12);st=spec(M,M,lambda k,a,b:np.exp(-(b/3)**2)*(a>4)*(a+1)**-.8,13);hole=np.min([np.hypot((U-a)*2.4,(V-c)*2.4) for a in(.12,.38,.62,.88) for c in(.25,.75)],0);pj=np.minimum(np.abs(U-.5),np.minimum(U,1-U))*2.4;pk=np.minimum(np.abs(V-.5),np.minimum(V,1-V))*2.4;q=sm(.0,.007,np.minimum(pj,pk));hh=sm(.012,.018,hole)
layer((.70+.040*n5+.030*st+.010*n3)*(.72+.28*q)*(.55+.45*hh),.5*q+.4*hh+.05*n5+.03*n3,1.2,np.full((M,M),.88))
save('wall.jpg',np.concatenate(cols,0)*255,82);save('wall_n.jpg',np.concatenate(nrm,0)*255,82,subsampling=0)
# 보도 7.52m x 8m. u: 길 쪽에서 건물 쪽
w,h=1024,1024;U,V=np.meshgrid((np.arange(w)+.5)/w*7.52,(np.arange(h)+.5)/h*8);n1=spec(h,w,pink(.7,12),50);n2=spec(h,w,pink(1.5,1),51);n3=spec(h,w,pink(.15,150),52)
def blocks(a,b,shift,seed,jt=.006):
    r=np.floor(V/b).astype(int);u=U/a+(r%2)*shift;c=np.floor(u).astype(int);f,k=u%1,(V/b)%1;j=np.minimum(np.minimum(f,1-f)*a,np.minimum(k,1-k)*b);t=np.random.default_rng(seed).normal(0,1,(97,89))[r%int(round(8/b))%97,c%89];return sm(.001,jt,j),t
q,t=blocks(.20,.10,.5,60);c=.55+.045*t+.022*n1+.03*n2+.02*n3;C=np.stack([c*1.0,c*.985,c*.955],-1)*(.55+.45*q[...,None]);Hh=q*.7+.04*n1
kind=np.random.default_rng(61).random((97,89))[np.floor(V/.10).astype(int)%80,np.floor(U/.20+(np.floor(V/.10).astype(int)%2)*.5).astype(int)%89]<.22;C[kind]*=np.array([.78,.76,.76])
s,ts=blocks(.30,.30,0,62,.005);m=(U>3.6)&(U<3.9);r=np.floor(V/.3);du=((U-3.6)/.05)%1-.5;dv=((V%.3)/.05)%1-.5;dot=sm(.36,.22,np.hypot(du,dv));y=(.60+.03*ts+.05*n2+.03*n3)*(.7+.3*sm(.001,.006,np.minimum(np.minimum(U-3.6,3.9-U),np.minimum(V%.3,.3-V%.3))));Y=np.stack([y*1.18,y*.86,y*.26],-1)*(.88+.16*dot[...,None]);C[m]=Y[m];Hh=np.where(m,.5+.6*dot,Hh)
for a,b in((0,.20),(7.34,7.52)):   # 화강석 경계석
    m=(U>=a)&(U<b);e=np.minimum(V%1,1-V%1);k=(.66+.05*n3+.03*n2)*(.45+.55*sm(.002,.010,e));C[m]=np.stack([k,k,k*.985],-1)[m];Hh=np.where(m,sm(.002,.01,e)*.8,Hh)
C*=(1-.10*sm(.6,2.2,n2)-.08*sm(1.4,2.4,n1))[...,None]
save('walk.jpg',C*255,82);a,b=normal(Hh,1.0);save('walk_n.jpg',np.stack([a*.5+.5,b*.5+.5,.80+.05*n1],-1)*255,76,subsampling=0)
