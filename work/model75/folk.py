"""보행자 네 종류. 몸은 MakeHuman 기본 몸(CC0)에서 뽑은 work/folk89/body.npz, 옷과 머리카락, 소지품은 여기서 만든다. 앞은 +y.
ARM에는 꼭짓점마다 팔에 얼마나 딸려 가는지를 남긴다. one.py가 구운 뒤 x에 섞어 넣고 화면에서 풀어 쓴다"""
import math,random
from pathlib import Path
from mathutils.kdtree import KDTree
from kit import *
Z=np.load(Path(__file__).parent.parent/'folk89/body.npz');ARM={};REF={}
SKIN=hexc(0xc29d86);HAIR=hexc(0x15110f)
key=lambda v:tuple(round(float(x),4) for x in v)
def get(sex,name):return [Z[f'{sex}_{name}_{k}'].astype('f8' if k!='f' else 'i8') for k in('v','f','arm')]
def cut(V,F,A,ok):
    """조건에 맞는 면만 남긴다"""
    F=F[ok(V[F].mean(1),A[F].mean(1))];u,i=np.unique(F,return_inverse=True);return V[u],i.reshape(F.shape),A[u]
def normals(V,F):
    n=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]);N=np.zeros_like(V)
    for k in range(4):np.add.at(N,F[:,k],n)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
def ease(V,F,n,k=.5):
    """이웃 평균으로 주름과 근육을 지운다. 가장자리 꼭짓점은 가장자리끼리만 고른다"""
    E=np.concatenate([F[:,[a,(a+1)%4]] for a in range(4)]);S=np.sort(E,1);u,c=np.unique(S,axis=0,return_counts=True);rim=u[c==1];on=np.zeros(len(V),bool);on[rim]=True;P=np.concatenate([u[c>1],rim]);P=P[~(on[P[:,0]]^on[P[:,1]])|True]
    P=np.array([(a,b) for a,b in P if not(on[a] or on[b])or(on[a] and on[b])]+[(a,b) for a,b in P if on[a]!=on[b]]);V=V.copy()
    for _ in range(n*2):
        s=np.zeros_like(V);m=np.zeros(len(V))
        for a,b in((0,1),(1,0)):
            ok=~on[P[:,a]]|on[P[:,b]];np.add.at(s,P[ok,a],V[P[ok,b]]);np.add.at(m,P[ok,a],1)
        V+=(s/np.maximum(m,1)[:,None]-V)*(k if _%2==0 else -k*1.04)*(m>0)[:,None]
    return V
def near(ref,v):
    """맞닿은 소매와 몸통이 섞이지 않게, 가까우면서 같은 쪽을 보는 꼭짓점의 팔 무게를 고른다"""
    t,n,A=ref;return float(A[min(t.find_n(v.co,8),key=lambda q:q[2]+.05*(1-Vector(n[q[1]]).dot(v.normal)))[1]])
def mesh(name,V,F,A,keep=1.,dense=None):
    """물체로 만들고 필요하면 성기게 줄인다. dense(p)가 큰 곳은 덜 줄인다"""
    o=obj(name,V,F);t=KDTree(len(V));nn=normals(V,F)
    for i,v in enumerate(V):t.insert(v,i)
    t.balance()
    if sum(Vector(nn[t.find(v.co)[1]]).dot(v.normal) for v in o.data.vertices)<0:o.data.flip_normals()
    if keep<1:
        m=o.modifiers.new('d','DECIMATE');m.ratio=keep
        if dense:
            g=o.vertex_groups.new(name='d')
            for v in o.data.vertices:g.add([v.index],float(1-dense(v.co)),'REPLACE')
            m.vertex_group='d'
        o.data=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();o.vertex_groups.clear();o.data.shade_smooth()
    REF[o.name]=(t,nn,A)
    for v in o.data.vertices:ARM[key(v.co)]=near(REF[o.name],v)
    return o
