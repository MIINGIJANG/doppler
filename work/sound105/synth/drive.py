"""엔진이 들어가는 소리들: 차 안의 엔진, 신호 대기, 오토바이, 버스, 트럭"""
from lib import *
import engine as E
def steady(rpm,load,sec,name,fade=.25,wob=.006,**k):
    """일정한 회전수의 고리. 네 박자(두 바퀴)가 딱 떨어지게 길이를 맞춰 이음매에서 박자가 어긋나지 않는다"""
    m=round(rpm*sec/120);n=T(m*120/rpm);r=rng(name+'흔들');w=slow(n,r,2.5,.6);w=np.r_[w,w[:T(fade)+T(.6)]]
    q=rpm*(1+wob*w);q[:n]*=rpm*n/q[:n].sum();q[n:]=q[:len(q)-n];ld=np.clip(load*(1+.06*np.interp(np.arange(len(q)),np.linspace(0,len(q),40),r.standard_normal(40))),.05,1)
    return E.run(q,ld,name,**k),n,fade
def loop(x,n,fade,skip=.35):return seam(x[T(skip):],n,fade) if len(x)>=n+T(fade)+T(skip) else seam(x,n,fade)
def inside(rpm,load,sec,name):
    """운전석에서 듣는 엔진: 마운트를 타고 온 떨림, 흡기, 앞유리 아래로 새는 밸브 소리, 뒤쪽 배기"""
    e,n,f=steady(rpm,load,sec,name);b=E.block(e,name);x=E.exhaust(e,name,hiss=.05,cut=1200);i=E.induction(e,name);v=E.valves(e,name)
    b=curve(b,[(40,-3),(90,0),(240,1),(500,1),(1100,0),(2200,-6),(5000,-22)]);x=curve(x,[(40,0),(120,0),(300,-8),(900,-22),(3000,-40)]);i=curve(i,[(60,-6),(200,0),(700,0),(1500,-8),(5000,-28)])
    y=unit(b)*.75+unit(x)*.62+unit(i)*(.35+.45*load)+unit(v)*.06
    y=curve(y,[(30,-14),(60,-6),(110,-2),(250,0),(700,1),(1300,3),(3000,3),(16000,1)]);return unit(loop(conv(y,cabin(rng('실내'),wet=.4))[:len(y)],n,f))
def outside(rpm,load,sec,name,mix=(1.,.35,.25,.10),tyre=0.,**k):
    """길에서 듣는 엔진: 배기, 몸통, 흡기, 밸브"""
    cut=k.pop('cut',2600);main=k.pop('main',2.6);muffler=k.pop('muffler',.7);hiss=k.pop('hiss',.14);ro=k.pop('rough',.6);top=k.pop('top',1500);vb=k.pop('vband',(1800,7500));e,n,f=steady(rpm,load,sec,name,**k)
    y=mix[0]*unit(E.exhaust(e,name,main=main,muffler=muffler,hiss=hiss,cut=cut,rough=ro,top=top))+mix[1]*unit(E.block(e,name))+mix[2]*unit(E.induction(e,name))+mix[3]*unit(E.valves(e,name,*vb))
    # 오르막과 발끝의 힘이 조금씩 바뀌어 크기가 천천히, 또 박자마다 잘게 흔들린다
    r=rng(name+'힘');y=unit(loop(y,n,f));y=y*10**((1.5*slow(n,r,3,.5)+.8*slow(n,r,30,0))/20)
    if tyre:r=rng(name+'타이어');y=y+tyre*shaped(n,r,[(100,-16),(400,-6),(800,0),(1300,-1),(2500,-9),(6000,-22)])*(1+.12*slow(n,r,5,.6))
    return y
def sweep(rpm,load,name,mix=(1.,.3,.3,.12),**k):
    cut=k.pop('cut',3000);main=k.pop('main',1.1);muffler=k.pop('muffler',.45);hiss=k.pop('hiss',.18);tail=k.pop('tail',.35);ro=k.pop('rough',1.);top=k.pop('top',1600);e=E.run(rpm,load,name,**k)
    # 세기는 여는 만큼 커진다: 크기를 맞추지 않고 그대로 더한다
    ex=E.exhaust(e,name,main=main,tail=tail,muffler=muffler,hiss=hiss,cut=cut,rough=ro,top=top);return mix[0]*ex+mix[1]*E.block(e,name)+mix[2]*E.induction(e,name)+mix[3]*E.valves(e,name)
def junction(sec=6):
    """신호 대기: 내 차와 옆 차 세 대의 공회전, 저 멀리 지나가는 차들"""
    n=T(sec);y=np.zeros(n);r=rng('교차로')
    for i,(rpm,cyl,g,cut) in enumerate(((760,4,.8,1100),(705,6,.5,900),(640,6,.75,1300))):
        x=outside(rpm,.22,sec,f'대기{i}',mix=(1,.6,.1,.18 if i<2 else .45),cyl=cyl,cov=.10,cut=cut);y+=g*unit(np.interp(np.arange(n)*len(x)/n,np.arange(len(x)),x))
    hum=shaped(n,r,[(50,-2),(120,0),(400,-3),(900,-3),(1500,-8),(4000,-22),(9000,-40)])
    for _ in range(3):a=r.uniform(0,sec);t=(np.arange(n)/FS-a+sec/2)%sec-sec/2;y+=hum*.9*r.uniform(.5,1)*np.exp(-(t/r.uniform(.7,1.3))**2)
    y=y+.35*hum;return unit(curve(y,[(30,-12),(70,-2),(250,0),(700,-3),(1500,-8),(4000,-18),(10000,-34)]))
