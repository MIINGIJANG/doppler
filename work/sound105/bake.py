"""소리 묶음 굽기: synth의 코드로 소리를 모두 만들어 22.05kHz 4비트로 줄인 bank.bin과 안내표 bank.json을 낸다.
  python3 work/sound105/bake.py [들어볼 WAV를 둘 폴더]        (numpy, scipy, numba, soundfile. 1분 안쪽)
소리를 바꾸려면 synth의 함수를 고치고 다시 돌린다. 만드는 법과 출처는 METHODS.md
표의 값: 만드는 함수, 고리로 이어 트는지
"""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import json,sys,warnings
r=Path(__file__).resolve().parent;sys.path.insert(0,str(r/'synth'));sys.dont_write_bytecode=True;warnings.filterwarnings('ignore')
import numpy as np
from lib import FS,half
import drive,weather,things,speech,horn
SR=22050
CLIPS=dict(
 engine=(lambda:drive.inside(1850,.45,6,'내차'),1),idle=(lambda:drive.inside(740,.2,5,'내차공회전'),1),road=(lambda:weather.road(6,60,'길'),1),wind=(lambda:weather.wind(6,'바람'),1),
 rain=(lambda:weather.rain(6,11,'비'),1),tunnel=(drive.tunnel,1),junction=(drive.junction,1),fan=(things.fan,1),blink=(things.blink,1),window=(things.window,0),bump=(things.bump,0),
 chat=(speech.chat,0),nav=(speech.nav,0),radio=(speech.radio,0),bike=(drive.scooter,1),bus=(drive.bus,1),truck=(drive.truck,1),rev=(drive.rev,0),brake=(things.brake,0),
 horn=(horn.car,0),airhorn=(horn.lorry,0),alarm=(things.alarm,1),reverse=(things.beeper,1),garage=(things.garage,1),bell=(things.bell,1),
 **{k:(f,0) for k,f in things.ALERT.items()})
def aweigh(y):
    f=np.fft.rfftfreq(len(y),1/SR)+1e-9;q=f*f
    g=12194**2*q*q/((q+20.6**2)*np.sqrt((q+107.7**2)*(q+737.9**2))*(q+12194**2))*10**.1
    return np.fft.irfft(np.fft.rfft(y)*g,len(y))
def level(y):                            # 소리가 나는 동안의 A특성 크기
    a=aweigh(y);n=SR//50;e=(a[:len(a)//n*n].reshape(-1,n)**2).mean(1);return float(np.sqrt(e[e>e.max()*.05].mean()))
STEP=[7,8,9,10,11,12,13,14,16,17,19,21,23,25,28,31,34,37,41,45,50,55,60,66,73,80,88,97,107,118,130,143,157,173,190,209,230,253,279,307,337,371,408,449,494,544,598,658,724,796,876,963,1060,1166,1282,1411,1552,1707,1878,2066,2272,2499,2749,3024,3327,3660,4026,4428,4871,5358,5894,6484,7132,7845,8630,9493,10442,11487,12635,13899,15289,16818,18500,20350,22385,24623,27086,29794,32767]
IDX=[-1,-1,-1,-1,2,4,6,8]
def pack(y,p=0,i=0):                     # IMA ADPCM. 푸는 코드는 mix.js의 bank105
    out=[];back=[]
    for v in np.round(y*32767).astype(int).tolist():
        s=STEP[i];d=v-p;c=8 if d<0 else 0;d=abs(d)
        if d>=s:c|=4;d-=s
        if d>=s>>1:c|=2;d-=s>>1
        if d>=s>>2:c|=1
        q=s>>3
        if c&4:q+=s
        if c&2:q+=s>>1
        if c&1:q+=s>>2
        p=max(-32768,min(32767,p-q if c&8 else p+q));i=max(0,min(88,i+IDX[c&7]));out.append(c);back.append(p)
    if len(out)&1:out.append(0)
    a=np.array(out,np.uint8);return (a[::2]|a[1::2]<<4).tobytes(),np.array(back)/32767,p,i
def one(name):
    f,loop=CLIPS[name];x=np.asarray(f(),float)
    if loop:                             # 고리는 앞뒤를 이어 붙인 채로 내려야 이음매가 남지 않는다
        x=x[:len(x)//2*2];k=4096;y=half(np.concatenate([x[-k:],x,x[:k]]))[k//2:k//2+len(x)//2]
    else:y=half(x)
    y=y-y.mean();y=y/np.abs(y).max()*.93;s=pack(y)[2:] if loop else (0,0);b,z,*_=pack(y,*s);return name,loop,y,b,z,level(y),s # 고리는 끝난 자리의 값에서 시작해야 이음매가 튀지 않는다
if __name__=='__main__':
    data=b'';head={}
    with ProcessPoolExecutor(4) as p:made=list(p.map(one,CLIPS))
    for name,loop,y,b,z,a,s in made:
        head[name]=dict(at=len(data),n=len(y),loop=loop,a=round(a,5),**(dict(p=int(s[0]),i=int(s[1])) if loop else {}));data+=b
        if len(sys.argv)>1:import soundfile as sf;sf.write(f'{sys.argv[1]}/{name}.wav',z,SR)
    (r/'bank.bin').write_bytes(data);(r/'bank.json').write_text(json.dumps(head,separators=(',',':'))+'\n')
    print(len(data),'bytes',round(sum(h['n'] for h in head.values())/SR,1),'s')
