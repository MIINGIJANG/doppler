"""소리를 만드는 데 두루 쓰는 도구. 44.1kHz에서 만들고 마지막에 묶음의 22.05kHz로 내린다. 방법과 출처는 METHODS.md"""
import hashlib,numpy as np
from numba import njit
from scipy import signal
FS=44100
def rng(name):return np.random.default_rng(int(hashlib.sha256(name.encode()).hexdigest()[:12],16))
def T(sec):return int(round(sec*FS))
def ts(sec):return np.arange(T(sec))/FS
def rms(x):return float(np.sqrt(np.mean(np.square(x))+1e-20))
def unit(x):return x/rms(x)
def db(v):return 10**(v/20)

# ---- 잡음 ----
def shaped(n,r,pts,loop=False):
    """pts=[(Hz,dB),...]를 로그 주파수로 이은 모양의 가우스 잡음. FFT로 만들어 처음과 끝이 저절로 이어진다"""
    f=np.fft.rfftfreq(n,1/FS);p=np.array(sorted(pts),float);g=np.interp(np.log(np.maximum(f,1)),np.log(p[:,0]),p[:,1])
    z=(r.standard_normal(len(f))+1j*r.standard_normal(len(f)))*10**(g/20);z[0]=0
    return unit(np.fft.irfft(z,n))
def slow(n,r,fc,slope=1.,lo=0.):
    """느린 흔들림. fc(Hz)까지 1/f^slope, 그 위는 빠르게 준다. 크기 1, 원처럼 이어진다"""
    f=np.fft.rfftfreq(n,1/FS);g=np.where(f>lo,1/np.maximum(f,.05)**slope,0)/(1+(f/fc)**4);g[0]=0
    x=np.fft.irfft((r.standard_normal(len(f))+1j*r.standard_normal(len(f)))*g,n);return x/x.std()
def curve(x,pts):
    """dB 곡선으로 거르기 (영위상, 원형)"""
    n=len(x);f=np.fft.rfftfreq(n,1/FS);p=np.array(sorted(pts),float);g=np.interp(np.log(np.maximum(f,1)),np.log(p[:,0]),p[:,1]);return np.fft.irfft(np.fft.rfft(x)*10**(g/20),n)
def bands(x,edges):
    """코사인 창으로 겹쳐 나눈 띠. 더하면 원래대로"""
    n=len(x);f=np.fft.rfftfreq(n,1/FS);X=np.fft.rfft(x);lf=np.log2(np.maximum(f,1));c=np.log2(np.array(edges,float));out=[]
    for i in range(len(c)):
        w=np.zeros(len(f))
        if i==0:w[lf<=c[0]]=1
        else:q=(lf>c[i-1])&(lf<=c[i]);w[q]=.5-.5*np.cos(np.pi*(lf[q]-c[i-1])/(c[i]-c[i-1]))
        if i==len(c)-1:w[lf>c[-1]]=1
        else:q=(lf>c[i])&(lf<=c[i+1]);w[q]=.5+.5*np.cos(np.pi*(lf[q]-c[i])/(c[i+1]-c[i]))
        out.append(np.fft.irfft(X*w,n))
    return out
def hp(x,f,o=2):return signal.sosfilt(signal.butter(o,f,'hp',fs=FS,output='sos'),x)
def lp(x,f,o=2):return signal.sosfilt(signal.butter(o,f,'lp',fs=FS,output='sos'),x)
def bp(x,a,b,o=2):return signal.sosfilt(signal.butter(o,[a,b],'bp',fs=FS,output='sos'),x)
def peak(x,f,q,g):
    A=10**(g/40);w=2*np.pi*f/FS;a=np.sin(w)/2/q;return signal.lfilter([1+a*A,-2*np.cos(w),1-a*A],[1+a/A,-2*np.cos(w),1-a/A],x)

# ---- 울리는 물체: 모드마다 줄어드는 사인 하나 ----
def modes(f,t60,a,sec,ph=None):
    t=ts(sec);y=np.zeros(len(t))
    for i,(q,d,g) in enumerate(zip(f,t60,a)):
        if q<FS*.45:y+=g*np.exp(-6.91*t/d)*np.sin(2*np.pi*q*t+(0 if ph is None else ph[i]))
    return y
def conv(x,h):return signal.fftconvolve(x,h)
def wrap(x,n):
    """넘친 꼬리를 앞에 겹쳐 고리로 만든다"""
    y=np.zeros(n);
    for i in range(0,len(x),n):s=x[i:i+n];y[:len(s)]+=s
    return y
