"""차 안팎의 작은 물건: 릴레이, 창문 모터, 송풍기, 방지턱, 브레이크, 경보기, 종, 알림음"""
from lib import *
def clicks(name,hits,body,bodyt,cav,sec=.07):
    """접점이 붙으며 두세 번 튄다. 플라스틱 몸통이 짧게, 계기판 속 빈 곳이 낮게 울린다"""
    r=rng(name);x=np.zeros(T(sec))
    for at,g in hits:w=np.hanning(int(r.uniform(4,7)));put(x,at*FS,w*g*r.choice([-1,1]),False)
    f=np.array(body);h=modes(f,np.array(bodyt),r.uniform(.5,1.1,len(f))*r.choice([-1,1],len(f)),.04)+.22*modes(np.array(cav),np.array([.016,.012,.009])[:len(cav)],np.array([.9,.7,.5])[:len(cav)],.06)[:T(.04)]
    return conv(x,h)[:len(x)]
def blink(n_cycles=4):
    """방향지시등: 똑(붙음)과 딱(떨어짐)이 다르고 간격은 1분에 87번. 매번 튀는 모양이 조금씩 다르다"""
    per=60/87;n=T(per*n_cycles);y=np.zeros(n);r=rng('깜빡')
    room=cabin(rng('계기판'),wet=.35)
    for i in range(n_cycles):
        j=lambda:r.normal(0,1)
        a=clicks(f'붙음{i}',[(.002,1),(.0043+.0002*j(),.45),(.0071+.0004*j(),.22)],[2350,3440,4980,7200,9800],[.0065,.0055,.004,.003,.0025],[520,960,1480])
        b=clicks(f'떨어짐{i}',[(.002,.8),(.0032,.5)],[1780,2680,4100,5900,8200],[.0075,.006,.0045,.003,.002],[430,810,1280])
        put(y,(i*per+.02)*FS,a*(1+.06*j()));put(y,(i*per+.02+per*.52)*FS,b*.8*(1+.06*j()))
    return wrap(conv(y,room),n)
def window(sec=3.3):
    """창문: 모터가 확 돌기 시작해 유리 무게로 처졌다가 끝에서 턱 막힌다. 웜기어 100Hz, 정류자 1kHz 안팎, 고무에 유리가 쓸린다"""
    r=rng('창문');n=T(sec);t=np.arange(n)/FS;go=.10;end=sec-.34
    s=np.where(t<go,0,1-np.exp(-(t-go)/.045))*(1-.07*np.sin(np.pi*np.clip((t-go)/(end-go),0,1)))*(1+.012*slow(n,r,7,.6));s*=np.where(t>end,np.exp(-(t-end)/.028),1)
    rot=np.cumsum(s*103)/FS;y=np.zeros(n) # 웜 나사 한 바퀴
    for k,g in((1,1.),(2,.62),(3,.34),(4,.20),(6,.12)):y+=g*np.sin(2*np.pi*k*rot+r.uniform(0,6)+.5*slow(n,r,12,.4))
    com=np.zeros(n)
    for k,g in((9,.18),(10,1.),(11,.2),(20,.42),(30,.16),(40,.07)):com+=g*np.sin(2*np.pi*k*rot+r.uniform(0,6)+.9*np.sin(2*np.pi*rot)+.8*slow(n,r,25,.3))
    brush=shaped(n,r,[(200,-20),(1500,-3),(3500,0),(7000,-6),(12000,-16)])*(1+.6*np.maximum(0,np.sin(2*np.pi*10*rot)))*(1+.25*np.sin(2*np.pi*rot))
    f=np.exp(r.uniform(np.log(120),np.log(3200),46));door=modes(f,.030*(300/f)**.4,(f/400)**-.35*r.normal(0,1,46),.12)
    m=conv(.55*y+.30*com+.22*brush,door)[:n]*s**1.6
    # 고무: 붙었다 미끄러졌다 하는 자잘한 긁힘
    z=np.zeros(n);a=go
    while a<end:a+=r.exponential(1/520);put(z,a*FS,np.array([r.lognormal(0,.6)*r.choice([-1,1])]),False)
    rub=bp(z,260,2600,1)*(1+.35*slow(n,r,9,.4));rub*=np.clip(s,0,1)
    thud=np.zeros(n);h=modes([58,92,141,215,390,720],[.12,.10,.07,.05,.03,.02],[1,.9,.7,.5,.35,.2],.25);put(thud,end*FS,h,False);put(thud,go*FS,h[:T(.05)]*.22,False)
    g=shaped(n,rng('기어'),[(150,-10),(400,0),(1400,-1),(3000,-6),(7000,-16)])*np.maximum(0,1+.7*np.sin(2*np.pi*2*rot)+.3*slow(n,r,30,.2))*s**1.3
    x=unit(m)*.95+.26*g+unit(rub)*.30+3.2*thud/np.abs(thud).max();x=curve(x,[(60,-12),(130,-3),(250,0),(1400,0),(3000,-5),(6000,-15),(12000,-30)])
    return edges(conv(x,cabin(rng('문짝'),wet=.35))[:n])
