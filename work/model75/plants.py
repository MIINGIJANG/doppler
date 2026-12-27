"""가로수와 관목. 실제 나무처럼 줄기에서 갈라진 가지 끝마다 잎 다발 그림(real77/maps/leaf.webp)을 단다"""
from kit import *
import random
V=Vector
def grow(kind):
    rr=random.Random(11 if kind=='round' else 23);U=rr.uniform;S=[];T=[]
    wide=kind=='round';cr=V((0,0,4.35)) if wide else V((0,0,4.25));R=V((2.15,2.15,2.05)) if wide else V((1.22,1.22,2.75))
    inside=lambda p:((p.x-cr.x)/R.x)**2+((p.y-cr.y)/R.y)**2+((p.z-cr.z)/R.z)**2
    def limb(p,d,l,r,k):
        n=4 if k<2 else 3;path=[p];rad=[r]
        for i in range(n):
            up=.10 if wide else .22
            d=(d+V((U(-1,1),U(-1,1),U(-.6,.6)))*.17+V((0,0,up*.5))).normalized();q=p+d*(l/n)
            if k and inside(q)>1:d=(d+(cr-q).normalized()*.9).normalized();q=p+d*(l/n)*.6
            p=q;path.append(p);rad.append(r*(1-.62*(i+1)/n))
            if k<3 and i>=(1 if k else 0):
                for _ in range(2 if k else 3):
                    a=U(0,6.28);x=d.orthogonal().normalized();y=d.cross(x);e=(d*(.55 if wide else .45)+(x*math.cos(a)+y*math.sin(a))*(.85 if wide else .75)+V((0,0,.12))).normalized();limb(p,e,l*U(.50,.72),r*.48,k+1)
            if k>=2 and i:T.append((p,d,k))
        S.append((path,rad,k));T.append((p,d,k))
    base=V((0,0,1.95));S.append(([V((0,0,-.05)),V((.02,.02,.5)),V((.0,.03,1.2)),base],[.150,.105,.092,.085],-1))
    if wide:
        for i in range(6):a=i*1.047+U(-.25,.25);t=U(.45,.80);limb(base+V((0,0,U(-.1,.25))),V((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t))),U(1.55,2.05),.052,1)
        limb(base,V((.05,.03,1)),2.7,.07,1)
    else:
        p=base;m=[p]
        for i in range(8):
            q=p+V((U(-.05,.05),U(-.05,.05),.55));m.append(q);p=q;w=R.x*math.sqrt(max(.05,1-((q.z-cr.z)/R.z)**2))
            for _ in range(3):a=U(0,6.28);limb(p,V((math.cos(a),math.sin(a),U(.35,.8))).normalized(),w*U(.75,1.05),.028,2)
        S.append((m,[.085*(1-.10*i) for i in range(9)],0));T.append((p,V((0,0,1)),2))
    return S,T,cr,R
def cedar():
    """히말라야시다: 곧은 줄기에서 층층이 뻗어 끝이 처지는 가지"""
    rr=random.Random(37);U=rr.uniform;S=[];T=[];cr=V((0,0,5.2));R=V((2.3,2.3,4.6));H=9.6
    S.append(([V((.03*math.sin(z*1.3),.03*math.cos(z),z)) for z in np.linspace(-.05,H-.3,8)],[.20*(1-z/(H+.4))+.02 for z in np.linspace(0,H-.3,8)],0));z=1.9
    while z<H-.5:
        L=2.35*(1-(z-1.9)/(H-1.6))**.80+.18;n=6 if z<6 else 5;o=U(0,6.28)
        for i in range(n):
            a=o+6.283*i/n+U(-.25,.25);l=L*U(.78,1.08);d=V((math.cos(a),math.sin(a),0));pts=[V((0,0,z))+d*(l*t)+V((0,0,.20*l*t-.42*l*t*t)) for t in (0,.35,.7,1)];S.append((pts,[.045,.032,.02,.008],1))
            for t in np.linspace(.22,1.0,max(3,int(l*3.4))):
                p=V((0,0,z))+d*(l*t)+V((0,0,.20*l*t-.42*l*t*t))
                for e in (-1,1):T.append((p,(d*.9+V((-d.y,d.x,0))*e*U(.35,.9)+V((0,0,-.18-.25*t))).normalized(),2))
        z+=U(.42,.56)
    for k in range(6):T.append((V((0,0,H-.9+k*.16)),V((U(-.4,.4),U(-.4,.4),1)).normalized(),2))
    return S,T,cr,R
