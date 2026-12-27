"""승용차 3종: 곡면 하나로 조형한 차체를 창·문틈·램프 자리만 도려내고 안쪽 면에 재질을 준다."""
from kit import *

DARK=hexc(0x15191f);PILLAR=hexc(0x3a434d);TRIM=hexc(0x262c34);SILVER=hexc(0xb9c2cb);PLATE=hexc(0xeef1f3)

SPEC={
 # 낮고 긴 패스트백. 내 차
 'sedan':dict(L=2.39,W=.955,front=1.45,rear=-1.456,R=.376,
  top=[(-2.42,.925),(-2.30,.968),(-2.0,.965),(-1.5,.955),(-.8,.94),(.4,.935),(1.0,.940),(1.5,.925),(2.0,.862),(2.28,.795),(2.42,.725)],
  bottom=[(-2.42,.36),(-2.1,.24),(-1.6,.19),(1.6,.18),(2.1,.2),(2.42,.27)],
  plan=[(-2.42,.86),(-2.1,.925),(-1.45,.965),(-.5,.945),(.5,.94),(1.45,.955),(2.0,.90),(2.42,.79)],
  nose=.30,tail=.25,lip=.8,
  roof=[(-1.93,.91),(-1.72,1.03),(-1.32,1.235),(-.9,1.385),(-.35,1.452),(.05,1.445),(.38,1.36),(.78,1.13),(1.09,.90),(1.3,.74)],
  cab=[(-1.93,.56),(-1.75,.70),(-1.45,.795),(-.8,.862),(.1,.875),(.7,.862),(1.05,.82),(1.3,.68)],lean=.55,belt=.915,glass=(-1.40,-1.10),
  side=[(.92,.945),(.33,1.30),(.0,1.385),(-.45,1.385),(-.95,1.29),(-1.42,1.12),(-1.62,.985),(-1.5,.945)],
  shield=[(.62,1.30),(-.62,1.30),(-.49,.36),(.0,.30),(.49,.36)],
  top_glass=[(.545,.20),(-.545,.20),(-.535,-.86),(.535,-.86)],
  back=[(.555,-.97),(-.555,-.97),(-.655,-1.60),(-.640,-1.80),(-.60,-1.852),(.60,-1.852),(.640,-1.80),(.655,-1.60)],dark_roof=1,
  room=(-1.64,1.02),seat=.02,rear_seat=-.86,dash=.78,doors=(.86,-.12,-1.00),lampz=(.785,.822),valance=.36),
 # 지붕이 높고 뒤가 선 크로스오버
 'suv':dict(L=2.36,W=.975,front=1.46,rear=-1.48,R=.396,
  top=[(-2.40,1.05),(-2.2,1.075),(-1.4,1.06),(.4,1.04),(1.0,1.045),(1.6,1.02),(2.05,.925),(2.40,.785)],
  bottom=[(-2.40,.42),(-2.1,.3),(-1.6,.25),(1.6,.24),(2.1,.27),(2.40,.36)],
  plan=[(-2.40,.90),(-2.1,.955),(-1.45,.985),(-.5,.965),(.5,.965),(1.45,.98),(2.0,.93),(2.40,.83)],
  nose=.24,tail=.11,lip=.0,
  roof=[(-2.27,1.03),(-2.15,1.17),(-1.93,1.43),(-1.70,1.60),(-1.1,1.695),(-.3,1.715),(.15,1.68),(.5,1.55),(.9,1.27),(1.2,1.02),(1.4,.86)],
  cab=[(-2.27,.68),(-1.95,.80),(-1.6,.868),(-.8,.900),(.1,.900),(.7,.885),(1.08,.84),(1.4,.68)],lean=.40,belt=1.05,glass=(-1.74,-1.22),
  side=[(1.02,1.09),(.46,1.50),(.12,1.60),(-.8,1.625),(-1.62,1.575),(-1.97,1.40),(-1.93,1.14),(-1.66,1.09)],
  shield=[(.655,1.40),(-.655,1.40),(-.575,.44),(.0,.37),(.575,.44)],
  top_glass=[(.48,.10),(-.48,.10),(-.48,-1.10),(.48,-1.10)],
  back=None,rear_glass=[(.62,1.13),(.545,1.52),(-.545,1.52),(-.62,1.13)],
  room=(-1.90,1.05),seat=.02,rear_seat=-.90,dash=.80,doors=(.88,-.12,-1.06),lampz=(.915,.955),valance=.48),
 # 짧은 해치백
 'hatch':dict(L=1.90,W=.90,front=1.21,rear=-1.19,R=.352,
  top=[(-1.94,.95),(-1.78,.965),(-1.1,.95),(.35,.93),(.8,.93),(1.22,.895),(1.62,.812),(1.82,.745),(1.94,.69)],
  bottom=[(-1.94,.36),(-1.70,.24),(-1.3,.2),(1.3,.19),(1.70,.21),(1.94,.29)],
  plan=[(-1.94,.82),(-1.70,.88),(-1.18,.91),(-.35,.89),(.45,.89),(1.20,.905),(1.60,.852),(1.94,.735)],
  nose=.26,tail=.12,lip=.0,
  roof=[(-1.80,.92),(-1.75,1.05),(-1.61,1.31),(-1.41,1.455),(-.85,1.53),(-.2,1.55),(.14,1.52),(.46,1.40),(.78,1.15),(1.03,.92),(1.17,.80)],
  cab=[(-1.84,.60),(-1.30,.795),(-.55,.830),(.1,.832),(.64,.815),(.92,.78),(1.17,.64)],lean=.44,belt=.945,glass=(-1.20,-1.00),
  shield=[(.60,1.17),(-.60,1.17),(-.53,.37),(0,.31),(.53,.37)],
  top_glass=None,back=None,rear_glass=[(.54,1.04),(.48,1.35),(-.48,1.35),(-.54,1.04)],
  room=(-1.56,.88),seat=-.03,rear_seat=-.80,dash=.64,doors=(.72,-.18,-.92),lampz=(.735,.865),valance=.36),
}