def fan(sec=5):
    """송풍기: 날개 바람과 통로 울림. 날개 지나는 음은 아주 옅게"""
    r=rng('바람개비');n=T(sec);x=shaped(n,r,[(40,-8),(120,-1),(300,0),(700,-5),(1600,-11),(4000,-20),(9000,-34)]);y=x.copy()
    for d,g in((.0031,-.35),(.0047,.28),(.0082,-.2)):y+=g*np.roll(x,T(d))
    w=slow(n,r,4,.7);k=round(31.4*sec)/sec;ph=2*np.pi*np.arange(n)*k/FS
    for q,g in((1,.05),(2,.03),(41,.022),(82,.010)):y+=g*np.sin(q*ph+.02*w+r.uniform(0,6))*(1+.4*w)
    return unit(y)*(1+.035*w)
def bump(kmh=32,sec=1.6):
    """방지턱: 앞바퀴가 치고 넘고, 뒷바퀴가 뒤따른다. 서스펜션이 받치며 차체가 쿵, 바닥판이 텅, 내장재가 달그락"""
    r=rng('턱');n=T(sec);x=np.zeros(n);lag=2.7/(kmh/3.6)
    for at,g,w in((.09,1.,.0060),(.09+.058,.38,.0075),(.09+lag,.80,.0055),(.09+lag+.062,.30,.0070)):
        # 칠 때마다 눌린 정도가 달라 울리는 높이도 조금씩 다르다
        f=np.array([46,63,88,113,152,205,290,420])*r.uniform(.93,1.07);body=modes(f,[.20,.17,.14,.11,.085,.065,.045,.03],np.array([.5,.8,1.,.95,.75,.6,.4,.28])*r.uniform(.6,1.3,8),.5)
        put(x,at*FS,conv(np.hanning(T(w)),body)*g,False)
        k=T(.09);z=r.standard_normal(k)*np.exp(-np.arange(k)/FS/.016)*np.minimum(1,np.arange(k)/FS/.002);put(x,at*FS,bp(z,110,1500,1)*g*38,False)
    f=np.exp(r.uniform(np.log(620),np.log(5200),40));trim=[modes(r.choice(f,10),r.uniform(.004,.016,10),r.normal(0,1,10),.04) for _ in range(9)]
    for at,g in((.10,1.),(.10+lag,.8)):
        for _ in range(38):
            a=at+r.exponential(.07);put(x,a*FS,trim[r.integers(9)]*g*r.lognormal(0,.7)*2.6*np.exp(-(a-at)/.15),False)
    x=curve(x,[(25,-18),(50,-6),(90,0),(400,0),(1500,0),(5000,-4),(10000,-14)]);return edges(conv(x,cabin(rng('실내'),wet=.4))[:n],.002,.2)
# ---- 브레이크: 잡아 주는 힘이 미끄러지는 빠르기에 따라 줄어서 저절로 떤다 ----
@njit(cache=True)
def _squeal(n,f,z,g,vb,mu0,mu1,vs,nz,out):
    K=len(f);h=1./(44100*4);x=np.zeros(K);v=np.zeros(K);w2=(2*np.pi*f)**2;c=2*z*2*np.pi*f
    for i in range(n):
        for _ in range(4):
            u=0.
            for k in range(K):u+=v[k]
            rel=vb[i]-u;s=1. if rel>=0 else -1.;a=abs(rel);mu=s*(mu1+(mu0-mu1)*np.exp(-a/vs))*(1-np.exp(-a/(.02*vs+1e-9)))+nz[i]
            for k in range(K):
                acc=g[k]*mu*(1. if vb[i]>0 else 0.)-c[k]*v[k]-w2[k]*x[k];v[k]+=h*acc;x[k]+=h*v[k]
        s2=0.
        for k in range(K):s2+=v[k]*(1.+.12*k)
        out[i]=s2