def person(kind='man'):
    WR=.905 if kind=="woman" else .868;P=[];ARM.clear();sex='female' if kind=='woman' else 'male';fem=kind=='woman';rr=random.Random(dict(man=3,woman=4,student=5,office=6)[kind])
    def add(g,o,c=(1,1,1),a=70,arm=None):
        P.append(Part(g,o,c,angle=a,keep=o.name.split(".")[0] in("top","leg","skirt","shirt")))
        for v in o.data.vertices:
            if arm is not None or key(v.co) not in ARM:ARM[key(v.co)]=arm or 0
    V,F,A=get(sex,'body');S=get(sex,'suit');EL=get(sex,'eyeL')[0];ey=EL.mean(0);top=1.70
    front=V[(np.abs(V[:,0])<.008)&(V[:,2]>1.50)&(V[:,1]>.09)];nose=front[front[:,1].argmax()];zl=nose[2]-.034
    # 얼굴과 목. 입술, 볼, 눈썹 자리는 색으로 칠한다
    def skin(p,n):
        x,y,z=abs(p.x),p.y,p.z;c=np.array(SKIN);f=np.clip((y-ey[1]+.055)/.03,0,1)
        lip=f*np.clip(1.25-((x/.023)**2+((z-zl)/.0085)**2),0,1);c=c*(1-lip)+np.array(hexc(0x9a5b52 if not fem else 0xa4474a))*lip
        blush=f*.22*math.exp(-((x-.040)/.020)**2-((z-nose[2])/.022)**2);c=c*(1-blush)+np.array(hexc(0xb4705f))*blush
        sock=f*.30*math.exp(-((x-ey[0])/.018)**2-((z-ey[2])/.010)**2);return tuple(c*(1-sock))
    top_=V[V[:,2]>ey[2]+.03];hc=np.array([0,(top_[:,1].max()+top_[:,1].min())/2,ey[2]+.02])
    def edge(c):
        x,y=np.abs(c[:,0]),c[:,1]-hc[1];side=np.where(y>.030,ey[2]+.012,ey[2]-(.030 if not fem else .035));front=ey[2]+.062-.9*np.clip(x-.040,0,1)
        k=np.clip((y-.030)/.030,0,1);back=ey[2]-.060;b=np.clip((-y-.035)/.03,0,1);return np.maximum(side,front)*k+(1-k)*(side*(1-b)+back*b)
    def scalp(c,a):return (a<.02)&(c[:,2]>edge(c))
    neck=1.40 if not fem else 1.33
    h=cut(V,F,A,lambda c,a:(c[:,2]>neck)&(a<.02)&~(scalp(c-[0,0,.018],a)&(c[:,2]>ey[2]+.02))&~((np.abs(c[:,0])<.035)&(c[:,1]<ey[1]-.004)&(c[:,1]>.0)&(np.abs(c[:,2]-zl)<.03)))
    add('trim',mesh('head',*h,keep=.20),skin,80)
    hd=cut(V,F,A,lambda c,a:(a>.9)&(c[:,2]<WR+.02));add('trim',mesh('hand',*hd,keep=.13),SKIN,80)
    for sd in'LR':
        E,EF,EA=get(sex,'eye'+sd);yy=E[:,1].max();cx=E[:,0].mean();cz=E[:,2].mean()
        add('trim',mesh('eye',*cut(E,EF,EA*0,lambda c,a:c[:,1]>yy-.012)),lambda p,n,cx=cx,cz=cz:hexc(0x1c1310) if (p.x-cx)**2+(p.z-cz)**2<.0066**2 else hexc(0xb9b4ae),80)
    B_=BVHTree.FromPolygons([tuple(v) for v in V],[tuple(f) for f in F])
    def cast(x,z):h=B_.ray_cast(Vector((x,.5,z)),Vector((0,-1,0)));return h[0].y if h[0] else .1
    for q in(-1,1):
        xs=[ey[0]-.017,ey[0]-.006,ey[0]+.007,ey[0]+.019];zs=[ey[2]+.0155,ey[2]+.019,ey[2]+.0195,ey[2]+.0145];hh=[.0028,.0030,.0024,.0010];W=[];T=[]
        for x,z,t in zip(xs,zs,hh):W+=[(q*x,cast(q*x,z-t)+(.0030 if fem else .0060),z-t),(q*x,cast(q*x,z+t)+(.0030 if fem else .0060),z+t)]
        for i in range(3):T.append((2*i,2*i+1,2*i+3,2*i+2) if q>0 else (2*i+2,2*i+3,2*i+1,2*i))
        W=np.array(W);W2=np.concatenate([W,W-[0,.006,0]]);T2=T+[(a+8,d+8,c+8,b+8) for a,b,c,d in T];add('trim',obj('brow',W2,T2),hexc(0x211815))
    # 머리카락: 두피를 들어 올려 만든다. 이마 선은 가운데가 높고 옆은 귀 앞까지 내려온다
    H,HF,HA=cut(V,F,A,scalp);H=ease(H,HF,5,.6);N=normals(H,HF);gap=np.clip((H[:,2]-edge(H))/.045,0,1)**.7;up=np.clip((H[:,2]-ey[2])/.12,0,1);lift=.0025+gap*(.008+.013*up);lift*=1+.35*np.sin(H[:,0]*71+H[:,1]*17+2)*np.sin(H[:,1]*57+H[:,2]*23)
    if kind=='student':lift*=.55
    H=H+N*lift[:,None];tone=HAIR if kind!='man' else hexc(0x211814);strand=lambda p,n:tuple(x*(.75+.75*abs(math.sin(math.atan2(p.x,p.y+.02)*19+p.z*9))) for x in tone)
    add('trim',mesh('hair',H,HF,HA,keep=.22),strand,80)
    if fem:
        # 어깨에 닿는 뒷머리. 얼굴 앞은 비우고 끝을 살짝 안으로 만다
        n=26;R=[(ey[2]+.050,.088,.100),(ey[2]+.0,.094,.104),(ey[2]-.06,.097,.100),(ey[2]-.12,.099,.092),(ey[2]-.17,.094,.082),(ey[2]-.20,.080,.066)];V_=[]
        for z,a,b in R:
            for i in range(n):t=-math.radians(214)+math.radians(248)*i/(n-1);w=1+.022*math.sin(i*2.6+z*9);V_.append((a*w*math.cos(t),hc[1]-.006+b*w*math.sin(t),z+.006*math.sin(i*4.1)))
        m=len(V_);V_+=[(x*.86,hc[1]+(y-hc[1])*.86,z) for x,y,z in V_];T=[]
        for j in range(len(R)-1):
            for i in range(n-1):q=j*n+i;T+=[(q,q+n,q+n+1,q+1),(m+q,m+q+1,m+q+n+1,m+q+n)]
            for i in(0,n-1):q=j*n+i;T.append((q,m+q,m+q+n,q+n))
        for j in(0,len(R)-1):
            for i in range(n-1):q=j*n+i;T.append((q,q+1,m+q+1,m+q))
        add('trim',obj('hair2',V_,T),strand,80)
    # 옷: 몸에 붙는 도우미 옷을 고르게 펴고 부풀린 뒤 밑단을 떨어뜨린다
    def dress(name,g,col,ok,puff,soft,keep,shape=None,crease=.0):
        v,f,a=cut(*S,ok);v=ease(v,f,soft,.55);n=normals(v,f);z=v[:,2]
        fold=crease*(np.sin(z*46+v[:,0]*31+rr.random()*6)*np.sin(v[:,1]*39+z*21)+.6*np.sin(z*83+v[:,1]*50));v=v+n*(puff(v,a)+fold)[:,None]
        if shape:
            v=shape(v,a);E=np.concatenate([f[:,[k,(k+1)%4]] for k in range(4)]);u,c=np.unique(np.sort(E,1),axis=0,return_counts=True);r=np.unique(u[c==1]);r=r[(v[r,2]<hem+.07)&(a[r]<.4)];v[r,2]=hem-.012
        add(g,mesh(name,v,f,a,keep=keep),col,75)
    hem=dict(man=.84,woman=.86,student=.85,office=.80)[kind];thick=dict(man=.020,woman=.017,student=.027,office=.016)[kind]
    def shell(v,a):
        v=v.copy();t=np.clip((1.05-v[:,2])/.2,0,1)*(1-a);v[:,0]*=1+.05*t;v[:,1]=v[:,1]*(1+.06*t)
        # 다리 사이 골을 없앤다: 허리 아래는 타원 둘레로 펴 준다
        t=np.clip((1.00-v[:,2])/.08,0,1)*(1-np.clip(a*3,0,1));cy=.022 if fem else .008;A_=(.186,.150) if not fem else (.176,.142);q=np.hypot(v[:,0]/A_[0],(v[:,1]-cy)/A_[1]);q=np.maximum(q,1e-3);v[:,0]+=(v[:,0]/q-v[:,0])*t;v[:,1]+=((v[:,1]-cy)/q+cy-v[:,1])*t;return v
    if kind in('man','office'):
        dress('shirt','trim',hexc(0x8f959b if kind=='man' else 0xcbccca),lambda c,a:(c[:,2]>.95)&(c[:,2]<1.47)&(a<.45)&(c[:,1]>.0)&(np.abs(c[:,0])<.17),lambda v,a:.007+0*a,8,.8)
        w0=.022 if kind=='office' else .040
        dress('top','wall',(1,1,1),lambda c,a:(c[:,2]>hem)&~((a>.5)&(c[:,2]<WR))&~((c[:,1]>.03)&(np.abs(c[:,0])<w0+.16*np.clip(c[:,2]-(1.10 if kind=='office' else .8),0,1)*(1 if kind=='office' else .10))&(c[:,2]>.0)),lambda v,a:thick*(1-.25*np.clip((v[:,2]-1.38)/.08,0,1)),9,.62,shell,.0035)
    else:dress('top','wall',(1,1,1),lambda c,a:(c[:,2]>hem)&~((a>.5)&(c[:,2]<WR))&(c[:,2]<1.475),lambda v,a:thick*(1-.3*np.clip((v[:,2]-1.38)/.08,0,1)),10,.62,shell,.0045 if kind=='student' else .0025)
    pant=hexc(dict(man=0x2f3d55,woman=0x1f2126,student=0x3b3f45,office=0x23272f)[kind])
    loose=(lambda v,a:.004+0*a) if fem else (lambda v,a:.012+.012*np.clip((.75-v[:,2])/.6,0,1)+(.008 if kind=='student' else 0))
    dress('leg','trim',pant,lambda c,a:(c[:,2]<(.70 if fem else .99))&(a<.05)&(c[:,2]>(.075 if fem else .050)),loose,3 if fem else 8,.55,None,.001 if fem else .005)
    foot=V[(V[:,2]<.05)&(V[:,0]>0)];fx,fy=foot[:,0].mean(),(foot[:,1].max()+foot[:,1].min())/2;fl=(foot[:,1].max()-foot[:,1].min())/2+.012;shoe=hexc(dict(man=0xe4e2dc,woman=0x2c2320,student=0x1c1e22,office=0x14120f)[kind])
    for q in(-1,1):
        add('trim',rbox('shoe',5,7,5,lambda a,b,c,q=q:(q*(fx+.008*b)+a*(.044+.004*b-.012*np.maximum(0,b-.5)*2)*(1-.12*np.maximum(0,c)),fy+b*fl,.052+c*(.046-.026*np.clip((b+.15)/.7,0,1))-.018*np.clip((b+.15)/.7,0,1)),r=.6,edge=2),shoe)
        add('trim',rbox('sole',3,5,2,lambda a,b,c,q=q:(q*(fx+.008*b)+a*(.047-.010*np.maximum(0,b-.6)*2),fy+b*(fl+.004),.011+c*.011),r=.4,edge=1),hexc(0xd9d7d0) if kind in('man','student') else hexc(0x17130f))
    if kind=='woman':   # 외투 자락과 가방
        R=[(.95,.172,.140),(.88,.196,.160),(.76,.208,.176),(.64,.214,.182),(.55,.216,.184)];V_=[];n=22
        for z,a,b in R:
            for i in range(n):t=6.2832*i/n;w=1+.035*math.sin(i*3+1)*(0.95-z)*3;V_.append((a*w*math.cos(t),.022+b*w*math.sin(t),z))
        T=[(j*n+i,j*n+n+i,j*n+n+(i+1)%n,j*n+(i+1)%n) for j in range(4) for i in range(n)];o=obj('skirt',V_,T)
        if o.data.polygons[0].normal.dot(o.data.polygons[0].center)<0:o.data.flip_normals()
        add('wall',o);add('wall',obj('skirtin',[(x*.97,y*.97,z+.004) for x,y,z in V_[-n:]],[tuple(range(n))]),(.25,.25,.25))
        add('trim',rbox('bag',4,3,4,lambda a,b,c:(.262+a*.038,.03+b*.125,.80+c*.095),r=.35,edge=1),hexc(0x54402f),arm=0);add('trim',sweep('strap',[(.262,-.05,.88),(.225,-.02,1.2),(.150,.0,1.425),(.200,.09,1.22),(.262,.11,.88)],.008,4),hexc(0x40302a),arm=0)
    if kind=='student':
        add('trim',rbox('pack',6,5,6,lambda a,b,c:(a*(.145-.012*c),-.200+b*.080,1.16+c*.210),r=.4),hexc(0x33443f),70);add('trim',rbox('pocket',4,3,3,lambda a,b,c:(a*.105,-.285+b*.022,1.06+c*.075),r=.4,edge=1),hexc(0x223b37))
        for q in(-1,1):add('trim',sweep('st',[(q*.10,-.14,1.33),(q*.105,-.03,1.462),(q*.112,.085,1.36),(q*.12,.135,1.18),(q*.15,-.10,1.00)],.015,5),hexc(0x1b302c))
        add('trim',rbox('cap',7,7,5,lambda a,b,c:(a*.090,hc[1]+.002+b*.110,ey[2]+.070+c*.062),r=.85),hexc(0x1f2a44),80);add('trim',rbox('peak',5,4,2,lambda a,b,c:(a*.070,hc[1]+.140+b*.052,ey[2]+.050+c*.006-.022*a*a),r=.4,edge=1),hexc(0x1a2339))
    if kind=='office':
        tz=[1.02,1.07,1.2,1.32,1.40,1.43];tw=[.003,.024,.019,.015,.012,.016];SB=BVHTree.FromPolygons([tuple(v) for v in P[[p.o.name[:5] for p in P].index('shirt')].o.data.vertices and [tuple(v.co) for v in P[[p.o.name[:5] for p in P].index('shirt')].o.data.vertices]],[tuple(f.vertices) for f in P[[p.o.name[:5] for p in P].index('shirt')].o.data.polygons]);W=[]
        for z,w in zip(tz,tw):
            h=SB.ray_cast(Vector((0,.6,z)),Vector((0,-1,0)));y=(h[0].y if h[0] else .11)+.007
            for x in(-w,0,w):W.append((x,y+(.003 if x==0 else 0),z))
        T=[(3*i+k,3*i+k+1,3*i+k+4,3*i+k+3) for i in range(5) for k in(0,1)];o=obj('tie',W,T)
        if o.data.polygons[0].normal.y<0:o.data.flip_normals()
        add('trim',o,hexc(0x4a2026))
        hand=hd[0][hd[0][:,0]<0].mean(0);add('trim',rbox('case',4,6,4,lambda a,b,c:(hand[0]+a*.034,hand[1]+b*.185,.635+c*.125),r=.2,edge=1),hexc(0x25201c),arm=1);add('trim',sweep('grip',[(hand[0],hand[1]-.055,.75),(hand[0],hand[1]-.045,.785),(hand[0],hand[1]+.045,.785),(hand[0],hand[1]+.055,.75)],.008,5),hexc(0x25201c),arm=1)
    if kind=='man':hand=hd[0][hd[0][:,0]>0].mean(0);add('trim',rbox('cup',4,4,3,lambda a,b,c:(hand[0]-.012+a*(.028+.004*c),hand[1]+.045+b*(.028+.004*c),hand[2]+.01+c*.052),r=.6,edge=1),hexc(0xeee9df),arm=1)
    return P
def follow(o):
    """더 성기게 줄인 부위의 꼭짓점도 팔 무게를 이어받게 한다"""
    if o.name in REF:
        for v in o.data.vertices:ARM[key(v.co)]=near(REF[o.name],v)
        return
    t=KDTree(len(ARM));W=list(ARM.items())
    for i,(k,w) in enumerate(W):t.insert(k,i)
    t.balance()
    for v in o.data.vertices:ARM[key(v.co)]=W[t.find(v.co)[1]][1]
def encode(d,pre=''):
    """팔 무게를 네 단계로 나눠 x에 0.4m씩 더해 싣는다"""
    t=KDTree(len(ARM));W=[]
    for i,(k,w) in enumerate(ARM.items()):t.insert(k,i);W.append(w)
    t.balance()
    for k,v in d.items():
        if k.startswith(pre) and k.endswith('/p') and (pre or not k.startswith('far_')):
            m=np.array([round(W[t.find(p)[1]]*3) for p in v]);v[:,0]+=np.where(v[:,0]<0,-1,1)*.4*m
