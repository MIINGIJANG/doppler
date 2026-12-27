"""MakeHuman 기본 몸(CC0)에서 보행자에 쓸 몸을 뽑는다. 팔을 내리고, 관절 높이를 화면 쪽 걸음 규칙에 맞추고, 필요한 면만 남긴다.
python body.py <makehuman 저장소> <출력 body.npz>"""
import sys,json
import bpy
from pathlib import Path
import numpy as np
D=Path(sys.argv[1])/'makehuman/data'
V=[];G={};cur=None
for l in open(D/'3dobjs/base.obj'):
    if l[:2]=='v ':V.append([float(x) for x in l.split()[1:4]])
    elif l[:2]=='g ':cur=l.split()[1];G.setdefault(cur,[])
    elif l[:2]=='f ':G[cur].append([int(x.split('/')[0])-1 for x in l.split()[1:]])
V=np.array(V,'f8')
def target(n):
    o=np.zeros_like(V)
    for l in open(D/'targets'/n):
        if l[0]!='#' and l.strip():a=l.split();o[int(a[0])]=[float(x) for x in a[1:4]]
    return o
W=json.load(open(D/'rigs/default_weights.mhw'))['weights'];SK=json.load(open(D/'rigs/default.mhskel'))
def bones(pre,side):
    w=np.zeros(len(V))
    for b,l in W.items():
        if b.endswith('.'+side) and b.startswith(pre):
            for i,k in l:w[i]+=k
    return w.clip(0,1)
def joint(P,n):return P[SK['joints'][n]].mean(0)
def rot(P,w,at,ang):
    """몸 앞쪽 축(z) 둘레로 돌린다"""
    q=P-at;c,s=np.cos(ang*w),np.sin(ang*w);o=P.copy();o[:,0]=at[0]+q[:,0]*c-q[:,1]*s;o[:,1]=at[1]+q[:,0]*s+q[:,1]*c;return o
def spread(w,P):
    """옷 도우미 꼭짓점에는 무게가 없으므로 가장 가까운 몸 꼭짓점 것을 물려준다"""
    from mathutils.kdtree import KDTree
    nb=1+max(max(f) for f in G['body']);t=KDTree(nb)
    for i in range(nb):t.insert(P[i],i)
    t.balance();o=w.copy();ids=np.unique(np.concatenate([np.ravel(G[g]) for g in('helper-tights',)]))
    for i in ids:o[i]=w[t.find(P[i])[1]]
    return o
ARM=('upperarm','lowerarm','wrist','finger','metacarpal');LEG=('upperleg','lowerleg','foot','toe')
out={}
for sex in('male','female'):
    P=V+target(f'macrodetails/asian-{sex}-young.target')+target(f'macrodetails/universal-{sex}-young-averagemuscle-averageweight.target')
    aw={sd:spread(bones(ARM,sd),P) for sd in'LR'};lw={sd:spread(bones(LEG,sd),P) for sd in'LR'};fw={sd:spread(bones(ARM[1:],sd),P) for sd in'LR'}
    for sd,q in(('L',1),('R',-1)):
        b=SK['bones'];sh=joint(P,b['upperarm01.'+sd]['head']);wr=joint(P,b['wrist.'+sd]['head']);d=wr-sh;a=np.arctan2(d[0]*q,-d[1])
        P=rot(P,aw[sd],sh,-q*(a-np.radians(7)))
        # 앞으로 굽은 팔꿈치를 편다(몸 옆 축 둘레)
        el=joint(P,b['lowerarm01.'+sd]['head']);wr=joint(P,b['wrist.'+sd]['head']);a=np.arctan2(wr[2]-el[2],-(wr[1]-el[1]))-np.radians(6);q_=P-el;c,s_=np.cos(a*fw[sd]),np.sin(a*fw[sd]);P=P.copy();P[:,2]=el[2]+q_[:,2]*c+q_[:,1]*s_;P[:,1]=el[1]-q_[:,2]*s_+q_[:,1]*c
        hp=joint(P,b['upperleg01.'+sd]['head']);an=joint(P,b['foot.'+sd]['head']);d=an-hp;a=np.arctan2(d[0]*q,-d[1]);P=rot(P,lw[sd],hp,-q*(a-np.radians(0.5)))
    lo,hi=P[G['body']and np.unique(np.concatenate([np.ravel(f) for f in G['body']]))][:,1].min(),P[np.unique(np.concatenate([np.ravel(f) for f in G['body']]))][:,1].max()
    k=1.70/(hi-lo);Q=np.stack([P[:,0]*k,P[:,2]*k,(P[:,1]-lo)*k],1)
    J={n:joint(P,SK['bones'][n+'.L']['head']) for n in('upperarm01','lowerarm01','wrist','upperleg01','lowerleg01','foot')};J={n:(float(p[0]*k),float(p[2]*k),float((p[1]-lo)*k)) for n,p in J.items()};print(sex,{n:tuple(round(x,3) for x in p) for n,p in J.items()})
    for g,name in(('body','body'),('helper-tights','suit'),('helper-hair','hair'),('helper-l-eye','eyeL'),('helper-r-eye','eyeR')):
        F=np.array(G[g]);u,inv=np.unique(F,return_inverse=True);out[f'{sex}_{name}_v']=Q[u].astype('f4');out[f'{sex}_{name}_f']=inv.reshape(F.shape)[:,::-1].astype('u2');out[f'{sex}_{name}_arm']=(aw['L']+aw['R'])[u].astype('f4');print(name,len(u),F.shape,Q[u].min(0).round(2),Q[u].max(0).round(2))
np.savez_compressed(sys.argv[2],**out)