def brake(sec=2.3):
    """버스가 서는 소리: 앞뒤 원판이 저마다 떨다 말다 하며 끼이익, 거의 섰을 때 낮게 그르렁, 멈추고 공기가 치익"""
    r=rng('제동');n=T(sec);t=np.arange(n)/FS;base=np.interp(t,[0,.06,.35,1.0,1.45,1.58,sec],[0,0,1.6,.62,.13,0,0]);y=np.zeros(n)
    for j,(f,mu,g,on) in enumerate((([1840.,2310.,3725.,5560.],.62,1.,.10),([2520.,2960.,4480.,7100.],.60,.7,.32),([1310.,3180.,4020.,6200.],.58,.5,.55))):
        # 원판이 한 바퀴 돌 때마다 두께가 조금 달라 잡는 힘이 오르내린다
        q=rng(f'원판{j}');turn=np.cumsum(base)/FS*9;vb=base*(1+.05*slow(n,q,20,.3))*(t>on);nz=(.10*q.standard_normal(n)+.14*np.sin(2*np.pi*turn+q.uniform(0,6))+.10*slow(n,q,9,.5));out=np.zeros(n)
        _squeal(n,np.array(f),np.array([.0016,.0028,.004,.006]),np.array([900.,620.,380.,200.]),vb,mu,.30,.22,nz,out)
        # 뜨거워지고 눌리는 힘이 바뀌며 높이가 조금씩 처지고 떨린다
        u=np.clip(np.arange(n)*1.+np.cumsum(.007*slow(n,q,9,.4)+.006*slow(n,q,70,0)-.03*np.clip((t-.7)/.9,0,1)),0,n-2);z=unit(np.interp(u,np.arange(n),out))*np.clip(1+.35*slow(n,q,20,.2)+.55*slow(n,q,130,0),0,None);y+=g*np.tanh(1.3*z)*np.interp(t,[on,on+.25,1.0,1.35,1.55],[0,.25,.75,1,.6])
    gro=np.zeros(n);q=rng('그르렁');low=np.interp(t,[1.15,1.3,1.5,1.58],[0,1,.8,0]);ph=0
    while ph<1.6:
        ph+=q.normal(1/118,.0009)
        if ph>1.15:put(gro,ph*FS,modes([118,236,410,690,1150],[.05,.04,.03,.02,.012],q.normal(0,1,5)*[1,.8,.7,.5,.3],.05)*np.interp(ph,t[::441],low[::441]),False)
    rub=shaped(n,r,[(300,-8),(1000,0),(3000,-5),(8000,-17)])*np.clip(base*2,0,1)*(1+.2*slow(n,r,18,.3))
    a=t-1.62;air=shaped(n,r,[(300,-22),(1200,-8),(3500,0),(9000,-4),(15000,-12)])*np.where(a>0,(1-np.exp(-a/.03))*np.exp(-np.maximum(a,0)/.22),0)
    return edges(conv(.9*unit(y)+.15*rub+.38*unit(gro)+.62*air,street(rng('정류장')))[:T(sec+.3)],.003,.2)
def speaker(x,lo=420,hi=5200,d=1.6):
    """값싼 나팔 스피커: 낮은 소리가 없고 가운데가 튀며 크게 틀면 찌그러진다"""
    y=hp(x,lo,3);y=peak(peak(peak(y,900,2.2,5),1900,2.5,6),3300,3,5);y=soft(unit(y)*.42,d);return lp(y,hi,3)
def beeper():
    """후진 경고음: 1250Hz 부저를 켰다 끈다. 네모파에 가까워 홀수 배음이 살고, 벽과 바닥에 되튄다"""
    r=rng('후진');per=.96;n=T(per);t=np.arange(n)/FS;ph=2*np.pi*1248*t+.05*np.sin(2*np.pi*61*t);on=np.clip(t/.004,0,1)*np.where(t<.47,1,np.exp(-(t-.47)/.004))
    x=np.sin(ph)+.30*np.sin(3*ph+.4)+.17*np.sin(5*ph+1.1)+.10*np.sin(2*ph)+.05*np.sin(7*ph);x*=on*(1+.03*np.sin(2*np.pi*9*t))
    return wrap(conv(speaker(x,600,8500,1.2)*on,street(r,.9,(9,30),.2)),n)
def garage():
    """주차장 출구 경보: 두 음이 번갈아 나는 전자 부저. 처마 밑 스피커라 울림이 붙는다"""
    r=rng('출차');n=T(1.2);t=np.arange(n)/FS;f=np.where(t%1.2<.6,1010,790);ph=2*np.pi*np.cumsum(f)/FS;x=np.tanh(2.2*np.sin(ph))+.25*np.sin(2*ph)
    e=np.clip((t%.6)/.006,0,1)*np.clip((.56-(t%.6))/.008,0,1);return wrap(conv(speaker(x*e,450,4800,1.5),street(r,1.0,(4,14),.3)),n)
