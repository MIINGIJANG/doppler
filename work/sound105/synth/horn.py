"""경적: 전자석이 쇳덩이를 당기고, 당겨지면 스위치가 끊겨 되돌아가며 부딪힌다. 그 부딪힘이 진동판과 나팔을 울린다"""
from lib import *
OS=8
@njit(cache=True)
def _nucleus(n,h,m,c,k,F,gapc,xo,kc,cc,volt,tau,dith,force,vel):
    x=0.;v=0.;i=0.;on=True
    for s in range(n):
        if on and x>xo:on=False
        elif (not on) and x<xo*.35:on=True
        tgt=volt[s] if on else 0.
        i+=(tgt-i)*h/(tau if on else tau*.16)
        fm=F*i*i/(1.-.45*x/gapc)**2 if x<gapc*1.6 else F*i*i*3.
        fc=0.
        if x>gapc:
            d=x-gapc;fc=kc*d**1.4*(1+cc*v)
            if fc<0:fc=0.
        a=(fm*(1+dith[s])-c*v-k*x-fc)/m;v+=a*h;x+=v*h
        if s%8==0:force[s//8]=fc;vel[s//8]=v
def unitone(f0,on,sec,name,F=17.):
    """울림쇠 하나. on=[(시작,끝)] 누른 때"""
    r=rng(name);n=T(sec)*OS;h=1/FS/OS;m=.058;w=2*np.pi*f0*.93;k=m*w*w;volt=np.zeros(n)
    for a,b in on:volt[T(a)*OS:T(b)*OS]=1
    d=np.interp(np.arange(n),np.arange(0,n+64,64),r.normal(0,.012,n//64+2));fo=np.zeros(T(sec));v=np.zeros(T(sec))
    _nucleus(n,h,m,2*.035*m*w,k,F,7.2e-5,6.2e-5,2.6e9,.25,volt,.0011,d,fo,v);return fo,v
def tune(f0,name):
    """두드려 보고 음 높이를 맞춘다"""
    t=f0
    for _ in range(4):
        _,v=unitone(t,[(0,.6)],.6,name);P=np.abs(np.fft.rfft(v[T(.2):]*np.hanning(len(v)-T(.2)),2**18));f=np.fft.rfftfreq(2**18,1/FS);q=(f>f0*.6)&(f<f0*1.6);t*=f0/f[q][np.argmax(P[q])]
    return t
def horn(notes,on,sec,name,kind='snail'):
    r=rng(name);y=np.zeros(T(sec))
    for j,f0 in enumerate(notes):
        fo,v=unitone(tune(f0,name+str(j)),on,sec,name+str(j));fo=fo/(fo.max()+1e-9);v=v/(np.abs(v).max()+1e-9)
        # 진동판: 첫 모드가 1kHz 위에 있다
        f=np.array([1180,1720,2350,2900,3480,4300,5600,7100])*r.uniform(.95,1.05,8);d=modes(f,np.array([.02,.017,.014,.013,.011,.008,.006,.005]),np.array([.5,.8,1.,.9,.6,.35,.2,.12])*r.choice([-1,1],8),.03)
        hit=conv(fo,d)[:len(y)];hit/=np.abs(hit).max()+1e-9
        if kind=='snail':
            # 달팽이 나팔: 350Hz 아래는 못 나가고 나팔 길이에 맞는 배음이 산다
            u=hp(.62*v+1.15*hit,360,2);u=pipe(u,2*.36/345,-.42,4200);u=curve(u,[(200,-14),(400,3),(900,5),(1500,0),(2600,0),(3600,2),(5500,3),(8000,-2),(12000,-10)])
        else:u=.25*hp(v,300)+hit
        y+=unit(u)*[1,.92,.8][j]
    return y
def air(notes,on,sec,name,du=.34,sharp=1.1,refl=-.72,cut=3800,eq=((100,-14),(250,-2),(600,0),(1500,1),(3000,1),(6000,-6),(12000,-24)),leak=.10):
    """트럭 에어혼: 압축 공기가 진동판을 밀어 열고 닫는다. 압력이 차는 동안 높이가 밀려 올라가고, 끊기면 처지며 샌다"""
    r=rng(name);n=T(sec);p=np.zeros(n);y=np.zeros(n);k=1/(FS*.045);k2=1/(FS*.07);z=0;gate=np.zeros(n)
    for a,b in on:gate[T(a):T(b)]=1
    for i in range(n):z+=(gate[i]-z)*(k if gate[i] else k2);p[i]=z
    for j,f0 in enumerate(notes):
        w=slow(n,r,6)*.0022;f=f0*(.90+.10*np.clip(p*1.05,0,1)**.6)*(1+w);ph=np.cumsum(f)/FS;x=ph%1;open_=np.clip((p-.16)/.84,0,1)
        # 밸브가 열린 동안만 공기가 지나간다: 뾰족한 펄스. 압력이 셀수록 더 날카롭다
        duty=du-.08*p;e=np.where(x<duty,np.maximum(0,np.sin(np.pi*x/duty))**(sharp+1.4*p),0)*open_
        q=pipe(np.diff(e,prepend=0)*8,2*(345/f0/4)/345,refl,cut);q+=.5*np.abs(q).max()*0
        y+=unit(hp(q,f0*.7))*open_**.8*[1,.9,.85,.7][j]
    y=curve(y,eq)
    return y+leak*shaped(n,r,[(300,-14),(1500,-3),(5000,0),(11000,-9)])*p*(1+1.6*(1-gate)*(p>.02))
def out(y,sec):return edges(conv(y,street(rng('길')))[:T(sec)])
def car():return out(horn([402,503],[(.02,.34),(.55,1.5)],2.1,'승용차'),2.6)
def car2():return out(horn([350,440],[(.02,.34),(.55,1.5)],2.1,'원반','disc'),2.6)
def lorry():return out(air([302,372,451],[(.02,1.6)],2.5,'트럭',du=.18,sharp=.8,refl=-.35,cut=7000,eq=((100,-20),(250,-8),(600,0),(1500,3),(3000,1),(5000,-5),(8000,-13),(12000,-22))),3)
if __name__=='__main__':
    import soundfile as sf,sys
    for k,f in(('horn',car),('horn-disc',car2),('airhorn',lorry)):y=f();sf.write(f'{sys.argv[1]}/{k}.wav',y/np.abs(y).max()*.8,FS)