def tri(x,c,a,b):
    """c에서 1, 아래로 a 위로 b만큼 떨어지면 0인 각진 능선"""
    x=np.asarray(x,float);return np.clip(np.where(x<c,1-(c-x)/a,1-(x-c)/b),0,1)
def lower(s,n=(28,60,24)):
    hx,hy=s['W'],s['L']
    def warp(x,y,z):
        yn=y;xs=x/hx;w=(z+.33)/.66                                  # 0 바닥 1 위
        P=curve(s['plan'],yn);t=curve(s['top'],yn);b=curve(s['bottom'],yn)
        ax=np.abs(xs);fl=bump(yn,s['front'],.50)+bump(yn,s['rear'],.52)
        X=xs*P
        side=ss(.72,.98,ax)*np.sign(xs);fl=np.clip(fl,0,1);end=ss(.62,.98,np.abs(yn)/hy)
        # 옆면 단면 하나를 앞뒤로 그대로 밀어 면을 팽팽하게 둔다. 능선은 문턱 위와 어깨 두 줄뿐이다
        wr=w+.030*yn/hy                                               # 두 능선이 뒤로 갈수록 살짝 오른다
        body=curve([(0,-.092),(.10,-.042),(.205,-.002),(.235,-.004),(.42,-.022),(.62,-.019),(.755,-.002),(.785,.0),(.86,-.010),(.94,-.028),(1.06,-.062)],wr)
        soft=curve([(0,-.080),(.22,-.018),(.55,0),(.80,-.008),(1.06,-.055)],w)
        X+=side*(body*(1-end)+soft*end)
        X+=side*.013*fl*bump(w,.55,.34)                                # 바퀴 위 볼륨
        Z=b+(t-b)*w
        crown=.040*xs*xs+.02*xs**4
        Z-=crown*ss(.62,1,w)*(1-.55*np.clip(fl,0,1))
        front=ss(.95,1.35,yn)*(1-ss(1.75,2.25,yn))
        Z-=.045*front*(1-ss(.30,.82,ax))*ss(.70,1,w)                  # 보닛 가운데가 펜더보다 낮다
        Z+=.013*tri(ax,.50+.10*(yn-1)/1.4,.10,.16)*ss(.95,1.30,yn)*(1-ss(1.7,2.1,yn))*ss(.70,1,w)  # 보닛의 두 줄 능선
        q=np.abs(yn)/hy;e=ss(.70,1,q)
        Y=yn-np.where(yn>0,1,-1)*e*np.where(yn>0,s['nose'],s['tail'])*np.abs(xs)**2.3
        # 앞은 아래가 안으로, 뒤는 위쪽 끝이 살짝 튀어나온다
        Y-=np.where(yn>0,1,0)*e*(.055*(1-ss(.0,.40,w))+.10*ss(.80,1.0,w)**1.6)
        Y+=np.where(yn<0,1,0)*e*(.17*(1-ss(.05,.50,w))+s.get('lip',1)*(.03*bump(w,.62,.13)-.045*bump(w,.97,.10)+.05*ss(.5,.72,w)*(1-ss(.8,.95,w))))
        Y-=np.where(yn<0,1,0)*e*.012*tri(w,.40,.10,.16)                 # 뒤 범퍼 윗선
        return X,Y,Z
    return rbox('lower',*n,warp,r=.085,half=(hx,hy,.33))

def cabin(s,nu=64,nv=11):
    R=s['roof'];y0,y1=R[0][0],R[-1][0];ys=y1+(y0-y1)*(.5-.5*np.cos(np.linspace(0,math.pi,nu)))*.6+(y0-y1)*np.linspace(0,1,nu)*.4
    V=[];F=[];lo=s['belt']-s.get('sink',.36)
    for y in ys:
        z_=float(curve(R,y));h=max(z_-s['belt'],.14);dz=z_-s['belt']-h;zt=s['belt']+h;w=float(curve(s['cab'],y));wt=w-s['lean']*h*1.02
        half=[]
        rad=min(.105,h*.42+.03)
        # 벨트라인 → 기울어진 옆유리 → 둥근 지붕 모서리 → 완만한 지붕
        half.append((w+.02,lo));half.append((w+.004,s['belt']-.05))
        zc=max(zt-.035,lo+.12)
        for t in (0,.2,.4,.6,.8):
            z=s['belt']+(zc-rad-s['belt'])*t if h>.02 else lo+.12+(zc-lo-.12)*t*.8
            half.append((w-(w-wt)*(z-s['belt'])/max(h,.05)*(1-.10*math.sin(math.pi*t)) if h>.02 else w,z))
        p0=np.array(half[-1]);cr=lambda x:zt-.055*(x/.62)**2
        xi=max(wt-rad*1.2,.12);p2=np.array((xi,cr(xi)));p1=np.array((wt+.004,cr(wt)))
        for t in (.2,.4,.6,.8,1):half.append(tuple((1-t)**2*p0+2*t*(1-t)*p1+t*t*p2))
        for t in (.72,.42,0):half.append((xi*t,cr(xi*t)))
        ring=half+[(-a,b) for a,b in half[-2::-1]];n=len(ring);V+=[(a,y,b if b<=lo else max(b+dz,lo+.02+.1*(b-lo))) for a,b in ring]
    for i in range(nu-1):
        for j in range(n-1):k=i*n+j;F.append((k,k+1,k+1+n,k+n))
        k=i*n;F.append((k+n-1,k,k+n,k+2*n-1))
    F+=[tuple(range(n)),tuple(range(nu*n-1,(nu-1)*n-1,-1))]
    return obj('cabin',V,F)

def offset(P,d):
    """열린 꺾은선을 왼쪽으로 d만큼 평행 이동"""
    P=np.array(P,float);t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);return P+np.stack([-t[:,1],t[:,0]],1)*d