def put(y,at,p,loop=True):
    """소수 표본 자리에 짧은 소리 하나를 더한다"""
    i=int(np.floor(at));f=at-i;q=np.zeros(len(p)+1);q[:-1]+=p*(1-f);q[1:]+=p*f;n=len(y)
    if loop:
        k=(i+np.arange(len(q)))%n;np.add.at(y,k,q)
    elif i<n:
        a=max(0,-i);e=min(len(q),n-i)
        if e>a:y[i+a:i+e]+=q[a:e]

# ---- 관: 길이 L(초)을 오가며 끝에서 g만큼, 높은 소리는 덜 되돌아온다 ----
@njit(cache=True)
def _pipe(x,L,g,a,y,drift):
    n=len(x);z=0.
    for i in range(n):
        d=L*(1+drift[i]);k=int(d);f=d-k;p=0.
        if i-k-1>=0:p=y[i-k]*(1-f)+y[i-k-1]*f
        z+=(1-a)*(p-z);y[i]=x[i]+g*z
def pipe(x,sec,g,cut=2500,drift=None):
    y=np.zeros(len(x));_pipe(x.astype(np.float64),sec*FS,g,np.exp(-2*np.pi*cut/FS),y,np.zeros(len(x)) if drift is None else drift);return y

# ---- 자리 ----
def cabin(r,rt=.05,sec=.12,near=1.,size=1.,wet=1.):
    """차 안 울림: 유리와 문에 튄 반사 몇 개와 아주 짧은 꼬리. 반사는 겹겹이 번져 한 음으로 뭉치지 않는다"""
    n=T(sec);h=np.zeros(n);h[0]=near;t=np.arange(n)/FS
    for _ in range(9):
        at=r.uniform(.0014,.009)*size;w=r.standard_normal(int(r.uniform(14,60)));w*=np.hanning(len(w));w/=np.sqrt((w**2).sum());put(h,at*FS,w*.17*wet*np.exp(-at/.008),False)
    tail=np.zeros(n) # 띠마다 줄어드는 빠르기가 다르다. 180Hz 아래는 방이 작아 울림이 아니라 눌림이라 뺀다
    for lo,hi,k,g in((180,450,1.4,.7),(450,1200,1.1,1.),(1200,3500,1.,1.),(3500,9000,.6,.8)):
        q=signal.sosfiltfilt(signal.butter(1,[lo,hi],'bp',fs=FS,output='sos'),r.standard_normal(n));tail+=g*q/q.std()*np.exp(-6.91*t/(rt*k))
    tail*=1-np.exp(-t/.003);return h+.42*wet*tail/np.sqrt((tail**2).sum())
def lpz(x,c,o=1):return signal.sosfiltfilt(signal.butter(o,c,'lp',fs=FS,output='sos'),x)
def street(r,sec=.9,wall=(16,48),level=1.,ground=.0032):
    """길거리: 땅에 한 번 튄 소리(거친 아스팔트라 높은 쪽은 흩어진다), 늦게 돌아오는 건물 벽, 성긴 꼬리. 곧장 온 소리보다 12dB쯤 작다"""
    n=T(sec);h=np.zeros(n);h[0]=1;t=np.arange(n)/FS;g=np.zeros(T(.004));g[T(.001)]=1;put(h,ground*FS-T(.001),lpz(g,1500)*.34,False)
    for w in r.uniform(*wall,7):
        m=int(r.uniform(180,900));q=lpz(np.r_[r.standard_normal(m)*np.hanning(m),np.zeros(60)],r.uniform(1500,4500));put(h,2*w/343*FS,q/np.sqrt((q**2).sum())*.075*level*r.uniform(.6,1.3),False)
    q=lpz(r.standard_normal(n),2600)*np.exp(-6.91*t/.8)*(1-np.exp(-t/.04));return h+level*.13*q/np.sqrt((q**2).sum())
def far(x,m):
    """m미터 공기를 지나며 높은 소리가 준다 (습도 60% 안팎의 어림)"""
    return curve(x,[(30,0),(1000,-.004*m),(2000,-.010*m),(4000,-.028*m),(8000,-.09*m),(16000,-.28*m)])
def soft(x,d=1.):return np.tanh(d*x)/np.tanh(d)

# ---- 마무리 ----
def seam(x,n,fade):
    """n표본 고리로: 뒤 fade초를 앞에 섞는다 (같은 힘으로)"""
    k=T(fade);assert len(x)>=n+k;y=x[:n].copy();w=np.sin(np.linspace(0,np.pi/2,k));y[:k]=x[:k]*w+x[n:n+k]*np.cos(np.linspace(0,np.pi/2,k));return y
def edges(x,a=.003,b=.02):
    x=x.copy();i,j=T(a),T(b);x[:i]*=.5-.5*np.cos(np.pi*np.arange(i)/i);x[-j:]*=.5+.5*np.cos(np.pi*np.arange(j)/j);return x
def half(x):return signal.resample_poly(x,1,2,window=('kaiser',9))
