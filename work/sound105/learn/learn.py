"""감지 모델(net.bin) 배우기. dump.mjs가 뽑은 자료를 읽어 작은 신경망 셋을 배우고 하나로 묶는다. numpy만 쓴다.
   python3 work/sound105/learn/learn.py <자료 폴더> check     자료를 반으로 갈라 배우지 않은 쪽으로 채점 (설정과 기준을 고를 때)
   python3 work/sound105/learn/learn.py <자료 폴더> save .4   모두 써서 배우고 ../net.bin에 적는다. 숫자는 경고 기준
한 자료 안에서 가장 사이렌다운 순간이 사이렌이면 높고 아니면 낮도록 배운다. 어느 칸이 사이렌인지는 적어 주지 않는다."""
import sys,json,glob,zlib,numpy as np
from pathlib import Path
from multiprocessing import Pool
K,HOP,TAU=28,256/22050,(.15,.6,2.)
# 자료 이름마다의 무게: nav 사이렌 녹음, esc ESC-10(폴드 1~3), sp와 sq 말소리, sim과 sin 모의 주행, one 방해음 하나씩
WEIGHT=dict(nav=1.,esc=1.5,sp=2.,sq=1.,sim=3.,sin=2.5,one=2.5)
def ema(X):
    o=[]
    for T in TAU:
        a=1-np.exp(-HOP/T);y=np.empty_like(X);s=np.zeros(K,np.float32)
        for i in range(len(X)):s=s+a*(X[i]-s);y[i]=s
        o.append(y)
    return np.concatenate(o,1)
def load(d):
    D=[]
    for p in sorted(glob.glob(d+'/*.json')):
        B=np.fromfile(p[:-5]+'.bin',np.float32)
        for m in json.load(open(p)):
            m['E']=ema(np.nan_to_num(B[m['o']:m['o']+m['n']*K].reshape(-1,K)));m['t']=m['T']-(m['n']-1-np.arange(m['n']))*HOP
            m['fold']=(m['seed'] if 'seed' in m else zlib.crc32(m['id'].split('-')[1 if m['g']=='esc' else 0].encode()) if m['g'] in('esc','sp','sq') else (int(m['id'][3:6])-1)//40)%2;D.append(m)
    quiet={m['id']:m.get('t104') for m in D if m['g'] in('sim','sin') and not m['y']}
    for m in D:
        # 사이렌이 없어도 울린 주행은 104가 알아들은 것으로 치지 않는다
        o=quiet.get(m['id']);m['real']=bool(m['g'] in('sim','sin') and m['y'] and m.get('t104') and not(o and o<=m['t104']+.3))
    return D
def items(D):
    I=[]
    for m in D:
        t=m['t'];w=WEIGHT[m['g']];cut=lambda a,b:np.where((t>a)&(t<=b))[0][::2]
        if not m['y']:I.append((m,np.arange(12,len(t))[::2],w,0));continue
        I.append((m,cut(m['at']+.15,m['at']+m['len'] if m['at'] else m['len']),w,1))
        if m['at']:I.append((m,cut(m['at']+.15,m['at']+1.5),w*.35,1))
        elif m['real']:I.append((m,cut(-1,m['t104']+.1)[-170:],w*3,1))
    return I
def forward(p,X):H=np.tanh(X@p[0]+p[1]);return H,(H@p[2]+p[3])[:,0]
def fit(D,hidden=14,epochs=30,decay=2e-4,rate=4e-3,noise=.1,batch=96,seed=0):
    rng=np.random.default_rng(seed);A=np.concatenate([m['E'][::9] for m in D]);mean=A.mean(0);dev=A.std(0)+.02;n=A.shape[1]
    I=items(D);Z={id(m):((m['E']-mean)/dev).clip(-5,5).astype(np.float32) for m in D};k=0;ws=np.mean([i[2] for i in I])
    p=[rng.normal(0,n**-.5,(n,hidden)).astype(np.float32),np.zeros(hidden,np.float32),rng.normal(0,hidden**-.5,(hidden,1)).astype(np.float32),np.zeros(1,np.float32)-1]
    M=[np.zeros_like(q) for q in p];V=[np.zeros_like(q) for q in p]
    for e in range(epochs):
        o=rng.permutation(len(I));r=rate*(.5*(1+np.cos(np.pi*e/epochs))+.02)
        for b in range(0,len(o),batch):
            B=[I[j] for j in o[b:b+batch]];X=np.concatenate([Z[id(m)][s] for m,s,*_ in B]);X=X+rng.normal(0,noise,X.shape).astype(np.float32)
            H,z=forward(p,X);g=np.zeros_like(z);c=0
            for m,s,w,y in B:
                q=z[c:c+len(s)];u=np.exp(2*(q-q.max()));L=q.max()+np.log(u.sum())/2-1.2;g[c:c+len(s)]=w/ws*(1/(1+np.exp(-L))-y)*u/u.sum()/len(B);c+=len(s)
            g=g[:,None];d=(g@p[2].T)*(1-H**2);k+=1
            for i,(P,G) in enumerate(zip(p,[X.T@d,d.sum(0),H.T@g,g.sum(0)])):
                if i%2==0:G=G+decay*P
                M[i]=.9*M[i]+.1*G;V[i]=.999*V[i]+.001*G*G;P-=(r*(M[i]/(1-.9**k))/(np.sqrt(V[i]/(1-.999**k))+1e-8)).astype(np.float32)
    return mean,dev,p
def score(N,m):return forward(N[2],((m['E']-N[0])/N[1]).clip(-5,5))[1]
def first(m,z,over):
    q=np.where((z>over)&(m['t']>=.5))[0];return m['t'][q[0]]-m['at'] if len(q) else None
def table(D,S,over):
    for k in dict.fromkeys((m['g'],m['y'],m['s']) for m in D):
        h=[first(m,z,over) for m,z in zip(D,S) if (m['g'],m['y'],m['s'])==k];t=[x for x in h if x is not None];print(f"기준 {over} {k[0]:4s} {'사이렌' if k[1] else '그 밖'} {k[2]}: {len(t)}/{len(h)}"+(f" 중간 {np.median(t):.2f}초" if k[1] and t else ''))
def job(a):
    fold,seed=a;return fit([m for m in DATA if fold is None or m['fold']!=fold],seed=seed)
if __name__=='__main__':
    DATA=load(sys.argv[1]);check=sys.argv[2]=='check'
    with Pool(4) as pool:R=pool.map(job,[(f,s) for f in((0,1) if check else (None,)) for s in(11,12,13)],1)
    if check:
        S=[np.mean([score(N,m) for N in R[m['fold']*3:m['fold']*3+3]],0) for m in DATA]
        for o in(0,.25,.5):table(DATA,S,o)
    else:
        w=np.concatenate([R[0][0],R[0][1],np.concatenate([N[2][0] for N in R],1).ravel(),np.concatenate([N[2][1] for N in R]),np.concatenate([N[2][2][:,0]/3 for N in R]),[np.mean([N[2][3][0] for N in R]),float(sys.argv[3])]]).astype('<f4')
        (Path(__file__).parent.parent/'net.bin').write_bytes(w.tobytes());print(len(w)*4,'바이트')