def inset(P,d):
    """닫힌 윤곽(반시계)을 안쪽으로 d만큼"""
    P=np.array(P,float);a=P-np.roll(P,1,0);b=np.roll(P,-1,0)-P;a/=np.maximum(np.linalg.norm(a,axis=1,keepdims=True),1e-9);b/=np.maximum(np.linalg.norm(b,axis=1,keepdims=True),1e-9)
    t=a+b;t/=np.maximum(np.linalg.norm(t,axis=1,keepdims=True),1e-9);n=np.stack([-t[:,1],t[:,0]],1);k=np.maximum((n*np.stack([-a[:,1],a[:,0]],1)).sum(1),.45)
    A=.5*np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1]);return [tuple(v) for v in P+n*(d/k)[:,None]*(1 if A>0 else -1)]
def smooth(P,r):
    """꺾이는 점마다 반지름 r의 둥근 모서리를 넣은 열린 선"""
    P=[np.array(p,float) for p in P];out=[P[0]]
    for i in range(1,len(P)-1):
        p=P[i];a,b=P[i-1]-p,P[i+1]-p;la,lb=np.linalg.norm(a),np.linalg.norm(b);rr=min(r,la*.48,lb*.48)
        ang=a@b/(la*lb)
        if ang<-.995:out.append(p);continue
        A,B=p+a/la*rr,p+b/lb*rr
        for t in np.linspace(0,1,7):out.append((1-t)**2*A+2*t*(1-t)*p+t*t*B)
    out.append(P[-1]);return out
def ribbon(path,g,x0,x1):
    P=np.array(path,float);keep=[0]
    for i in range(1,len(P)):
        if np.linalg.norm(P[i]-P[keep[-1]])>.004:keep.append(i)
    P=P[keep];return prism('seam',[tuple(p) for p in offset(P,g)]+[tuple(p) for p in offset(P,-g)[::-1]],'x',x0,x1)
def arcs(P):
    """다섯 점 앞유리(위 두 점, 아래 세 점)의 위아래 변을 꺾임 없는 호로 바꾼다"""
    (x0,y0),_,(x1,y1),(_,ym),_=P;t=np.linspace(-1,1,13);bow=abs(ym-y1)*np.sign(ym-y1)
    return [(-k*x0,y0-.0) for k in (-1,1)]+[(k*abs(x1),y1+bow*(1-k*k)) for k in t]
def openloop(P):
    """닫힌 윤곽을 가장 긴 변 가운데에서 아주 살짝 띄워 연다"""
    k=max(range(len(P)),key=lambda i:math.dist(P[i],P[i-1]));a,b=np.array(P[k-1],float),np.array(P[k],float);u=(b-a)/np.linalg.norm(b-a)*.0012;m=(a+b)/2
    return [tuple(m+u)]+[tuple(p) for p in P[k:]]+[tuple(p) for p in P[:k]]+[tuple(m-u)]
def cutabove(P,line):
    """line 위쪽 부분만 남기고 만나는 점을 끼운다"""
    out=[]
    for i,p in enumerate(P):
        h=p[1]-line(p[0])
        if i and (h>0)!=(hp>0):t=hp/(hp-h);out.append(tuple(np.array(P[i-1])+(np.array(p)-np.array(P[i-1]))*t))
        if h>0:out.append(tuple(p))
        hp=h
    return out
def doors(s,body):
    """옆면 설계도(y,z). 유리 윤곽은 지붕선에서, 문 이음선은 유리 윤곽에서 같은 간격으로 나온다"""
    body.data.calc_loop_triangles();t=BVHTree.FromPolygons([v.co.copy() for v in body.data.vertices],[tuple(k.vertices) for k in body.data.loop_triangles])
    ys=np.linspace(s['glass'][0]+.1,.9,24);zs=[]
    for y in ys:h=t.ray_cast(Vector((float(curve(s['cab'],y))+.004,y,3)),Vector((0,0,-1)));zs.append(h[0].z if h[0] else s['belt'])
    k=np.polyfit(ys,zs,1);k[0]=np.clip(k[0],-.05,.0);up=max(z-k[0]*y for y,z in zip(ys,zs));line=lambda y,d=.026:up+k[0]*y+d
    yy=np.linspace(s['roof'][-1][0],s['roof'][0][0],220);roof=np.stack([yy,curve(s['roof'],yy)],1)   # 앞에서 뒤로: 왼쪽 법선이 아래
    # 지붕 모서리 반지름 바로 아래에 유리 위끝이 온다
    g=cutabove(offset(roof,.128),line);d=cutabove(offset(roof,.088),lambda y:line(y,-.004))
    yr,c=s['glass'];b=s['doors'][1];z0=float(curve(s['bottom'],0))+.115
    # 유리: 뒤끝은 기운 선으로 자른다
    lean=.32
    def back(y,z,e=0):return y-(yr+e)-lean*(z-line(yr))*1.0
    top=[p for p in g if back(*p)>0];zt=top[-1][1]
    glass=[top[0]]+top[1:]+[(yr,line(yr))]
    G=[np.array(p) for p in glass];
    outline=roundpoly([G[0]]+[tuple(p) for p in top[1:]]+[(yr,line(yr))],[.022]+[0]*(len(top)-2)+[.05,.045],5)
    # 앞문: 문턱 앞 → 앞유리 기둥 → 지붕 → B필러 → 문턱
    a0=d[0][0];front=[(a0-.13,z0),(a0-.10,z0+.30),(a0-.02,line(a0)-.075),(a0-.002,line(a0,-.004))]
    zb=float(np.interp(-b,[-p[0] for p in d],[p[1] for p in d]));up1=[p for p in d if p[0]>b]
    R=s['R']+.105;cy,cz=s['rear'],s['R']+.012
    A=[(cy+R*math.cos(q),cz+R*math.sin(q)) for q in np.linspace(math.asin(max(-1,(z0-cz)/R)),1.02,10)]
    zc=float(np.interp(-c,[-p[0] for p in d],[p[1] for p in d]));up2=[p for p in d if c<=p[0]<=b]
    rear=A+[(c+.0,line(c)-.115),(c,line(c))]+[(c,zc)]
    seams=[smooth(front,.10)+up1[1:]+[(b,zb)],[(b,zb+.004),(b,z0-.004)],up2+[(c,zc)],smooth(rear,.09),[(a0-.13,z0),(A[0][0],z0)]]
    return dict(glass=outline,seams=seams,line=line,a=a0,b=b,c=c)