def tree(kind):
    S,_,_,_=cedar() if kind=='cedar' else grow(kind);bark=hexc(0x6a5a4c);P=[]
    for path,rad,k in S:
        if k>2:continue
        P.append(Part('bark',sweep('b',[tuple(p) for p in (path if kind!='cedar' or k<1 else path[::3])],rad if kind!='cedar' or k<1 else rad[::3],3 if kind=='cedar' and k else {-1:9,0:7,1:6}.get(k,3)),lambda p,n:tuple(a*(.8+.35*math.sin(p.z*23+p.x*31)*math.sin(p.y*41+p.z*7)) for a in bark)))
    return P
def cluster(items,cr,R,seed,size,n,flat=False):
    """잎 다발 판. 색 R, G는 그림 좌표, B는 수관 안쪽일수록 어둡다"""
    rr=random.Random(seed);U=rr.uniform;P=[];N=[];C=[];I=[]
    rr.shuffle(items);items=(items*3)[:n]
    for i,(p,d,k) in enumerate(items):
        a=U(0,6.28);x=d.orthogonal().normalized();y=d.cross(x);v=(d*.75+(x*math.cos(a)+y*math.sin(a))*U(.1,.9)+V((0,0,-.10))).normalized()
        f=((p-cr).normalized()*.45+V((U(-1,1),U(-1,1),U(-.3,1)))*.8) if not flat else V((U(-.35,.35),U(-.35,.35),1));u=v.cross(f);u=u.normalized() if u.length>.05 else v.orthogonal().normalized();f=u.cross(v)
        s=size*U(.80,1.20);b=p-v*s*.22;q=rr.randrange(4);u0,v0=q%2*.5,q//2*.5;k_=len(P);bend=U(.02,.16)*s
        for cx,cy in((-1,0),(1,0),(1,1),(-1,1)):
            w=b+u*(cx*s*.5)+v*(cy*s)+f*(-bend*cy);o=w-cr;o=V((o.x/R.x,o.y/R.y,o.z/R.z));deep=min(1.25,o.length)
            nn=(V((o.x/R.x,o.y/R.y,o.z/R.z)).normalized()*.80+f*.30*(1 if f.dot(o)>0 else -1)+V((0,0,.28))).normalized()
            P.append(tuple(w));N.append(tuple(nn));C.append((min(max(u0+.5*(cx+1)/2,.004),.996),min(max(1-(v0+.5*(1-cy)),.004),.996),min(1,max(.10,.10+.62*deep**1.7+.20*max(-.6,o.z)))))
        I+=[(k_,k_+1,k_+2),(k_,k_+2,k_+3)]
    return (np.array(P,'f4'),np.array(N,'f4'),np.array(C,'f4'),np.array(I,'u4'))
def leaves(kind):
    if kind=='cedar':_,T,cr,R=cedar();return cluster(T,cr,R,5,.80,470,flat=True)
    _,T,cr,R=grow(kind);return cluster(T,cr,R,5,(.92 if kind=='round' else .80),440 if kind=='round' else 350)
def shrub():
    P=[];deep=hexc(0x1b2c16)
    for x,y in((0,-.95),(.04,-.22),(-.02,.48)):P.append(Part('core',rbox('s',3,3,2,lambda a,b,c,x=x,y=y:(x+a*.24,y+b*.30,.22+c*.20),r=.6,edge=1),deep,angle=180))
    return P
def shrub_leaves():
    rr=random.Random(3);T=[]
    for i in range(120):
        y=rr.uniform(-1.3,1.4);a=rr.uniform(-1.5,1.5);x=.42*math.sin(a);T.append((V((x*rr.uniform(.6,1),y,.18+.34*math.cos(a)*rr.uniform(.7,1))),V((math.sin(a),rr.uniform(-.4,.4),math.cos(a)+.2)).normalized(),2))
    return cluster(T,V((0,.05,.15)),V((.62,1.65,.75)),8,.42,120)