def tunnel(sec=6):
    """터널 안: 앞뒤 차들의 타이어 소리가 벽에 부딪혀 뭉개진 우웅 소리. 관의 폭과 높이에 맞는 낮은 울림"""
    r=rng('터널');n=T(sec);x=shaped(n,r,[(40,-4),(90,0),(250,-2),(700,-3),(1100,-5),(2200,-13),(6000,-30)])*(1+.07*slow(n,r,3,.7))
    for f,g in((34,5),(57,4),(83,3),(118,3)):x=peak(np.r_[x[-T(.5):],x],f*1.0,7,g)[T(.5):]
    # 벽에서 벽으로: 느리게 출렁이며 두껍게 번진다
    h=np.zeros(T(1.6));t=np.arange(len(h))/FS;h+=lpz(r.standard_normal(len(h)),1400)*np.exp(-6.91*t/1.5);h/=np.sqrt((h**2).sum());y=.55*unit(x)+.85*unit(wrap(conv(x*(1+.5*slow(n,r,1.5,.5)),h),n));return unit(y)
FAR=[(45,-6),(90,0),(400,1),(900,-1),(1800,-5),(5000,-14),(10000,-26)] # 머플러와 차체를 지나 길로 나온 모양
def scooter(sec=4):
    """배달 오토바이: 한 실린더라 박자마다 세기가 들쭉날쭉하다. 5800rpm"""
    y=curve(outside(5800,.75,sec,'스쿠터',mix=(1,.2,.35,.12),cyl=1,cov=.14,wob=.011,cut=2000,main=.8,muffler=.4,hiss=.3,rough=.3,top=2500,primary=(.32,),tyre=.18),FAR);return curve(soft(unit(y)*.40,1.2),[(100,1),(500,0),(1000,-.4),(16000,-1)])
def rev(sec=3.6):
    """오토바이 급가속: 확 감고, 기어를 한 번 올리고, 다시 감는다. 배음이 잡음에 묻히지 않아야 감기는 높이가 들린다"""
    n=T(sec);t=np.arange(n)/FS;hi=7200;k=np.interp(t,[0,.2,.5,.9,1.55,1.68,1.80,2.3,3.0,3.3,sec],[1500,1700,.52*hi,.78*hi,hi,hi*.95,hi*.66,hi*.86,hi,hi*.86,hi*.45]);l=np.interp(t,[0,.2,.32,1.52,1.60,1.76,1.84,2.95,3.05,sec],[.18,.2,1,1,.06,.06,1,1,.08,.08])
    k=lpz(np.r_[np.full(4000,k[0]),k,np.full(4000,k[-1])],18)[4000:-4000]
    # 두 실린더, 270도 크랭크: 폭발 간격이 고르지 않아 우두두 하고 난다
    x=sweep(k,l,'급가속',cyl=2,gap=(0,.375),cov=.05,mix=(1,.12,.4,.06),rough=.15,top=2500,main=1.4,muffler=.6,hiss=.3,primary=(.34,.40))
    x=curve(soft(unit(x)*.42,1.3),[(60,2),(130,3),(300,0),(900,0),(2000,-3),(5000,-11),(10000,-21)]);return edges(unit(x)*(.40+.60*np.clip(k/hi,0,1))*(.60+.40*lpz(l,12)),.02,.35)
def bus(sec=4.5):return curve(outside(1250,.7,sec,'버스엔진',mix=(1,.9,.1,.42),cyl=6,cov=.09,rough=.3,top=2000,cut=1900,main=3.4,tyre=.6,vband=(900,4800)),FAR)
def truck(sec=4.5):return curve(outside(1550,.85,sec,'트럭엔진',mix=(1,.9,.15,.48),cyl=6,cov=.10,rough=.7,cut=2100,main=2.8,tyre=.5,vband=(900,4800)),FAR)
if __name__=='__main__':
    import soundfile as sf,sys,time
    from concurrent.futures import ProcessPoolExecutor
    J=dict(engine=lambda:inside(1850,.45,6,'내차'),idle=lambda:inside(740,.2,5,'내차공회전'),junction=junction,tunnel=tunnel,bike=scooter,rev=rev,bus=bus,truck=truck);o=sys.argv[1]
    def go(k):t=time.time();x=J[k]();sf.write(f'{o}/{k}.wav',x/np.abs(x).max()*.8,FS);return k,round(len(x)/FS,2),round(time.time()-t,1)
    globals()['go']=go
    with ProcessPoolExecutor(4) as p:print(*p.map(go,sys.argv[2:] or J))