SEAT=hexc(0xa39685);SEAM=hexc(0x6d6358);SOFT=hexc(0x2a2f36);FLOOR=hexc(0x15181c)
def tub(s,d=.075,lo=.33,hi=1.34):
    a,b=s['room'];ys=np.linspace(a,b,9);R=[(float(curve(s['cab'],y))-d,y) for y in ys];return prism('tub',R+[(-x,y) for x,y in R[::-1]],'z',lo,hi)
def interior(s):
    """앞좌석 둘, 뒷좌석, 계기판, 운전대, 화면. 지붕 유리와 뒷유리로 들여다보인다"""
    P=[];f=s['seat'];add=lambda o,c,**k:P.append(Part('cabin',o,c,occlude=True,**k))
    top=s['belt']+.235
    def seat(x,y,w,back=.20,h=top):
        add(rbox('cush',5,5,3,lambda a,b,c:(x+a*w,y+b*.27,.53+c*.085+.03*b+.018*np.abs(a)**3),r=.35,edge=1),SEAT)
        add(rbox('back',5,3,6,lambda a,b,c:(x+a*w*(1-.16*ss(.1,1,c)),y-.27+b*.062-back*(c+1)*.5+.03*np.abs(a)**3,.56+(h-.70)*(c+1)*.5),r=.35,edge=1),SEAT)
    for q in (-1,1):
        seat(q*.375,f,.245);add(rbox('rest',6,4,5,lambda a,b,c:(q*.375+a*.125,f-.475+b*.045,top-.035+c*.075),r=.5,edge=1),SEAT)
        add(sweep('post',[(q*.375,f-.46,top-.17),(q*.375,f-.47,top-.08)],.03,6),SOFT)
        # 가운데 바느질 띠
        add(rbox('line',4,3,8,lambda a,b,c:(q*.375+a*.10,f-.27+.018+b*.055-.20*(c+1)*.5,.60+(top-.78)*(c+1)*.5),r=.3,edge=1),SEAM)
    r=s['rear_seat'];add(rbox('bench',10,5,3,lambda a,b,c:(a*.62,r+b*.27,.54+c*.09),r=.3,edge=1),SEAT)
    add(rbox('bback',12,3,5,lambda a,b,c:(a*.62,r-.30+b*.07-.16*(c+1)*.5,.58+(top-.80)*(c+1)*.5),r=.3,edge=1),SEAT)
    for q in (-.36,0,.36):add(rbox('rrest',6,4,4,lambda a,b,c:(q+a*.115,r-.48+b*.045,top-.17+c*.055),r=.5,edge=1),SEAT)
    add(rbox('cons',5,8,4,lambda a,b,c:(a*.10,f+.05+b*.46,.56+c*.10),r=.3,edge=1),SOFT)
    # 뒷선반
    ys=np.linspace(s['room'][0],r-.40,6);e=[(float(curve(s['cab'],y))-.06,y) for y in ys];z=s['belt']-.02
    add(prism('shelf',e+[(-x,y) for x,y in e[::-1]],'z',z-.03,z),hexc(0x1c2025),flat=True)
    d=s['dash'];w=float(curve(s['cab'],d))-.10
    add(rbox('dash',10,5,4,lambda a,b,c:(a*w,d+b*.21-.05*a*a,s['belt']-.10+c*.085+.02*b),r=.3,edge=1),SOFT)
    add(box('screen',(.0,d-.245,s['belt']+.03),(.34,.02,.20)),hexc(0x1d3a5c),flat=True)
    c=Vector((-.375,d-.36,s['belt']-.045));u=Vector((1,0,0));v=Vector((0,-.38,.925)).normalized()
    add(sweep('wheel',[tuple(c+(u*math.cos(t)+v*math.sin(t))*.175) for t in np.linspace(0,2*math.pi,16,endpoint=False)],.016,5,closed=True),SOFT)
    add(sweep('spoke',[tuple(c-u*.17),tuple(c),tuple(c+u*.17)],.022,6),SOFT)
    return P