def bell():
    """건널목 종: 쇠종을 전기 망치가 1초에 두 번쯤 친다. 화음이 아닌 배음이 저마다 다른 빠르기로 사라진다"""
    r=rng('건널목');per=.52;m=6;n=T(per*m);y=np.zeros(n);f0=742.;q=np.array([.5,1,1.19,1.51,2,2.52,2.69,3.01,4.17,5.43,6.8,8.2]);t60=np.array([3.2,3.4,2.6,2.1,1.9,1.5,1.4,1.2,.9,.7,.5,.36]);a=np.array([.3,.55,.45,.5,1.,.6,.6,.7,.75,.6,.5,.35])
    for i in range(m):
        # 맥놀이: 종이 완전히 둥글지 않아 배음마다 조금 다른 두 음으로 갈라진다
        g=a*(1+.12*r.standard_normal(12));h=modes(f0*q,t60,g*.6,1.6,r.uniform(0,6,12))+modes(f0*q*1.0028,t60*.95,g*.5,1.6,r.uniform(0,6,12));k=np.zeros(T(.004));k[:]=r.standard_normal(len(k))*np.hanning(len(k));h[:len(k)]+=k*2.
        put(y,(i*per+.004*r.standard_normal())*FS+200,h*(1+.05*r.standard_normal()))
    return wrap(conv(speaker(y,300,8000,1.1),street(rng('철길'),.9)),n)
def alarm():
    """도난 경보: 작은 사이렌이 네 가지 울음을 차례로 낸다"""
    r=rng('도난');n=T(6);t=np.arange(n)/FS;f=np.zeros(n);k=t%6
    f=np.select([k<1.5,k<3,k<4.5],[1500+1100*(2*np.abs((k/.25)%1-.5)),950+1900*((k/.5)%1),np.where((k/.11)%1<.5,2100,1250)],1100+1500*np.sin(np.pi*((k-4.5)/1.5))**2)
    ph=2*np.pi*np.cumsum(f)/FS;x=np.tanh(3*np.sin(ph));e=np.minimum(1,np.minimum((k%1.5)/.01,(1.5-(k%1.5))/.02));return wrap(conv(speaker(x*e,900,7500,1.4),street(r,1.0)),n)
# ---- 알림음: 두드린 유리와 나무의 배음을 빌린 짧은 음 ----
def ding(f,t60,name,bright=1.):
    r=rng(name);q=np.array([1,2.0,2.76,4.07,5.40,8.93]);h=modes(f*q,t60*np.array([1,.62,.42,.26,.17,.08]),np.array([1,.30,.26,.13,.08,.04])*np.array([1]+[bright]*5),t60*1.15,r.uniform(0,.6,6));a=T(.0025);h[:a]*=np.linspace(0,1,a);k=T(.0022);h[:k]+=.10*bright*r.standard_normal(k)*np.hanning(k);return h
def tune(seq,sec,name):
    y=np.zeros(T(sec))
    for i,(at,f,d,g) in enumerate(seq):put(y,at*FS,g*ding(f,d,name+str(i)),False)
    return edges(y,.0008,.03)
ALERT=dict(on=lambda:tune([(0,784,.5,.7),(.11,1175,.7,.8)],.75,'켬'),detect=lambda:tune([(0,1319,.42,1),(.13,1319,.42,1),(.30,1760,.8,1)],1.0,'감지'),near=lambda:tune([(0,1047,.34,1),(.16,1319,.34,1),(.32,1568,.34,1),(.48,1568,.6,1)],1.05,'가까움'),passed=lambda:tune([(0,1568,.5,.8),(.18,1175,.7,.8)],.9,'지나감'),end=lambda:tune([(0,1175,.45,.7),(.16,880,.45,.7),(.32,587,.8,.7)],1.05,'끝'))
if __name__=='__main__':
    import soundfile as sf,sys,time
    o=sys.argv[1]
    for k,f in dict(blink=blink,window=window,fan=fan,bump=bump,brake=brake,beeper=beeper,garage=garage,bell=bell,alarm=alarm,**ALERT).items():
        t=time.time();x=f();sf.write(f'{o}/{k}.wav',x/np.abs(x).max()*.8,FS);print(k,round(len(x)/FS,2),round(time.time()-t,1))
