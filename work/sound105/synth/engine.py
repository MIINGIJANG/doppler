"""네 박자 엔진: 실린더마다 배기 압력 펄스를 하나씩 내고, 관과 머플러, 차체를 지나게 한다"""
from lib import *
def pulse(rpm,load,r):
    """배기 밸브가 열릴 때의 압력. 확 올랐다가 식으며 늘어지고, 피스톤이 밀어내는 낮은 언덕이 따라온다"""
    cyc=120/rpm;d=cyc*.30;t=np.arange(max(24,int(d*FS)))/FS;x=t/d
    up=1-np.exp(-x*38);blow=up*np.exp(-x*(9+3*(1-load)));push=.28*np.sin(np.pi*np.clip((x-.18)/.82,0,1))**2
    return (blow*(.35+.65*load)+push*(.5+.5*load))
def run(rpm,load,name,cyl=4,order=None,sec=None,cov=.07,uneven=.006,primary=(.36,.41,.44,.39),gap=None):
    """rpm(t), load(t): 배열. 나오는 것: 배기, 흡기, 차체, 밸브 소리"""
    r=rng(name);n=len(rpm);phase=np.cumsum(rpm/120)/FS;ex=np.zeros(n);intake=np.zeros(n);body=np.zeros(n);tick=np.zeros(n);flow=np.zeros(n)
    gap=np.arange(cyl)/cyl if gap is None else np.array(gap);gain=1+r.normal(0,.05,cyl);late=r.normal(0,uneven,cyl) if cyl>1 else np.zeros(1);k0,k1=int(phase[0])-1,int(phase[-1])+2
    slowc=1+cov*.6*np.interp(np.arange(k0,k1),np.linspace(k0,k1,max(4,(k1-k0)//7)),r.standard_normal(max(4,(k1-k0)//7)))
    for c in range(k0,k1):
        for i in range(cyl):
            at=c+gap[i]+late[i]+r.normal(0,.0012+.0024*cov/.07)
            s=np.interp(at,phase,np.arange(n),left=-1,right=-1)
            if s<=0:continue
            j=int(s);ld=load[j];q=rpm[j];g=gain[i]*slowc[c-k0]*(1+r.normal(0,cov))
            p=pulse(q,ld,r)*g;put(ex,s+primary[i%len(primary)]/480*FS,p,False);put(flow,s,np.clip(p,0,None),False)
            # 터지는 힘은 배기보다 먼저 차체를 친다. 짧을수록 높은 소리까지 친다
            e=int(.0011*FS);put(body,s-.22*120/q*FS,g*(.3+.7*ld)*np.hanning(e)*(.55+r.normal(0,.9,e)),False)
            m=int(.22*120/q*FS);put(intake,s+.3*120/q*FS,-g*(.25+.75*ld)*np.sin(np.pi*np.arange(m)/m)**1.5,False)
            put(tick,s+.02*120/q*FS,np.array([.7*(1+r.normal(0,.35))]),False);put(tick,s+.31*120/q*FS,np.array([.5*(1+r.normal(0,.35))]),False)
    return dict(ex=ex,flow=flow,intake=intake,body=body,tick=tick,phase=phase)
def exhaust(e,name,main=2.6,tail=.55,muffler=.75,hiss=.10,cut=1800,rough=.5,top=2200):
    """모인 관, 머플러 네 칸(길이가 서로 달라 저마다 다른 높이를 삼킨다), 꼬리관. 나가는 소리는 압력의 변화에 비례한다"""
    r=rng(name+'관');n=len(e['ex']);c=510.;w=slow(n,r,3)*.0015
    # 뜨거운 배기가 밸브 틈을 빠져나가며 소용돌이친다: 펄스마다 그 크기만큼의 거친 잡음이 함께 관으로 들어간다.
    # 실제 엔진은 500Hz 위에서 배음보다 이 잡음이 앞선다. 그래서 펄스 자체는 top 위를 깎고 잡음이 그 자리를 채운다
    boil=shaped(n,r,[(60,-10),(200,0),(500,0),(1000,-5),(2000,-13),(4000,-23),(8000,-36),(15000,-52)]);src=lp(e['ex'],top,2)+rough*boil*np.clip(e['ex'],0,None)**.8
    x=pipe(src,2*.62/c,-.32,cut,w);x=pipe(x,2*main/c,-.52,cut,w)
    y=np.zeros(n)
    for L,g in((.21,1.),(.29,.9),(.37,.8),(.46,.7)):y+=g*(x-muffler*pipe(x,2*L/c,.35,cut*1.2)*.62)
    y=pipe(y,2*tail/c,-.38,cut)
    jet=shaped(n,r,[(60,-20),(300,-3),(700,0),(1600,-4),(4000,-13),(9000,-26),(16000,-40)]);f=lp(e['flow'],900,1);f=f/(np.abs(f).max()+1e-9)
    out=np.diff(y,prepend=y[0])*FS/2500;out=unit(out)+hiss*jet*(.25+1.6*np.clip(f,0,None)**1.4);return hp(out,28)
def induction(e,name):
    r=rng(name+'흡기');n=len(e['intake']);x=e['intake'];x=pipe(x,2*.55/345,-.5,1500);x=peak(peak(peak(x,92,3,9),240,4,7),510,5,5)
    j=shaped(n,r,[(100,-12),(600,0),(2200,-4),(7000,-18)]);return unit(hp(np.diff(x,prepend=x[0]),35))+.18*j*np.clip(-lp(e['intake'],700,1),0,None)/(np.abs(e['intake']).max()+1e-9)*2
def block(e,name,sec=.09):
    """엔진 몸통과 차체: 촘촘한 모드 80개를 친다"""
    r=rng(name+'몸');f=np.exp(r.uniform(np.log(70),np.log(2600),80));a=(f/300)**-.55*r.choice([-1,1],80)*r.uniform(.4,1.2,80);h=modes(f,.012+14/f*r.uniform(.6,1.5,80),a,sec)
    return unit(conv(e['body'],h)[:len(e['body'])])
def valves(e,name,lo=1800,hi=7500):
    r=rng(name+'밸브');f=np.exp(r.uniform(np.log(lo),np.log(hi),26));h=modes(f,r.uniform(.004,.013,26),r.normal(0,1,26),.02);return unit(conv(e['tick'],h)[:len(e['tick'])])
