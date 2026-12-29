"""합성 사이렌. 감지 비교 시험에만 쓰고 프로그램 묶음(bank.bin)에는 싣지 않는다.
  python3 work/sound105/synth/siren.py 폴더
도는 빠르기는 SAE J1849와 캘리포니아 규정의 범위(웨일 분당 10~30번, 옐프 150~250번) 안에서 고른다."""
from things import *
def tone(f,name,drive,gap=None):
    """네모파에 가까운 전자음을 나팔 스피커로 크게 튼다. 차가 달리며 소리 길이 조금씩 흔들린다"""
    r=rng(name);n=len(f);ph=2*np.pi*np.cumsum(f*(1+.0008*slow(n,r,6)))/FS;x=np.tanh(drive*np.sin(ph))+.12*np.sin(2*ph+.7)
    if gap is not None:x=x*gap
    y=speaker(x,430,6000,1.3);h=street(r,1.0,(8,40),1.8);y=conv(y,h)[:n];return edges(y*10**(1.2*slow(n,r,3,.5)/20),.02,.05)
def wail(per,lo,hi,sec,name,drive=2.2):
    t=ts(sec);u=(t/per)%1;c=np.where(u<.42,(1-np.exp(-u/.42*2.2))/(1-np.exp(-2.2)),np.exp(-(u-.42)/.58*1.9)*(1+0*u));c=np.where(u<.42,c,(c-np.exp(-1.9))/(1-np.exp(-1.9)));return tone(lo+(hi-lo)*c,name,drive)
def hilo(a,b,dur,sec,name,drive=1.8):
    t=ts(sec);f=np.where((t/dur)%2<1,a,b).astype(float);return tone(lpz(f,60),name,drive)
SET=dict(wail0=lambda:wail(4.6,620,1420,5,'웨일가'),wail1=lambda:wail(3.4,560,1250,5,'웨일나',1.6),wail2=lambda:wail(5.4,700,1600,5,'웨일다',3.),
 yelp0=lambda:wail(.33,650,1450,5,'옐프가'),yelp1=lambda:wail(.29,600,1300,5,'옐프나',1.6),yelp2=lambda:wail(.36,720,1550,5,'옐프다',3.),
 hilo0=lambda:hilo(850,650,.55,5,'하이로가'),hilo1=lambda:hilo(960,770,.65,5,'하이로나'),hilo2=lambda:hilo(1000,750,.5,5,'하이로다',2.6))
if __name__=='__main__':
    import soundfile as sf,sys
    for k,f in SET.items():x=half(f());sf.write(f'{sys.argv[1]}/{k}.wav',x/np.abs(x).max()*.8,FS//2)