def car(kind):
    s=SPEC[kind];parts=[];L=s['L'];Wd=s['W']
    body=lower(s);cab=cabin(s);rm=[]
    # 휠하우스
    arch=[];
    for y in (s['front'],s['rear']):
        for q in (-1,1):arch.append(cyl('arch',(y,s['R']+.012),s['R']+.036,q*.56,q*1.3,44))
    body.data.calc_loop_triangles();SK=BVHTree.FromPolygons([v.co.copy() for v in body.data.vertices],[tuple(k.vertices) for k in body.data.loop_triangles])
    skin=boolean(body,arch);hollow=tub(s);skin=boolean(skin,[hollow])
    # 문: 문턱에서 필러를 따라 유리 둘레를 돌아 내려오는 한 줄. 차체와 온실을 같은 칼로 자른다
    D=doors(s,body);seams=[];lid=[]
    for path in D['seams']:
        for q in (-1,1):seams.append(ribbon(path,.0048,q*(float(curve(s['cab'],0))-.055),q*1.3));lid.append(ribbon(path,.0048,q*.30,q*1.3))
    g=.0055;b=D['b']
    hz=D['line'](-.4)-.150
    for y in (b+.155,D['c']+.175):
        for q in (-1,1):seams.append(prism('handle',roundpoly([(y-.095,hz-.013),(y+.095,hz-.013),(y+.095,hz+.013),(y-.095,hz+.013)],.0125),'x',q*(Wd*.72),q*1.3))
    # 보닛과 트렁크 이음선
    hx=.60
    for q in (-1,1):seams.append(prism('hood',[(q*hx-g,s['roof'][-3][0]+.12),(q*hx+g,s['roof'][-3][0]+.12),(q*(hx-.03)+g,L-.36),(q*(hx-.03)-g,L-.36)],'z',s['belt']-.32,1.3))
    seams.append(prism('hoodf',[(-.575,L-.365),(.575,L-.365),(.575,L-.355),(-.575,L-.355)],'z',.45,1.3))
    if kind=='sedan':
        for q in (-1,1):seams.append(prism('lid',[(q*.715-g,-1.80),(q*.715+g,-1.80),(q*.700+g,-L-.2),(q*.700-g,-L-.2)],'z',.66,1.3))
        seams.append(prism('bump',[(-.70,.640),(.70,.640),(.70,.651),(-.70,.651)],'y',-L-.3,-L+.35))
        for q in (-1,1):seams.append(prism('bumpq',[(q*.695,.640),(q*1.2,.700),(q*1.2,.711),(q*.695,.651)],'y',-L-.3,-L+.55))
    skin=boolean(skin,seams)
    # 램프와 범퍼 자리. 겹치지 않게 순서대로 도려낸다
    za,zb=s['lampz'];tl=[]
    if kind=='sedan':tl.append(prism('tail',[(-1.2,za-.085),(-.70,za-.105),(-.62,za),(.62,za),(.70,za-.105),(1.2,za-.085),(1.2,zb),(-1.2,zb)],'y',-L-.3,-L+.27))
    elif kind=='suv':
        tl.append(prism('tail',[(-1.2,za-.20),(-.79,za-.20),(-.74,za),(.74,za),(.79,za-.20),(1.2,za-.20),(1.2,zb),(-1.2,zb)],'y',-L-.3,-L+.20))
    else:
        for q in (-1,1):tl.append(prism('tail',[(q*x,z) for x,z in roundpoly([(.50,za+.02),(1.2,za),(1.2,zb),(.47,zb)],.03)],'y',-L-.3,-L+.22))
    hl=[]
    hz0=float(curve(s['top'],L-.12))
    for q in (-1,1):hl.append(prism('headl',[(q*x,z) for x,z in [(.36,hz0-.150),(1.2,hz0-.095),(1.2,hz0-.010),(.60,hz0-.050),(.36,hz0-.105)]],'y',L-.62,L+.4))
    low=[]
    v=s['valance']+.055;low.append(prism('valance',roundpoly([(-.86,.05),(.86,.05),(.86,v-.115),(.70,v-.07),(.50,v),(-.50,v),(-.70,v-.07),(-.86,v-.115)],.03),'y',-L-.3,-L+.62))
    gz=float(curve(s['bottom'],L-.05))
    low.append(prism('intake',roundpoly([(-.66,gz+.030),(.66,gz+.030),(.55,gz+.175),(-.55,gz+.175)],.03),'y',L-.40,L+.4))
    for q in (-1,1):low.append(prism('duct',[(q*x,z) for x,z in roundpoly([(Wd*.765,gz+.075),(Wd*.81,gz+.10),(Wd*.80,gz+.285),(Wd*.735,gz+.255)],.012)],'y',L-.42,L+.4))
    skin=boolean(skin,tl+hl+low)
    if kind=='suv':
        clad=[cyl('ca',(y,s['R']+.012),s['R']+.105,q*.5,q*1.4,30) for y in (s['front'],s['rear']) for q in (-1,1)]
        clad.append(prism('rock',[(-1.2,.0),(1.2,.0),(1.2,.40),(-1.2,.40)],'x',-1.4,1.4));clad.append(prism('rf',[(-1.4,0),(1.4,0),(1.4,.43),(-1.4,.43)],'y',L-.7,L+.4));clad.append(prism('rr',[(-1.4,0),(1.4,0),(1.4,.50),(-1.4,.50)],'y',-L-.4,-L+.6))
        for t in clad:parts.append(Part('detail',boolean(skin,[t],'INTERSECT'),TRIM,src=body,angle=30));skin=boolean(skin,[t])
    core=boolean(boolean(shrink(body,.016),arch),[hollow])
    inside=lambda c,p:c(p)
    def coat(p,n):
        # 휠하우스 안쪽으로 잘린 면은 도장하지 않는다
        for y in (s['front'],s['rear']):
            v=Vector((0,p.y-y,p.z-s['R']-.012))
            if v.length<s['R']+.056 and n.dot(v)<-.25*v.length:return (.02,.022,.026)
        # 유리 안쪽에 놓이는 차체 윗면은 검은 선반이다
        if n.z>.3 and s['cab'][0][0]+.30<p.y<s['cab'][-1][0]-.12 and abs(p.x)<float(curve(s['cab'],p.y))-.02 and p.z<float(curve(s['roof'],p.y))-.05:return FLOOR
        return (1,1,1)
    parts.append(Part('paint',skin,coat,src=body,angle=30,deg=1.0))
    lamp=boolean(core,tl,'INTERSECT') if len(tl)==1 else None
    for t in tl:
        i=boolean(core,[t],'INTERSECT');zm=(za+zb)/2
        if kind=='sedan':line=[prism('l',[(-1.2,zm-.011),(1.2,zm-.011),(1.2,zm+.011),(-1.2,zm+.011)],'y',-L-.3,-L+.27)]+[prism('l',rect2(q*.735,q*1.2,za-.066,za-.050),'y',-L-.3,-L+.27) for q in (-1,1)]
        elif kind=='suv':line=[prism('l',[(-1.2,zm-.010),(1.2,zm-.010),(1.2,zm+.010),(-1.2,zm+.010)],'y',-L-.3,-L+.20)]+[prism('l',rect2(q*.80,q*1.2,za-k-.010,za-k+.010),'y',-L-.3,-L+.20) for q in (-1,1) for k in (.07,.14)]
        else:line=[prism('l',rect2(*sorted((q*.52,q*1.2)),za+k,za+k+.02),'y',-L-.3,-L+.22) for q in (-1,1) for k in (.028,.085)]
        for l in line:
            try:h=boolean(i,[l],'INTERSECT')
            except AssertionError:continue
            if len(h.data.polygons):parts.append(Part('led',h,src=body));i=boolean(i,[l])
        parts.append(Part('ruby',i,src=body))
    for t in hl:
        i=boolean(core,[t],'INTERSECT')
        q=1 if t.data.vertices[0].co.x>0 else -1
        led=prism('led',[(q*x,z) for x,z in [(.36,hz0-.118),(.60,hz0-.066),(1.2,hz0-.028),(1.2,hz0-.05),(.60,hz0-.094),(.36,hz0-.146)]],'y',L-.62,L+.4)
        parts.append(Part('head',boolean(i,[led],'INTERSECT'),src=body));parts.append(Part('detail',boolean(i,[led]),hexc(0x0a0d11),src=body))
        for x in (.60,.68,.76,.84):
            h=SK.ray_cast(Vector((q*x,L+1,hz0-.112+(x-.60)*.10)),Vector((0,-1,0)))
            if h[0] is None:continue
            c=h[0]-h[1]*.012;u=h[1].cross(Vector((0,0,1))).normalized();v=u.cross(h[1]).normalized()
            for g,rr,d,col in (('detail',.0225,.0135,hexc(0x59636d)),('detail',.0185,.0142,hexc(0x0d1218)),('head',.0085,.0150,(1,1,1))):
                o=obj('lens',[tuple(c+h[1]*d+(u*math.cos(k*math.pi/6)+v*math.sin(k*math.pi/6))*rr) for k in range(12)],[tuple(range(12))],False)
                if o.data.polygons[0].normal.dot(h[1])<0:o.data.flip_normals()
                parts.append(Part(g,o,col,flat=True,keep=True,occlude=False,ao=False))
    rest=boolean(core,tl+hl);parts.append(Part('detail',rest,DARK,src=body))
    # 유리 온실
    side=[prism('dlo',D['glass'],'x',q*.30,q*1.3) for q in (-1,1)];cut=list(side)
    cut.append(prism('shield',arcs(s['shield']),'z',s['belt']-.10,1.9))
    if s['top_glass']:cut.append(prism('topg',roundpoly(s['top_glass'],.06),'z',s['belt']+.2,1.9))
    if s['back']:cut.append(prism('backg',s['back'],'z',s['belt']-.10,1.9))
    if s.get('rear_glass'):cut.append(prism('rearg',roundpoly(s['rear_glass'],.05),'y',-L-.3,-L+.75))
    ci=shrink(cab,.012);inner=shrink(cab,.034);inner.data.validate()
    frame=boolean(boolean(boolean(cab,cut),lid),[boolean(inner,[prism('keep',[(-2,s['room'][0]-.25),(2,s['room'][0]-.25),(2,s['room'][1]),(-2,s['room'][1])],'z',0,3)],'INTERSECT')]);
    if s.get('dark_roof'):
        # 지붕 유리에서 뒷유리까지 검은 유광 판 하나로 이어 보이게 한다. 차체색은 옆 지붕선에만 남는다
        band=prism('blk',roundpoly([(.585,.262),(-.585,.262),(-.590,-.93),(-.705,-1.60),(-.690,-1.90),(.690,-1.90),(.705,-1.60),(.590,-.93)],[.09,.09,.02,.02,.05,.05,.02,.02]),'z',s['belt']+.0,1.9)
        parts.append(Part('detail',boolean(frame,[band],'INTERSECT'),hexc(0x07090c),src=cab,angle=30));frame=boolean(frame,[band])
        # 뒷유리 열선과 위쪽 보조 제동등
        ci_=shrink(cab,.0145)
        ci_.data.calc_loop_triangles();gt=BVHTree.FromPolygons([v.co.copy() for v in ci_.data.vertices],[tuple(k.vertices) for k in ci_.data.loop_triangles])
        def onglass(x,y,d):h=gt.ray_cast(Vector((x,y,3)),Vector((0,0,-1)));return tuple(h[0]+h[1]*d)
        for k,y in enumerate(np.linspace(-1.14,-1.70,11)):
            w=.50+.10*(-1.14-y)/.56;P=[];n=9
            for i in range(n):
                x=-w+2*w*i/(n-1);yy=y+.035*(x/w)**2
                P+=[onglass(x,yy-.0022,.0165),onglass(x,yy+.0022,.0165)]
            o=obj('heat',P,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],False)
            if sum(f.normal.z for f in o.data.polygons)<0:o.data.flip_normals()
            parts.append(Part('detail',o,hexc(0x3a2f28),flat=True,keep=True,occlude=False,ao=False))
        P=[];n=9
        for i in range(n):
            x=-.17+.34*i/(n-1);P+=[onglass(x,-1.030+.02*(x/.17)**2,.018),onglass(x,-1.008+.02*(x/.17)**2,.018)]
        o=obj('stop',P,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],False)
        if sum(f.normal.z for f in o.data.polygons)<0:o.data.flip_normals()
        parts.append(Part('ruby',o,(1,1,1),flat=True,keep=True,occlude=False))
    parts.append(Part('paint',frame,src=cab,angle=30))
    parts.append(Part('glass',ci,src=cab,occlude=False,keep=True));parts+=interior(s)
    # B필러와 뒷문 유리 세로대: 유리와 같은 면에 얹힌 검은 띠. 문 이음선과 가운데가 맞는다
    skinny=shrink(cab,.030);slab=boolean(shrink(cab,.0075),[skinny]);bars=[prism('bp',[(y-w+dy*0,.7),(y+w,.7),(y+w,1.9),(y-w,1.9)],'x',-1.3,1.3) for y,w,dy in ((b,.042,0),(D['c'],.016,0))]
    for t in bars:
        k=boolean(slab,[t],'INTERSECT');parts+=[Part('detail',boolean(k,[sd],'INTERSECT'),PILLAR,src=cab) for sd in side]
    # 유리 둘레 검은 고무. 폭이 일정하다
    rim=boolean(shrink(cab,.005),[skinny]);loop=list(D['glass'])
    for q in (-1,1):parts.append(Part('detail',boolean(rim,[ribbon(openloop(loop),.0095,q*.30,q*1.3)],'INTERSECT'),hexc(0x0b0e12),src=cab))
    trim=boolean(shrink(cab,-.004),[skinny])
    for q in (-1,1):parts.append(Part('detail',boolean(trim,[ribbon(openloop(inset(loop,-.0165)),.0062,q*.30,q*1.3)],'INTERSECT'),hexc(0xa9b1b8),src=cab))
    # 브레이크 캘리퍼. 바퀴와 함께 돌지 않도록 차체에 붙인다
    for ay_ in (s['front'],s['rear']):
        for q in (-1,1):
            A=np.linspace(.35,1.45,8) if ay_>0 else np.linspace(math.pi-1.45,math.pi-.35,8)
            pts=[(ay_+.150*math.cos(a),s['R']+.150*math.sin(a)) for a in A]+[(ay_+.222*math.cos(a),s['R']+.222*math.sin(a)) for a in A[::-1]]
            parts.append(Part('detail',prism('cal',pts,'x',*sorted((q*(Wd-.165),q*(Wd-.088)))),hexc(0x5a1517),keep=True,ao=False))
    # 번호판은 민기님 요청으로 달지 않는다(개발판 78). 흡기구 살만 둔다
    fy=lambda x,z:max([v.co.y for v in body.data.vertices if abs(v.co.z-z)<.09 and abs(v.co.x-x)<.10] or [L-.05])
    fz=float(curve(s['bottom'],L-.05))+.105
    for k in range(4):
        zz=fz-.052+.034*k;parts.append(Part('detail',sweep('gr',[(x,fy(abs(x),fz)-.030-.02*abs(x),zz) for x in np.linspace(-.52,.52,9)],.0065,5),hexc(0x2b3036)))
    # 거울
    for q in (-1,1):
        my=D['a']-.20;mz=D['line'](my)+.085;mx=float(curve(s['cab'],my))+.10
        m=rbox('mirror',6,5,5,lambda x,yy,z:(q*(mx+x*.105),my+yy*.075+.03*np.abs(x)*-1,mz+z*.062*(1-.12*x)),r=.55)
        parts.append(Part('paint',m));parts.append(Part('detail',box('stalk',(q*(mx-.10),my-.005,mz-.045),(.12,.05,.025)),DARK))
        parts.append(Part('detail',box('mglass',(q*mx,my-.082,mz),(.16,.012,.085)),hexc(0x5b6c7a)))
    if kind=='sedan':
        bk=lambda x,z:min([v.co.y for v in body.data.vertices if abs(v.co.z-z)<.07 and abs(v.co.x-x)<.10] or [-L])
        for x in (-.42,-.21,0,.21,.42):parts.append(Part('detail',prism('fin2',[(bk(abs(x),.30)+.075,.265),(bk(abs(x),.30)+.38,.235),(bk(abs(x),.30)+.38,.33),(bk(abs(x),.38)+.045,.375)],'x',x-.008,x+.008),hexc(0x23282d),flat=True))
        for q in (-1,1):
            P=[]
            for x in np.linspace(.50,.76,7):
                for z in (.462,.484):h=SK.ray_cast(Vector((q*x,-L-1,z)),Vector((0,1,0)));P.append(tuple(h[0]+h[1]*.003))
            o=obj('refl',P,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(6)],False)
            if sum(f.normal.y for f in o.data.polygons)>0:o.data.flip_normals()
            parts.append(Part('detail',o,hexc(0x6d0c14),flat=True,keep=True,occlude=False,ao=False))
        parts.append(Part('detail',rbox('strip',14,3,3,lambda x,y,z:(x*.60,bk(0,.40)-.004+y*.012+.10*np.abs(x)**2.3,.405+z*.007),r=.4,edge=1),SILVER))
    # 지붕 안테나, 뒤 디퓨저 핀
    ay=s['roof'][3 if kind=='sedan' else 4][0]+.16;az=float(curve(s['roof'],ay))
    fin=prism('fin',[(ay-.09,az-.03),(ay+.08,az-.03),(ay+.03,az+.012),(ay-.05,az+.042),(ay-.085,az+.042)],'x',-.013,.013);parts.append(Part('detail',fin,DARK,flat=True))
    if kind=='suv':
        for q in (-1,1):
            ys=np.linspace(.0,-1.72,9);rail=sweep('rail',[(q*(float(curve(s['cab'],y))-s['lean']*(float(curve(s['roof'],y))-s['belt'])-.055),y,float(curve(s['roof'],y))-.030) for y in ys],.017,6);parts.append(Part('detail',rail,SILVER))
        sp=rbox('spoiler',14,6,3,lambda x,y,z:(x*0.56*(1-.03*y),-1.70-0.115+y*0.115+.05*x*x,float(curve(s['roof'],-1.70))-.012-.010*(1-y)+z*.013*(1.3+y)-.055*(x*0.56/.62)**2),r=.35);parts.append(Part('paint',sp))
    if kind=='hatch':
        sp=rbox('spoiler',14,6,3,lambda x,y,z:(x*0.5*(1-.03*y),s['roof'][3][0]-0.12+y*0.12+.05*x*x,float(curve(s['roof'],s['roof'][3][0]))-.012-.010*(1-y)+z*.013*(1.3+y)-.055*(x*0.5/.62)**2),r=.35);parts.append(Part('paint',sp))
    # 휠아치 안감: 어두운 원통 안쪽 면
    for y in (s['front'],s['rear']):
        for q in (-1,1):
            k=22;rr=s['R']+.026;V=[];F=[]
            for i in range(k+1):
                an=.06+(math.pi-.12)*i/k
                for x in (.57,Wd-.06):V.append((q*x,y+rr*math.cos(an),s['R']+.012+rr*math.sin(an)))
            for i in range(k):F.append((2*i,2*i+1,2*i+3,2*i+2))
            o=obj('liner',V,F)
            if sum((f.normal.z*(f.center.z-s['R'])) for f in o.data.polygons)>0:o.data.flip_normals()
            parts.append(Part('detail',o,hexc(0x0c0f13),keep=True))
    return parts,s

