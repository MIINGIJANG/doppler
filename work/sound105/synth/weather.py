"""비, 바람, 길: 낱낱의 사건이나 물리에서 나온 잡음 모양으로 만든다"""
from lib import *
def drops(area,mmh,sec,r,vcar=0.,tilt=1.):
    """마셜-파머 분포에서 빗방울을 뽑는다. 지름 D(mm), 떨어지는 빠르기 9.65-10.3e^(-0.6D). 돌려주는 값: 때(초), 지름, 부딪는 빠르기"""
    D=np.linspace(.5,5.2,200);lam=4.1*mmh**-.21;N=8000*np.exp(-lam*D);v=9.65-10.3*np.exp(-.6*D);v=np.maximum(v,.5)
    u=v*tilt+vcar;rate=np.trapezoid(N*u,D)*area # 초마다 닿는 방울 수
    n=r.poisson(rate*sec);c=np.cumsum(N*u);d=np.interp(r.uniform(0,c[-1],n),c,D);w=np.interp(d,D,v);return r.uniform(0,sec,n),d,np.hypot(w,vcar*.8)
def hit(d,v,r,snap=.55):
    """방울 하나가 미는 힘. 충격량은 질량x빠르기. 닿는 순간 옆으로 퍼지기 전의 물이 아주 짧고 세게 치고(snap), 나머지가 D/v 동안 뒤따른다"""
    tau=d*1e-3/v*.55;n=max(6,int(tau*5*FS));t=(np.arange(n)+.5)/FS/tau;p=np.sqrt(t)*np.exp(-t*1.1);p/=p.sum();q=np.zeros(n);q[0]=.62;q[1]=.38;return ((1-snap)*p+snap*q*r.uniform(.5,1.3))*(d/2.)**3*v
def panel(r,lo,hi,k,t60,slope,sec):
    """얇은 판: 모드가 촘촘하고 빨리 죽는다"""
    f=np.exp(r.uniform(np.log(lo),np.log(hi),k));return modes(f,t60*(300/f)**.35*r.uniform(.6,1.5,k),(f/500)**slope*r.normal(0,1,k),sec)
def rain(sec,mmh,name,vcar=11.):
    """앞유리와 지붕을 방울 하나하나가 치고, 창밖의 셀 수 없는 방울과 젖은 노면이 뒤에 깔린다"""
    r=rng(name);n=T(sec);out=np.zeros(n);low=0
    # 자리마다 판이 다르게 울리므로 유리 8곳, 지붕 14곳으로 나눈다
    for kind,spots,area,vc,tilt,args,g,cut in(('유리',8,1.4,vcar,.45,(700,12000,160,.006,.12,.02),1.,500),('지붕',14,1.9,0,1,(260,7000,170,.010,-.18,.04),.42,180)):
        y=np.zeros(n)
        for s in range(spots):
            q=rng(name+kind+str(s));t,d,v=drops(area/spots,mmh,sec,q,vc,tilt);x=np.zeros(n)
            for a,b,c in zip(t,d,v):put(x,a*FS,hit(b,c,q))
            y+=wrap(conv(x,panel(q,*args)),n)*q.uniform(.7,1.3)
        out+=g*unit(hp(y,cut))
    out=wrap(conv(out,cabin(rng('실내비'),wet=.22)),n)
    wash=shaped(n,r,[(100,-24),(400,-10),(1200,-3),(3000,0),(6000,-3),(11000,-9)])*(1+.04*slow(n,r,5,.5))
    tyre=shaped(n,r,[(60,-12),(120,0),(400,0),(1200,-14),(5000,-40)])*(1+.05*slow(n,r,6,.8))
    y=unit(out+.55*wash+.40*tyre);k=5.2;return np.sign(y)*np.where(np.abs(y)>k,k+(np.abs(y)-k)*.5,np.abs(y)) # 아주 센 방울만 눌러 준다
