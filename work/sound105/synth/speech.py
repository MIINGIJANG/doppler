"""말소리와 라디오. 말은 공개 음성 합성 모델(Supertonic 3)로 지은 대본을 읽힌 것(voice/)이고, 여기서 자리와 기계를 입힌다.
라디오 음악은 악보부터 여기서 지어 낸 네 마디다."""
from pathlib import Path
from lib import *
import soundfile as sf
V=Path(__file__).resolve().parent.parent/'voice'
def take(k):x,sr=sf.read(V/f'{k}.flac');assert sr==FS;return x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))
def press(x,th=-14,ratio=3.,at=.004,rel=.12):
    """작은 소리는 두고 큰 소리만 눌러 고르게"""
    e=np.zeros(len(x));z=0;a=np.exp(-1/(at*FS));b=np.exp(-1/(rel*FS))
    for i,v in enumerate(np.abs(x)):z=v+(a if v>z else b)*(z-v);e[i]=z
    l=20*np.log10(e+1e-6);return x*10**(-np.maximum(0,l-th)*(1-1/ratio)/20)
def row(parts):
    n=max(int(at*FS)+len(x) for at,x in parts);y=np.zeros(n)
    for at,x in parts:i=int(at*FS);y[i:i+len(x)]+=x
    return y
def chat():
    """운전석과 옆자리. 앞을 보고 말해 유리에 튀어 들리므로 높은 소리가 조금 죽고 차 안 울림이 붙는다"""
    p=[take(f'chat{i}') for i in(1,2,3,4)];off=lambda x:curve(x,[(80,-6),(160,0),(1500,1),(4000,-1),(9000,-5)]);at=0;o=[]
    for x,g,gap in zip(p,(1,.85,1,.92),(.22,.35,.12,0)):o.append((at,off(x)*g));at+=len(x)/FS+gap
    return edges(conv(row(o),cabin(rng('대화'),wet=.5)),.01,.1)
def nav():
    """내비: 두 음 알림 뒤에 안내. 휴대폰이나 계기판의 작은 스피커라 300Hz 아래가 없고 가운데가 조금 튄다"""
    from things import ding
    a=np.zeros(T(.75))
    for t,f in((0,1047),(.17,1397)):put(a,t*FS,.55*ding(f,.5,'안내'+str(f),.7),False)
    x=row([(0,a*2.2),(.62,press(take('nav1'),-6,2.5)),(.62+len(take('nav1'))/FS+.28,press(take('nav2'),-6,2.5))])
    x=lp(hp(x,280,2),9500,2);x=peak(peak(x,850,1.4,2.5),2700,1.6,3.5);x=soft(x/np.abs(x).max()*.8,1.15);return edges(conv(x,cabin(rng('내비'),wet=.35)),.003,.08)
# ---- 라디오 음악 ----
def ep(f,d,v,r):
    """전기 피아노: 소리굽쇠 배음이 먼저 반짝이고 금세 사라진다"""
    t=ts(d);i=1.6*v*np.exp(-t/.25);return v*(np.sin(2*np.pi*f*t+i*np.sin(2*np.pi*f*t))+.22*np.sin(2*np.pi*f*14*t)*np.exp(-t/.035)*v)*np.exp(-t/(.9*(260/f)**.4))*np.minimum(1,t/.003)*np.minimum(1,(d-t)/.05)
def pluck(f,d,v,r):
    """줄: 튕긴 잡음이 줄을 오가며 닳는다 (Karplus-Strong)"""
    n=T(d);x=np.zeros(n);k=int(FS/f);x[:k]=lp(r.standard_normal(k),f*7,1);y=pipe(x,1/f,.994,2600);return v*unit(y)*np.minimum(1,(np.arange(n)[::-1])/900)
def music(sec):
    r=rng('라디오 음악');b=60/92;n=T(sec+2);y=np.zeros(n);C=[(174.6,(349.2,440,523.3,659.3)),(196,(349.2,440,493.9,587.3)),(164.8,(329.6,392,493.9,587.3)),(220,(329.6,392,440,523.3))];bar=0;t=0
    while t<sec+.5:
        root,ch=C[bar%4];sw=lambda q:q*b+(b*.06 if (q*2)%2 else 0)+r.normal(0,.004)
        for q,d,v in((0,1.4,.8),(1.5,.6,.5),(2.5,1.3,.65)):
            for j,f in enumerate(ch):put(y,(t+sw(q)+.008*j)*FS,.16*ep(f,d*b+.3,v*r.uniform(.85,1.1),r),False)
        for q,m in((0,1),(1.5,1),(2,1.5),(3,1),(3.5,1.122)):put(y,(t+sw(q))*FS,.17*pluck(root/2*m,.55*b,1,r),False)
        for q in(0,2.5):e=ts(.22);put(y,(t+sw(q))*FS,.95*np.sin(2*np.pi*(52*e+34*.03*(1-np.exp(-e/.03))*2))*np.exp(-e/.075),False)
        for q in(1,3):e=ts(.2);put(y,(t+sw(q))*FS,.34*(modes([186,331],[.12,.08],[1,.6],.2)+1.1*bp(r.standard_normal(len(e)),900,7500,1)*np.exp(-e/.055)),False)
        for q in np.arange(0,4,.5):e=ts(.07);put(y,(t+sw(q))*FS,.12*r.uniform(.5,1)*(1.3 if q%1 else 1)*hp(r.standard_normal(len(e)),6500,2)*np.exp(-e/.02),False)
        if bar%2==0:
            for q,f in((.5,783.99),(1,880),(2,659.3),(3,698.5)):put(y,(t+sw(q))*FS,.11*ep(f,.8*b,.7,r),False)
        t+=4*b;bar+=1
    return y[:T(sec)]
def radio():
    """음악이 흐르다 아나운서가 말하면 뒤로 물러난다. 방송국 압축과 문짝 스피커를 지난다"""
    a,b=take('radio1'),take('radio2');t0=2.7;t1=t0+len(a)/FS+.22;end=t1+len(b)/FS+.5;m=music(end);n=len(m);t=np.arange(n)/FS
    duck=10**(np.interp(t,[0,t0-.35,t0,end-.45,end-.1],[0,0,-13,-13,-9])/20);v=row([(t0,a),(t1,b),(0,np.zeros(n))])[:n];v=peak(hp(v,95),3600,1.2,2.5)
    x=press(.30*v+unit(m)*.30*duck,-13,3.5);x=curve(x,[(50,-14),(90,-2),(180,1),(600,0),(2500,1.5),(6000,0),(11000,-7),(15000,-22)]);return edges(conv(soft(unit(x)*.24,1.2),cabin(rng('라디오'),wet=.35)),.03,.35)
if __name__=='__main__':
    import sys
    for k,f in dict(chat=chat,nav=nav,radio=radio,music=lambda:music(10.4)).items():x=f();sf.write(f'{sys.argv[1]}/{k}.wav',x/np.abs(x).max()*.85,FS);print(k,round(len(x)/FS,2))