def rect2(a,b,c,d):a,b=min(a,b),max(a,b);return [(a,c),(b,c),(b,d),(a,d)]
def wheel_hd():
    """대형차 강철 휠. 가운데가 솟은 허브와 둥근 구멍 여덟 개"""
    rub=hexc(0x1b1e22);st=hexc(0xaeb6bd);dk=hexc(0x14171b);P=[]
    def lathe(prof,col,n=36,angle=40):
        V=[(x,r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n)) for x,r in prof for i in range(n)];F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]
        me=bpy.data.meshes.new('l');me.from_pydata(V,[],F);o=bpy.data.objects.new('l',me);bpy.context.scene.collection.objects.link(o);P.append(Part('wheel',o,col,angle=angle,keep=True))
    lathe([(-.118,.235),(-.12,.33),(-.10,.368),(-.05,.376),(.05,.376),(.10,.368),(.12,.33),(.118,.235)],rub);lathe([(.118,.235),(.122,.228),(.105,.215),(.02,.205),(.012,.15),(.03,.105)],st);lathe([(.03,.105),(.10,.098),(.108,.085),(.108,0)],st,20)
    for k in range(8):
        a=2*math.pi*(k+.5)/8;n=10;c=np.array([.178*math.cos(a),.178*math.sin(a)]);V=[(.0195,c[0]+.019*math.cos(2*math.pi*i/n),c[1]+.019*math.sin(2*math.pi*i/n)) for i in range(n)]
        o=obj('h',V,[tuple(range(n))],False);P.append(Part('wheel',o,dk,flat=True,keep=True))
        a=2*math.pi*k/8;b=box('nut',(.034,.128*math.cos(a),.128*math.sin(a)),(.03,.020,.020));P.append(Part('wheel',b,hexc(0x7e878f),flat=True,keep=True))
    for p in P:
        t=sum(f.normal.dot(Vector((1,0,0))+(Vector((0,f.center.y,f.center.z)).normalized()*.6 if Vector((0,f.center.y,f.center.z)).length>.3 else Vector()))*f.area for f in p.o.data.polygons)
        if t<0 and not p.o.name.startswith('nut'):p.o.data.flip_normals()
    return P