def wind(sec,name):
    """차 앞 기둥과 거울을 스치는 바람. 돌풍은 1초에 몇 번을 넘지 않고, 낮은 띠끼리는 함께, 높은 띠는 저마다 흔들린다"""
    r=rng(name);n=T(sec);x=shaped(n,r,[(40,-3),(90,0),(250,-6),(700,-13),(1500,-19),(3500,-26),(8000,-39),(14000,-54)])
    g=slow(n,r,2.2,.7,.35);out=np.zeros(n)
    for i,b in enumerate(bands(x,[80,160,320,640,1280,2560,5120])):
        own=slow(n,rng(name+str(i)),6,.5);m=.75*g+.45*own;out+=b*10**((.7+.22*i)*m/20)
    # 거울 모서리와 문틈의 가느다란 울림: 센 바람에서만 살짝 높아진다
    for f,d,q in((410,.020,9),(1180,.012,14),(2650,.010,18)):
        e=f*(1+.05*g);z=r.standard_normal(n);ph=2*np.pi*np.cumsum(e)/FS;w=lp(z,f/q,1);w2=lp(r.standard_normal(n),f/q,1);out+=d*(unit(w)*np.cos(ph)+unit(w2)*np.sin(ph))*10**(5*g/20)
    return out
def road(sec,kmh,name,wet=False):
    """타이어: 노면 거칠기가 접지면을 지나며 타이어와 차체를 흔든다. 뒷바퀴는 같은 자리를 조금 늦게 밟는다"""
    r=rng(name);n=T(sec);v=kmh/3.6;lag=T(2.7/v)
    e=shaped(n,r,[(12,0),(60,0),(200,-3),(600,-9),(2000,-20),(8000,-40)])*(1+.10*slow(n,r,3,.8)) # 노면이 조금씩 바뀐다
    # 이음매, 때운 자리, 잔돌: 앞바퀴 다음에 뒷바퀴
    q=rng(name+'이음');s=np.zeros(n)
    for _ in range(int(sec*1.5)):
        a=q.uniform(0,sec)*FS;w=T(q.uniform(.0035,.009));put(s,a,np.hanning(w)*q.uniform(.25,1.)**2*q.choice([-1,1])*7)
    e=e+s;e=e+.85*np.roll(e,lag)
    f=np.exp(q.uniform(np.log(38),np.log(900),70));h=modes(f,.10*(100/f)**.55*q.uniform(.6,1.4,70),(f/150)**-.65*q.choice([-1,1],70)*q.uniform(.4,1.2,70),.3)
    h+=modes([201,208],[.32,.30],[.9,-.8],.3)*1.0 # 타이어 속 공기 (200Hz 안팎 두 모드)
    low=unit(wrap(conv(e,h),n))
    # 무늬 토막: 길이가 다섯 가지라 한 음으로 모이지 않는다. 바퀴 한 바퀴마다 살짝 되풀이
    pitch=q.choice([.024,.0265,.029,.0315,.034],68);edge=np.cumsum(pitch);C=edge[-1];t=0;tr=np.zeros(n)
    for wheel,(g,o) in enumerate(((1,0),(.9,.37),(.8,.71),(.75,.13))):
        for turn in range(int(sec*v/C)+2):
            for d in edge:
                a=((turn*C+d+o*C)/v)%sec;put(tr,a*FS,np.array([g*(1+q.normal(0,.3))]))
    tr=curve(tr,[(200,-14),(500,-2),(750,0),(1100,-3),(2200,-14),(6000,-34)])
    air=shaped(n,r,[(300,-16),(700,-5),(1000,0),(1700,-3),(3500,-14),(8000,-30)])*(1+.10*slow(n,r,8,.4))
    x=low+.26*unit(tr)+(.62 if not wet else .9)*air
    # 차체와 바닥 흡음재를 지난 뒤
    return curve(x,[(20,-22),(45,-9),(90,-3),(180,0),(450,0),(900,-1),(1800,-6),(4000,-16),(10000,-31)])
if __name__=='__main__':
    import soundfile as sf,sys,time
    o=sys.argv[1]
    for k,x in(('rain',rain(6,11,'비')),('wind',wind(6,'바람')),('road',road(6,60,'길'))):
        sf.write(f'{o}/{k}.wav',x/np.abs(x).max()*.8,FS)