def wheel(far=False):
    """바깥면이 +x인 반지름 .376 휠. 타이어, 림, 겹살 다섯 쌍, 브레이크 디스크"""
    n=14 if far else 40;rub=hexc(0x1b1e22);rim=hexc(0xc3cad1);well=hexc(0x16191d);parts=[]
    def lathe(prof,col,nn=n,flat=False,angle=50):
        V=[(x,r*math.cos(2*math.pi*i/nn),r*math.sin(2*math.pi*i/nn)) for x,r in prof for i in range(nn)]
        F=[(j*nn+i,j*nn+(i+1)%nn,(j+1)*nn+(i+1)%nn,(j+1)*nn+i) for j in range(len(prof)-1) for i in range(nn)]
        me=bpy.data.meshes.new('l');me.from_pydata(V,[],F);o=bpy.data.objects.new('l',me);bpy.context.scene.collection.objects.link(o)
        f=me.polygons[0];c=f.center;out=Vector((0,c.y,c.z))
        parts.append(Part('wheel',o,col,angle=angle,keep=True));return o
    if far:
        lathe([(-.10,.30),(-.10,.372),(.10,.372),(.112,.30),(.112,.272)],rub);lathe([(.112,.272),(.095,.25),(.07,.22),(.09,.0)],hexc(0x767e87))
    else:
        lathe([(-.112,.27),(-.116,.335),(-.098,.366),(-.06,.376)],rub)
        # 홈 네 줄과 옆면의 테 두 줄
        lathe([(-.06,.376),(-.052,.376),(-.050,.366),(-.040,.366),(-.038,.377),(-.014,.377),(-.012,.367),(-.004,.367),(-.002,.377),(.022,.377),(.024,.367),(.034,.367),(.036,.377),(.06,.376),(.098,.366)],rub,angle=30)
        lathe([(.098,.366),(.108,.354),(.113,.352),(.1185,.338),(.1215,.336),(.122,.328),(.1195,.326),(.120,.304),(.1225,.302),(.121,.294),(.112,.281)],rub,angle=28)
        lathe([(.112,.281),(.120,.279),(.121,.270),(.108,.262),(-.03,.248)],rim)
        inner=lathe([(-.112,.27),(-.108,.262),(-.04,.25),(-.04,0)],well,20);lathe([(-.03,.25),(-.03,.0)],well,20);lathe([(-.012,.205),(.012,.205),(.012,.09)],hexc(0x6b7178),28)
        for k in range(5):
            for q in (-1,1):
                a=2*math.pi*k/5;pts=[]
                # 허브에서 림으로 갈라지는 얇은 살. 바깥으로 갈수록 앞으로 나온다
                sec=[(.045,.020,.062),(.12,.016,.070),(.20,.015,.088),(.268,.019,.112)];V=[]
                for r,w,x in sec:
                    c=a+q*(.10+.55*(r-.045));t=np.array([math.cos(c),math.sin(c)]);p=np.array([-t[1],t[0]])
                    for o,dx in ((-w,-.020),(-w*.72,0),(w*.72,0),(w,-.020)):b=t*r+p*o;V.append((x+dx,b[0],b[1]))
                F=[(4*i+j,4*i+j+1,4*i+j+5,4*i+j+4) for i in range(3) for j in range(3)]
                me=bpy.data.meshes.new('s');me.from_pydata(V,[],F);
                if sum(p.normal.x for p in me.polygons)<0:me.flip_normals()
                o=bpy.data.objects.new('s',me);bpy.context.scene.collection.objects.link(o);parts.append(Part('wheel',o,rim,angle=25,keep=True))
        lathe([(.045,.062),(.078,.055),(.082,.042),(.082,.0)],rim,16)
    for p in parts:
        me=p.o.data;t=0
        for f in me.polygons:
            c=f.center;r=Vector((0,c.y,c.z));t+=f.normal.dot(Vector((1.0,0,0))+ (r.normalized()*.6 if r.length>.3 else Vector()))*f.area
        if t<0:me.flip_normals()
    if not far:inner.data.flip_normals()      # 차 안쪽을 보는 면
    return parts
