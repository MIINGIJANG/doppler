"""거리 모델. 길은 -x 쪽, 거리 방향은 y. 건물 칸은 깊이 11.5m, 폭 14.45m"""
from kit import *
from heavy import text,facing,FONT,rect
import random
SPAN=14.45;DEPTH=11.5
class M:
    """사각면을 모아 한 물체로 만든다"""
    def __init__(s):s.V=[];s.F=[]
    def quad(s,*p):k=len(s.V);s.V+=p;s.F.append((k,k+1,k+2,k+3))
    def box(s,x0,x1,y0,y1,z0,z1,skip=''):
        p=lambda a,b,c:((x0,x1)[a],(y0,y1)[b],(z0,z1)[c])
        f=dict(l=((0,0,0),(0,0,1),(0,1,1),(0,1,0)),r=((1,0,0),(1,1,0),(1,1,1),(1,0,1)),f=((0,0,0),(1,0,0),(1,0,1),(0,0,1)),b=((0,1,0),(0,1,1),(1,1,1),(1,1,0)),t=((0,0,1),(1,0,1),(1,1,1),(0,1,1)),d=((0,0,0),(0,1,0),(1,1,0),(1,0,0)))
        for k,q in f.items():
            if k not in skip:s.quad(*[p(*i) for i in q])
    def out(s,name):
        me=bpy.data.meshes.new(name);me.from_pydata(s.V,[],s.F);me.update();o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);return o
class Building:
    def __init__(s,seed):s.m={};s.r=random.Random(seed);s.lit=[];s.blades=[];s.front=[]
    def g(s,group,color=(1,1,1)):return s.m.setdefault((group,color),M())
    def grid(s,x,y0,y1,z0,z1,cols,rows,mw,mh,sill,rec,wall=('wall',(1,1,1)),lit=.38,mull=0,frame=None):
        """x 면에 창을 cols*rows로 뚫는다. 창은 rec만큼 들어가고 벽 옆면이 드러난다"""
        W=s.g(*wall);cw=(y1-y0)/cols;ch=(z1-z0)/rows
        for r in range(rows):
            for c in range(cols):
                a,b=y0+c*cw,y0+(c+1)*cw;p,q=z0+r*ch,z0+(r+1)*ch;u,v=a+mw,b-mw;i=p+sill;j=q-mh
                L=lambda y,z,d=0:(x+d,y,z)
                W.quad(L(a,p),L(a,i),L(b,i),L(b,p));W.quad(L(a,j),L(a,q),L(b,q),L(b,j))
                W.quad(L(a,i),L(a,j),L(u,j),L(u,i));W.quad(L(v,i),L(v,j),L(b,j),L(b,i))
                W.quad(L(u,i),L(u,i,rec),L(v,i,rec),L(v,i));W.quad(L(u,j,rec),L(u,j),L(v,j),L(v,j,rec))
                W.quad(L(u,i),L(u,j),L(u,j,rec),L(u,i,rec));W.quad(L(v,i,rec),L(v,j,rec),L(v,j),L(v,i))
                on=s.r.random()<lit;t=(.55+.45*s.r.random()) if on else .02
                G=s.g('pane',(t,.5+.5*s.r.random(),0));G.quad(L(u,i,rec),L(u,j,rec),L(v,j,rec),L(v,i,rec))
                if mull:
                    T=s.g('trim',frame or hexc(0x3a444e))
                    for k in range(1,mull+1):y=u+(v-u)*k/(mull+1);T.box(x+rec-.05,x+rec,y-.03,y+.03,i,j,'rtd')
    def shell(s,h,x0=0,wall=('wall',(1,1,1)),front=False):
        W=s.g(*wall);y=SPAN/2;W.box(x0,DEPTH,-y,y,0,h,'ld' if not front else 'd')
    def ends(s,h,floor,z0,lit=.34,cols=(1.7,4.6,7.5,10.0),w=.62,frame=0xe9e4da,band=True):
        """옆 벽. 층마다 테두리가 있는 창과 층 띠를 둔다"""
        F=s.g('trim',hexc(frame))
        for e in (-1,1):
            y=e*SPAN/2;out=lambda d:y+e*d;z=z0;k=0
            while z+floor<=h+.05:
                if band and k:a,b=sorted((out(0),out(.055)));F.box(.0,DEPTH,a,b,z-.07,z+.07,'f' if e>0 else 'b')
                for x in cols:
                    lo,hi=z+floor*.27,z+floor*.80;a,b=sorted((out(0),out(.07)));F.box(x-w-.09,x+w+.09,a,b,lo-.10,hi+.08,'f' if e>0 else 'b')
                    t=.55+.45*s.r.random() if s.r.random()<lit else .02;G=s.g('pane',(t,.5+.5*s.r.random(),0));p=[(x-w,out(.075),lo),(x+w,out(.075),lo),(x+w,out(.075),hi),(x-w,out(.075),hi)];G.quad(*(p if e<0 else p[::-1]))
                    a,b=sorted((out(.07),out(.10)));F.box(x-.03,x+.03,a,b,lo,hi,'tdf' if e>0 else 'tdb')
                z+=floor;k+=1
    def blade(s,text_,y,z0,color,size=.62,x=-.12):
        """벽에서 튀어나온 세로 간판. 양쪽에서 읽힌다"""
        n=len(text_);H=n*(size+.14)+.34;s.g('neon',hexc(color)).box(x-1.05,x-.12,y-.13,y+.13,z0,z0+H);s.g('trim',hexc(0x353d45)).box(x-.14,x+.14,y-.04,y+.04,z0+.3,z0+.4);s.g('trim',hexc(0x353d45)).box(x-.14,x+.14,y-.04,y+.04,z0+H-.4,z0+H-.3)
        for i,ch in enumerate(text_):
            for e in (-1,1):s.blades.append((ch,size,x-.585,y+e*.142,z0+H-.17-(i+.5)*(size+.14),e))
    def crownsign(s,text_,y,z,size,color):
        """옥상 채널 글자"""
        T=s.g('trim',hexc(0x4a535c));w=len(text_)*size*.95
        for q in np.linspace(y-w/2,y+w/2,4):T.box(.55,.62,q-.03,q+.03,z,z+size*1.1)
        T.box(.50,.56,y-w/2,y+w/2,z+size*.18,z+size*.24);s.front.append((text_,size,y,z+size*.72,.48,color))
    def shop(s,h,signs,canopy=None,color=0x2e3a45,x=.0,frame=0x2b3239):
        """1층 가게: 통유리, 문, 간판띠"""
        n=len(signs);w=(SPAN-.5)/n;F=s.g('trim',hexc(frame))
        for k,(name,tint) in enumerate(signs):
            a=-SPAN/2+.25+k*w;b=a+w;q=.25 if k==0 else .20;s.g('wall').box(x-.10,x,a-q,a+.20,0,h,'rd');s.g('wall').box(x,x+.5,a-q,a+.20,0,h,'lrd'+('f' if k==0 else ''))
            G=s.g('pane',(1.0,.9,1));G.quad((x+.42,a+.2,.42),(x+.42,a+.2,h-.85),(x+.42,b-.2,h-.85),(x+.42,b-.2,.42))
            s.g('wall').box(x+.30,x+.5,a+.2,b-.2,0,.42,'rd')
            d=a+w*(.28 if k%2 else .72)
            for y in (d-.52,d,d+.52):F.box(x+.33,x+.43,y-.035,y+.035,.05,h-.85,'rd')
            for z in (.42,2.25,h-.87):F.box(x+.34,x+.43,a+.2,b-.2,z-.03,z+.03,'r')
            for y in np.linspace(a+.2,b-.2,4)[1:-1]:F.box(x+.36,x+.43,y-.025,y+.025,.42,h-.85,'rtd')
            S=s.g('trim',hexc(tint));S.box(x-.16,x+.5,a+.22,b-.22,h-.84,h-.14,'r')
            s.lit.append((name,a+w/2,h-.49,x-.165))
            if canopy:
                C=s.g('trim',hexc(canopy[k%len(canopy)]));yy=np.linspace(a+.25,b-.25,9)
                W2=s.g('trim',hexc(0xf1eee7))
                for i in range(8):
                    Q=C if i%2 else W2;u,v=yy[i],yy[i+1];Q.quad((x+.30,u,h-.86),(x-1.15,u,h-1.32),(x-1.15,v,h-1.32),(x+.30,v,h-.86));Q.quad((x-1.15,u,h-1.32),(x-1.15,u,h-1.50),(x-1.15,v,h-1.50),(x-1.15,v,h-1.32));Q.quad((x+.30,v,h-.88),(x-1.13,v,h-1.34),(x-1.13,u,h-1.34),(x+.30,u,h-.88))
        s.g('wall').box(x-.10,x,SPAN/2-.45,SPAN/2,0,h,'rd');s.g('wall').box(x,x+.5,SPAN/2-.45,SPAN/2,0,h,'lrdb')
    def parapet(s,h,t=.35,up=.7,over=.12,color=None):
        W=s.g('trim',hexc(color)) if color else s.g('wall');y=SPAN/2+over;W.box(-over,t,-y,y,h-.05,h+up);W.box(t,DEPTH,-y,-y+t,h-.05,h+up,'l');W.box(t,DEPTH,y-t,y,h-.05,h+up,'l')
    def roof(s,h,n=3):
        T=s.g('trim',hexc(0xaab2b8));K=s.g('trim',hexc(0x59636c))
        for i in range(n):
            a=s.r.uniform(-5.5,3.5);x=s.r.uniform(2.6,6.5);w=s.r.uniform(1.2,2.2);t=h+s.r.uniform(.8,1.3);T.box(x,x+w,a,a+w*.9,h,t,'d');K.box(x+.15,x+w-.15,a+.15,a+w*.9-.15,t,t+.10,'d')
        s.g('wall').box(6.2,9.8,-1.8,1.9,h,h+2.6,'d');T.box(6.0,10,-2.0,2.1,h+2.6,h+2.78)
        # 물탱크와 안테나
        W=s.g('trim',hexc(0x6f9fc0 if n%2 else 0xd8d3c6));y=s.r.choice((-4.6,4.6));m=10;P=[(4.2+.95*math.cos(2*math.pi*i/m),y+.95*math.sin(2*math.pi*i/m)) for i in range(m)]
        for i in range(m):
            a,b=P[i],P[(i+1)%m];W.quad((*a,h+.7),(*b,h+.7),(*b,h+2.5),(*a,h+2.5));W.quad((*a,h+2.5),(*b,h+2.5),(4.2,y,h+2.85),(4.2,y,h+2.85))
        for dx,dy in ((-.6,-.6),(.6,-.6),(.6,.6),(-.6,.6)):K.box(4.2+dx-.05,4.2+dx+.05,y+dy-.05,y+dy+.05,h,h+.72)
        K.box(8.4,8.47,.5,.57,h+2.7,h+6.2);K.box(8.1,8.77,.52,.55,h+5.2,h+5.25)
    def parts(s):
        P=[Part(g,m.out(g),c,flat=True,keep=g=='pane',ao=g not in('pane','neon')) for (g,c),m in s.m.items()]
        for name,y,z,x in s.lit:
            o=facing(text(name,min(.62,2.6/len(name)),lambda u,v:(x,y-u,z+v),(1,1,1)),(-1,0,0));P.append(Part('sign',o,(1,1,1),flat=True,keep=True))
        for ch,size,x,y,z,e in s.blades:P.append(Part('sign',facing(text(ch,size,lambda u,v:(x-e*u,y,z+v),(1,1,1)),(0,e,0)),(1,1,1),flat=True,keep=True,occlude=False))
        for t,size,y,z,x,c in s.front:P.append(Part('neon',facing(text(t,size,lambda u,v:(x,y-u,z+v),(1,1,1)),(-1,0,0)),hexc(c),flat=True,keep=True,occlude=False,ao=False))
        return P

def deck(b,h,y=SPAN/2):
    """옥상: 초록 방수 바닥"""
    b.g('trim',hexc(0x4f8a63)).quad((.35,-y+.2,h+.03),(DEPTH,-y+.2,h+.03),(DEPTH,y-.2,h+.03),(.35,y-.2,h+.03))
def aircon(b,y,z,x=0):
    """벽에 단 에어컨 실외기"""
    T=b.g('trim',hexc(0xdcdcd6));K=b.g('trim',hexc(0x33393d));T.box(x-.46,x-.10,y-.42,y+.42,z,z+.62,'r');m=8
    for i in range(m):
        p=lambda k:(x-.465,y+.10+.24*math.cos(2*math.pi*k/m),z+.31+.24*math.sin(2*math.pi*k/m))
        if i%2==0:K.quad(p(i),p(i+1),p(i+2),(x-.465,y+.10,z+.31))
    K.box(x-.44,x,y-.36,y-.32,z-.05,z,'r');K.box(x-.44,x,y+.32,y+.36,z-.05,z,'r')
def board(b,name,y0,y1,z0,z1,color,ink=0xffffff,x=0,size=None):
    """층마다 거는 가로 간판"""
    if size is None:
        # 가게마다 간판 폭과 높이, 튀어나온 정도가 다르다. 오래된 간판은 색이 바랬다
        w=(y1-y0)*b.r.choice((0,0,.06,.12,.18));e=b.r.random();y0+=w*e;y1-=w*(1-e);k=(z1-z0)*b.r.choice((0,.10,.22,.30));z1-=k*.5;z0+=k*.5;x-=b.r.choice((0,0,.05,.12))
        old=b.r.choice((0,.10,.22,.34));m=lambda v:int(v+(150-v)*old);color=(m(color>>16&255)<<16)|(m(color>>8&255)<<8)|m(color&255)
    S=b.g('trim',hexc(color));S.box(x-.20,0 if size is None else x,y0,y1,z0,z1,'r');E=b.g('trim',hexc(0xd9dad6));E.box(x-.21,x-.19,y0,y1,z1-.03,z1+.02,'r');k=size or min((z1-z0)*.70,(y1-y0)/(len(name)*.98))
    b.front.append((name,k,(y0+y1)/2,(z0+z1)/2,x-.212,ink))
def stair(b,y0,y1,z0,z1,floor,wall):
    """계단실: 좁은 세로 창"""
    W=b.g(*wall);W.box(-.16,.02,y0,y1,z0,z1+.9,'r');m=(y0+y1)/2;G=b.g('pane',(.75,.92,0));F=b.g('trim',hexc(0x59646c));z=z0+.6
    while z+floor<z1+1:
        G.quad((-.165,m-.38,z),(-.165,m-.38,z+1.9),(-.165,m+.38,z+1.9),(-.165,m+.38,z));F.box(-.20,-.16,m-.42,m+.42,z+.92,z+.98,'r');F.box(-.20,-.16,m-.42,m-.38,z,z+1.9,'r');F.box(-.20,-.16,m+.38,m+.42,z,z+1.9,'r');z+=floor
def retail():
    """2층 가게. 모퉁이 카페와 분식"""
    b=Building(3);b.shell(7.3);b.shop(3.8,[('카페',0x2b2f33),('납작만두',0xb8402f)],frame=0x23282c);b.grid(0,-SPAN/2,SPAN/2,3.8,7.3,4,1,.16,.95,.55,.16,mull=2,lit=.8);board(b,'달빛스터디',-6.6,-.5,6.45,7.15,0x1f3a5c);board(b,'네일 헤어',.4,6.7,6.45,7.15,0xe9e4da,0x3a3a3a)
    b.parapet(7.3,up=.55,color=0xcfcfca);deck(b,7.3);b.roof(7.3,2);aircon(b,-7.0+.4,4.0);aircon(b,3.7,4.0);b.ends(7.3,3.4,3.8,frame=0xd8d8d2);b.blade('만두',SPAN/2-.5,4.1,0xb8402f,.62);return b.parts(),7.85
def brick():
    """붉은 벽돌 4층 상가주택"""
    H=3.8;n=3;h=H+3.0*n;b=Building(8);b.shell(h);b.shop(H,[('국밥',0x8e2a20),('부동산',0x1f5f9a),('세탁소',0x2f7f6b)],frame=0x3a4046);b.grid(0,-SPAN/2,SPAN/2,H,h,5,n,.44,.55,.85,.14,mull=1,frame=hexc(0xa9aca8))
    T=b.g('trim',hexc(0xcfc9bd))
    for f in range(n):T.box(-.05,.02,-SPAN/2,SPAN/2,H+3.0*f-.07,H+3.0*f+.07,'r')
    for y in (-SPAN/2+SPAN/5,SPAN/2-SPAN/5):b.g('trim',hexc(0xc9a23a)).box(-.10,-.05,y-.03,y+.03,1.2,h-1,'r')
    for f in range(n):
        for k in (0,3) if f%2 else (1,4):aircon(b,-SPAN/2+SPAN/5*(k+.5),H+3.0*f+.18)
    board(b,'분지태권도',-SPAN/2+.4,-SPAN/2+6.2,H+3.0-.36,H+3.0+.42,0x1b4d8f)
    b.parapet(h,up=.9,over=.05);deck(b,h);b.ends(h,3.0,H,frame=0xcfc9bd);b.blade('국밥',-SPAN/2+.45,H+.4,0xa12c22,.66);b.blade('치킨',SPAN/2-.45,H+.9,0xd98a1c,.62);b.roof(h,3);return b.parts(),h+.9
def fins():
    H=4.4;n=6;h=H+3.4*n;b=Building(11);b.shell(h);b.shop(H,[('은행',0x27517a),('편의점',0x2d7a4b)],frame=0x59636c);b.grid(0,-SPAN/2,SPAN/2,H,h,8,n,.10,.34,.70,.20,lit=.45,mull=0)
    T=b.g('trim',hexc(0xf0f1ee))
    K=b.g('trim',hexc(0x55616b));A=b.g('trim',hexc(0x8d6b4d))
    for i,y in enumerate(np.linspace(-SPAN/2+.16,SPAN/2-.16,9)):(T if i%4==0 else A if i%2 else T).box(-.24 if i%4==0 else -.11,.04,y-(.13 if i%4==0 else .06),y+(.13 if i%4==0 else .06),H-.05,h+.6,'r')
    for f in range(n):K.box(-.03,.02,-SPAN/2+.2,SPAN/2-.2,H+3.4*f+.14,H+3.4*f+.68,'r')
    for f,k in ((0,2),(1,5),(2,1),(3,6),(4,3)):aircon(b,-SPAN/2+SPAN/8*(k+.5),H+3.4*f+.10,-.02)
    for f in range(n+1):z=H+3.4*f;T.box(-.17,.02,-SPAN/2,SPAN/2,z-.12,z+.14,'r')
    b.parapet(h,up=.6,color=0xf0f1ee);b.ends(h,3.4,H,frame=0xf0f1ee,w=.8);b.crownsign('새벽은행',0,h+.6,1.5,0x4fb3ff);b.roof(h);return b.parts(),h+.6
def curtain():
    H=4.8;n=7;h=H+3.6*n;b=Building(17);b.shell(h,.05);b.shop(H,[('라운지',0x23303c)],frame=0x9aa5ae)
    b.grid(0,-SPAN/2,SPAN/2,H,h,6,n,.045,.05,.05,.06,wall=('trim',hexc(0x56636f)),lit=.42)
    T=b.g('trim',hexc(0xc7d0d7))
    for y in np.linspace(-SPAN/2,SPAN/2,7):T.box(-.16,.02,y-.05,y+.05,H,h+1.1,'r')
    for f in range(n+1):z=H+3.6*f;T.box(-.07,.02,-SPAN/2,SPAN/2,z-.10,z+.42,'r')
    for y0,y1 in ((-SPAN/2,-SPAN/2+.35),(SPAN/2-.35,SPAN/2)):T.box(-.24,.05,y0,y1,H-.4,h+1.1,'r');T.box(.05,.8,y0,y1,h,h+1.1,'l')
    T.box(-1.6,.3,-3.4,3.4,3.55,3.80);b.ends(h,3.6,H,frame=0x9fb0bb,cols=(1.6,4.3,7.0,9.7),w=1.15,lit=.4);b.roof(h);return b.parts(),h+1.1
def homes():
    """주상복합: 아래 두 층은 상가, 위는 발코니 창이 이어지는 아파트"""
    H=4.4;P=8.0;n=11;F=2.9;h=P+F*n;b=Building(23);b.shell(h);b.shop(H,[('마트',0x1d6b46),('약국',0x15803f),('치과',0x2a6fb0)],frame=0x3b444d);b.grid(0,-SPAN/2,SPAN/2,H,P,4,1,.10,.95,.55,.12,mull=2,lit=.8)
    board(b,'소아과 이비인후과',-7.0,.2,P-1.0,P-.12,0xf3f1ea,0x1d4f86);board(b,'요가 필라테스',.5,7.0,P-1.0,P-.12,0x3b4650)
    b.grid(0,-SPAN/2,SPAN/2,P,h,4,n,.30,.36,.62,.34,lit=.52,mull=1,frame=hexc(0x79838a))
    T=b.g('trim',hexc(0xdfe0dc));A=b.g('trim',hexc(0x7d8b92));R=b.g('rail',(1,1,1));cw=SPAN/4
    for c in range(4):
        y=-SPAN/2+cw*(c+.5);R.quad((-.02,y-cw/2+.32,P+.1),(-.02,y-cw/2+.32,h-.2),(-.02,y+cw/2-.32,h-.2),(-.02,y+cw/2-.32,P+.1)) if False else None
    for c in range(5):y=-SPAN/2+cw*c;(A if c%2 else T).box(-.13,.02,max(-SPAN/2,y-.24),min(SPAN/2,y+.24),P,h+.9,'r')
    # 베란다: 층마다 내민 바닥과 난간, 듬성듬성 놓인 실외기와 화분
    L=b.g('trim',hexc(0x5d6a72));G2=b.g('trim',hexc(0xb7c3c8))
    for f in range(n+1):T.box(-.46 if f<n else -.14,.02,-SPAN/2+.1,SPAN/2-.1,P+F*f-.10,P+F*f+.12,'r')
    for f in range(n):
        z=P+F*f
        for c in range(4):
            y=-SPAN/2+cw*(c+.5);a,e=y-cw/2+.30,y+cw/2-.30;(G2 if (f+c)%5 else L).box(-.45,-.41,a,e,z+.12,z+.92,'rtd');L.box(-.47,-.39,a,e,z+.92,z+1.02,'r')
            if b.r.random()<.34:aircon(b,y+b.r.uniform(-.8,.8),z+.14,.10)
    b.parapet(h,up=1.1,color=0xdfe0dc);deck(b,h)
    # 옆벽: 창이 적고 동 번호가 크게 적힌다
    for e in (-1,1):
        y=e*SPAN/2
        for x0,x1 in ((3.0,3.5),(8.2,8.7)):lo,hi=sorted((y,y+e*.05));A.box(x0,x1,lo,hi,P,h,'f' if e>0 else 'b')
        for i,ch in enumerate('101' if e<0 else '102'):b.blades.append((ch,1.9,5.85+(i-1)*1.25*(1 if e<0 else -1),y+e*.03,h-2.6,e)) if False else None
        z=P+.8
        while z<h-1.6:
            for xa,xb in ((1.0,2.3),(5.2,6.5),(9.6,10.9)):
                lo,hi=sorted((y,y+e*.06));T.box(xa-.10,xb+.10,lo,hi,z-.12,z+1.42,'f' if e>0 else 'b')
                G=b.g('pane',(.8 if b.r.random()<.35 else .02,b.r.random(),0));q=y+e*.065;p=[(xa,q,z),(xb,q,z),(xb,q,z+1.3),(xa,q,z+1.3)];G.quad(*(p if e<0 else p[::-1]))
                lo,hi=sorted((y+e*.05,y+e*.09));L.box((xa+xb)/2-.03,(xa+xb)/2+.03,lo,hi,z,z+1.3,'f' if e>0 else 'b')
            lo,hi=sorted((y,y+e*.035));T.box(0,DEPTH,lo,hi,z-.72,z-.60,'f' if e>0 else 'b');z+=F
        S2=b.g('trim',hexc(0x8a5f45));lo,hi=sorted((y,y+e*.04));S2.box(3.5,3.9,lo,hi,P,h,'f' if e>0 else 'b');S2.box(7.8,8.2,lo,hi,P,h,'f' if e>0 else 'b')
    b.roof(h,1);return b.parts(),h+1.1
def terrace():
    """학원 건물: 짙은 금속 패널과 띠창, 층마다 간판"""
    H=4.2;n=5;F=3.5;h=H+F*n;b=Building(31);b.shell(h);b.shop(H,[('편의점',0x3c3f8f),('안경',0x1f8f8a),('문구',0xd0702a)],frame=0x31393f);w=('trim',hexc(0x5c6468));b.grid(0,-SPAN/2+2.6,SPAN/2,H,h,3,n,.07,1.12,.50,.12,wall=w,mull=3,lit=.72,frame=hexc(0x2c3338));stair(b,-SPAN/2,-SPAN/2+2.6,H,h,F,('trim',hexc(0xb9683a)))
    N=[('수학의숲',0x1b57a6,'영어마루',0xf2efe6),('달구벌치과',0xf4f5f2,'내과',0x1f7a55),('코딩학원',0x23303c,'피아노',0x7c2f5a),('독서실',0x2f6b4a,'미술교습소',0xe8b33a),('한의원',0x7a2f28,'당구장',0x1d3557)]
    for f,(p,c,q,d) in enumerate(N):
        z=H+F*f+F-1.02;board(b,p,-SPAN/2+2.75,1.7,z,z+.90,c,0x20303f if c>0xd00000 else 0xffffff);board(b,q,1.95,SPAN/2-.1,z,z+.90,d,0x20303f if d>0xe00000 else 0xffffff)
    b.parapet(h,up=.8,color=0x5c6468);deck(b,h);b.ends(h,F,H,frame=0x747c80,band=False);b.blade('학원',SPAN/2-.45,H+.6,0x1b57a6,.72);b.crownsign('달구벌학원',-.4,h+.8,1.25,0xffffff);b.roof(h);return b.parts(),h+.8
def arcade():
    """근린상가: 밝은 석재 벽, 넓은 창, 층마다 가로 간판과 튀어나온 간판"""
    H=4.1;n=4;F=3.35;h=H+F*n;b=Building(41);b.shell(h);b.shop(H,[('막창',0xa3271f),('휴대폰',0xd92f6a if False else 0x1c4fa0),('빵집',0x6b4327)],frame=0x2a3037);b.grid(0,-SPAN/2,SPAN/2-2.5,H,h,4,n,.18,1.05,.62,.18,mull=2,lit=.68,frame=hexc(0x59626a));stair(b,SPAN/2-2.5,SPAN/2,H,h,F,('wall',(1,1,1)))
    N=[('노래방',0x4a2a7a,'만화카페',0xe9a92c),('정형외과',0xf3f4f1,'미용실',0xb23a5c),('세무사무소',0x23465f,'탁구장',0x2d7a4b),('헬스',0x1b1f24,'북성스튜디오',0xe6e2d8)]
    for f,(p,c,q,d) in enumerate(N):
        z=H+F*f+F-.96;board(b,p,-SPAN/2+.15,-1.3,z,z+.82,c,0x1f4f7a if c>0xd00000 else 0xffffff);board(b,q,-1.05,SPAN/2-2.65,z,z+.82,d,0x2b2b2b if d>0xe00000 else 0xffffff)
    for f in range(n):aircon(b,-SPAN/2+1.0+(f%2)*5.8,H+F*f+.02)
    b.parapet(h,up=.95,over=.04);deck(b,h);b.ends(h,F,H,frame=0xc9cbc7);b.blade('노래방',SPAN/2-.45,H+.5,0x5a2f9a,.62);b.blade('정형외과',SPAN/2-.45,H+3.7,0x1f7a55,.62);b.blade('막창',-SPAN/2+.45,H+.3,0xc02d22,.70);b.roof(h,2);return b.parts(),h+.95
def tower():
    """계단처럼 물러나는 유리 건물. 꼭대기에 빛 띠가 있다"""
    H=5.0;b=Building(47);F=3.6;n1,n2=6,4;h1=H+F*n1;h=h1+F*n2;b.shell(h1,.05);b.shop(H,[('로비',0x1f2a36)],frame=0x7f8c97);dark=('trim',hexc(0x33404d));b.grid(0,-SPAN/2,SPAN/2,H,h1,8,n1,.03,.42,.05,.05,wall=dark,lit=.5)
    T=b.g('trim',hexc(0xdfe6ea));y=SPAN/2
    for f in range(n1+1):z=H+F*f;T.box(-.28,.02,-y,y,z-.14,z+.12,'r')
    b.g(*dark).box(2.4,DEPTH,-y+1.6,y-1.6,h1,h,'ld');b.grid(2.4,-y+1.6,y-1.6,h1,h,6,n2,.03,.42,.05,.05,wall=dark,lit=.5)
    for f in range(1,n2+1):z=h1+F*f;T.box(2.12,2.42,-y+1.6,y-1.6,z-.14,z+.12,'r')
    for f in range(n2+1):
        z=h1+F*f
        for e in (-1,1):lo,hi=sorted((e*(y-1.6),e*(y-1.52)));T.box(2.4,DEPTH,lo,hi,z-.14,z+.12)
        if f<n2:
            for e in (-1,1):
                for x in (4.0,6.6,9.2):q=e*(y-1.55);G0=b.g('pane',(.7 if b.r.random()<.5 else .02,b.r.random(),0));pp=[(x-1.15,q,z+.5),(x+1.15,q,z+.5),(x+1.15,q,z+3.1),(x-1.15,q,z+3.1)];G0.quad(*(pp if e<0 else pp[::-1]))
    for q in np.linspace(-y+.06,y-.06,5):T.box(-.36,.02,q-.09,q+.09,H-.3,h1+.12,'r')
    N=b.g('neon',hexc(0x7fd0ff));N.box(2.0,2.3,-y+1.4,y-1.4,h+.25,h+.62);T.box(2.0,DEPTH,-y+1.4,y-1.4,h,h+.25);T.box(-.3,DEPTH,-y-.1,y+.1,h1,h1+.22)
    G=b.g('trim',hexc(0x5b8a4e))
    for q in np.linspace(-6,6,8):G.box(.5,1.5,q-.62,q+.62,h1+.2,h1+.85+.25*math.sin(q*3))
    T.box(-1.8,.3,-2.6,2.6,3.7,3.95);b.ends(h1,F,H,frame=0x8fa1ad,cols=(1.6,4.3,7.0,9.7),w=1.15,lit=.45);b.roof(h,1);return b.parts(),h+.6
BUILD=dict(arcade=arcade,tower=tower,retail=retail,brick=brick,fins=fins,curtain=curtain,homes=homes,terrace=terrace)

from plants import tree,leaves,shrub,shrub_leaves
LEAVES=dict(cedar=lambda:leaves('cedar'),cedar_old=lambda:leaves('cedar_old'),tree_round=lambda:leaves('round'),tree_tall=lambda:leaves('tall'),shrub=shrub_leaves)
def lamp():
    P=[];st=hexc(0x59646f);pts=[(1.35,0,0),(1.35,0,4.9)]+[(1.35-1.75*(1-math.cos(t)),0,4.9+1.47*math.sin(t)) for t in np.linspace(.15,1.5,8)]+[(-.75,0,6.37)]
    P.append(Part('metal',sweep('p',pts,[.085]*2+[.062]*(len(pts)-2),10),st));P.append(Part('metal',cylz((1.35,0),.15,0,.42,14),st));P.append(Part('metal',cylz((1.35,0),.21,0,.06,14),st))
    P.append(Part('metal',rbox('h',6,8,3,lambda x,y,z:(-.86+y*.46,x*.15*(1-.25*y),6.37+z*.05),r=.35),hexc(0x3f4851)));P.append(Part('lamp',box('l',(-.88,0,6.312),(.72,.20,.018)),(1,1,1),flat=True,keep=True))
    # 보행자용 낮은 등과 배너
    P.append(Part('metal',sweep('a2',[(1.35,0,3.35),(1.75,0,3.5),(2.0,0,3.45)],.035,6),st));P.append(Part('lamp',rbox('l2',5,5,3,lambda x,y,z:(2.05+x*.14,y*.14,3.38+z*.05),r=.5),(1,1,1),keep=True))
    return P
def cylz(c,r,z0,z1,n=12):return prism('c',[(c[0]+r*math.cos(2*math.pi*i/n),c[1]+r*math.sin(2*math.pi*i/n)) for i in range(n)],'z',z0,z1)
def bench():
    P=[];w=hexc(0xa87448);k=hexc(0x434c55)
    for x in (-.20,-.07,.06,.19):P.append(Part('metal',box('s',(x,0,.45),(.105,1.9,.04)),w,flat=True))
    for z in (.62,.76,.90):P.append(Part('metal',box('b',(.27+.05*(z-.62)/.28,0,z),(.035,1.9,.10)),w,flat=True))
    for y in (-.75,.75):
        P.append(Part('metal',sweep('l',[(-.24,y,0),(-.22,y,.42),(.22,y,.42),(.33,y,.94)],.028,6),k));P.append(Part('metal',sweep('l2',[(.24,y,0),(.20,y,.42)],.028,6),k));P.append(Part('metal',sweep('l3',[(-.24,y,.42),(-.22,y,.66),(.26,y,.66)],.022,6),k))
    # 옆에 놓인 분리수거함
    for y,c in ((1.45,0x3f6f8f),(1.95,0x5a7a54)):P.append(Part('metal',rbox('bin',5,5,5,lambda a,b,z,y=y:(a*.21,y+b*.21,.48+z*.46),r=.25),hexc(c)));P.append(Part('metal',box('slot',(-.212,y,.80),(.01,.26,.05)),hexc(0x14181c),flat=True))
    return P
def planter():
    P=[];g=hexc(0xb9bfc2)
    for q in (-1,1):P.append(Part('metal',box('a',(q*.96,0,.12),(.14,5.6,.24)),g,flat=True));P.append(Part('metal',box('b',(0,q*2.73,.12),(1.8,.14,.24)),g,flat=True))
    P.append(Part('metal',box('soil',(0,0,.13),(1.8,5.34,.16)),hexc(0x4b4136),flat=True,ao=False))
    return P
def busstop():
    """버스 정류장: 유리 벽, 긴 지붕, 의자, 안내 화면. 앞이 -x(길 쪽)"""
    P=[];k=hexc(0x3a444b);W=6.4
    for y in (-W/2+.1,0,W/2-.1):P.append(Part('metal',box('c',(.62,y,1.25),(.09,.09,2.5)),k,flat=True))
    P.append(Part('metal',rbox('roof',8,12,3,lambda a,b,c:(-.02+a*.92,b*(W/2+.12),2.58+c*.07+a*.05),r=.3,edge=1),hexc(0x4b565e)));P.append(Part('metal',box('fas',(-.95,0,2.55),(.05,W+.2,.24)),hexc(0x1f5f9f),flat=True))
    P.append(Part('lamp',box('lt',(-.1,0,2.495),(.16,W-.6,.02)),(1,1,1),flat=True,keep=True))
    for y0,y1 in ((-W/2+.15,-.05),(.05,W/2-.15)):P.append(Part('rail',box('g',(.62,(y0+y1)/2,1.32),(.012,y1-y0,1.9)),(1,1,1),flat=True,keep=True,ao=False,occlude=False))
    P.append(Part('rail',box('g2',(.12,W/2-.1,1.32),(.95,.012,1.9)),(1,1,1),flat=True,keep=True,ao=False,occlude=False))
    P.append(Part('metal',box('seat',(.30,-.6,.46),(.38,3.0,.05)),hexc(0xa87448),flat=True))
    for y in (-1.8,.6):P.append(Part('metal',box('leg',(.30,y,.22),(.30,.06,.44)),k,flat=True))
    P.append(Part('metal',box('ad',(.05,-W/2+.05,1.30),(1.10,.14,2.0)),k,flat=True))
    # 광고판: 지어낸 단풍 걷기 행사 그림. 하늘, 해, 산 세 겹, 글자
    ax=.05;az=1.38
    for e in (-1,1):
        q=lambda pts,d,c,e=e:P.append(Part('metal',prism('ad',[(ax+e*u*-1,az+v) for u,v in pts],'y',min(0,e*d)-W/2+.05+(e*.070),max(0,e*d)-W/2+.05+(e*.070)),hexc(c),flat=True,keep=True,ao=False,occlude=False))
        q([(-.47,-.81),(.47,-.81),(.47,.81),(-.47,.81)],.004,0xe9b98a);q([(-.47,.25),(.47,.25),(.47,.81),(-.47,.81)],.006,0xd98f5c)
        q([(.18+.13*math.cos(t),.40+.13*math.sin(t)) for t in np.linspace(0,6.283,17)[:-1]],.008,0xfff0cf)
        q([(-.47,.02),(-.30,.22),(-.12,.10),(.10,.34),(.30,.12),(.47,.24),(.47,-.81),(-.47,-.81)],.010,0xa5543c);q([(-.47,-.18),(-.20,.02),(.06,-.16),(.28,-.02),(.47,-.14),(.47,-.81),(-.47,-.81)],.012,0x74342d);q([(-.47,-.42),(-.10,-.28),(.22,-.42),(.47,-.32),(.47,-.81),(-.47,-.81)],.014,0x32262a)
        for t,z_,sz,co in (('단풍길 걷기',.62,.13,0xfffaf0),('11월 7일 토요일',-.60,.075,0xf4dcb8)):P.append(Part('metal',facing(text(t,sz,lambda u,v,z_=z_,e=e:(ax-e*u*-1*-1 if 0 else ax+(u if e<0 else -u),-W/2+.05+e*.088,az+z_+v),(1,1,1)),(0,e,0)),hexc(co),flat=True,keep=True,occlude=False,ao=False))
    P.append(Part('metal',box('led',(-.55,1.4,2.28),(.10,1.10,.34)),hexc(0x11161a),flat=True))
    for t,c,z in (('3분 뒤 도착',0xffb43a,2.35),('여유',0x7be08a,2.20)):P.append(Part('sign',facing(text(t,.13,lambda u,v,z=z:(-.605,1.4-u,z+v),(1,1,1)),(-1,0,0)),hexc(c),flat=True,keep=True,occlude=False,ao=False))
    P.append(Part('sign',facing(text('버스정류장',.17,lambda u,v:(-.98,-u,2.55+v),(1,1,1)),(-1,0,0)),(1,1,1),flat=True,keep=True,occlude=False,ao=False))
    return P
def guide():
    """길 위로 뻗은 방향 표지. 원점은 보도 기둥, 표지는 -x 길 위에서 뒤(-y)를 본다"""
    st=hexc(0x8e979c);bl=hexc(0x1450a0);P=[Part('metal',sweep('p',[(0,0,0),(0,0,6.6)],[.14,.11],12),st),Part('metal',cylz((0,0),.24,0,.10,12),st)]
    for z in (5.75,6.45):P.append(Part('metal',sweep('a',[(0,0,z),(-6.2,0,z)],[.075,.06],8),st))
    P.append(Part('metal',rbox('pan',6,3,5,lambda a,b,c:(-3.9+a*2.35,-.12+b*.03,6.1+c*1.02),r=.08,edge=1),bl))
    T=lambda t,size,x,z,c=(1,1,1):P.append(Part('sign',facing(text(t,size,lambda u,v:(x+u,-.158,z+v),(1,1,1)),(0,-1,0)),c,flat=True,keep=True,occlude=False,ao=False))
    bar=lambda x0,x1,z0,z1:P.append(Part('sign',box('b',((x0+x1)/2,-.156,(z0+z1)/2),(x1-x0,.004,z1-z0)),(1,1,1),flat=True,keep=True,ao=False,occlude=False))
    for z in (5.12,7.08):bar(-6.19,-1.61,z-.012,z+.012)
    for x in (-6.2,-1.6):bar(x-.012,x+.012,5.12,7.08)
    # 화살표: 곧장, 왼쪽, 오른쪽
    bar(-3.96,-3.84,5.35,6.22);bar(-5.0,-2.8,5.72,5.84)
    tri=lambda a,b,c:P.append(Part('sign',facing(obj('t',[(q[0],-.158,q[1]) for q in (a,b,c)],[(0,1,2)],False),(0,-1,0)),(1,1,1),flat=True,keep=True,occlude=False,ao=False))
    tri((-4.12,6.16),(-3.68,6.16),(-3.90,6.48));tri((-4.95,5.60),(-4.95,5.96),(-5.25,5.78));tri((-2.85,5.60),(-2.85,5.96),(-2.55,5.78))
    T('범어네거리',.44,-3.9,6.80);T('앞산',.44,-5.52,6.22);T('동대구역',.40,-2.42,6.22)
    return P
def scooter():
    """길가에 세워 둔 배달 스쿠터. 앞이 +y"""
    P=[];k=hexc(0x15181b);r=hexc(0xffffff)
    for y in (-.62,.62):
        P.append(Part('metal',cyl('w',(y,.24),.24,-.055,.055,12),k));P.append(Part('metal',cyl('h',(y,.24),.12,-.06,.06,8),hexc(0x9aa1a6)))
    P.append(Part('wall',rbox('b',4,6,4,lambda a,b,c:(a*(.17-.03*c),-.42+b*.42,.55+c*.17+.05*b),r=.4,edge=1),r));P.append(Part('wall',rbox('f',4,3,5,lambda a,b,c:(a*.19,.44+b*.07-.13*c,.66+c*.34),r=.4,edge=1),r));P.append(Part('metal',box('d',(0,.12,.30),(.30,.62,.06)),k,flat=True))
    P.append(Part('metal',rbox('s',4,5,2,lambda a,b,c:(a*.15,-.42+b*.36,.78+c*.05),r=.4,edge=1),k));P.append(Part('metal',box('bx',(0,-.86,1.06),(.44,.42,.42)),hexc(0x2f8f6b),flat=True));P.append(Part('metal',sweep('hb',[(-.32,.30,1.06),(0,.34,1.02),(.32,.30,1.06)],.022,5),k));P.append(Part('metal',sweep('fk',[(0,.36,.95),(0,.62,.26)],.03,5),k))
    return P
def cabinet():
    """보도 위 전력함"""
    P=[Part('metal',rbox('b',4,4,4,lambda a,b,c:(a*.42,b*.62,.68+c*.60),r=.06,edge=1),hexc(0x7f8a83)),Part('metal',box('p',(0,0,.04),(1.0,1.4,.10)),hexc(0xa3a49f),flat=True)]
    for y in (-.31,.31):P.append(Part('metal',box('v',(-.425,y,1.02),(.012,.42,.22)),hexc(0x4f5853),flat=True));P.append(Part('metal',box('h',(-.43,y*.2,.70),(.02,.03,.12)),hexc(0x23282a),flat=True))
    return P
def railcar():
    """모노레일 3량. 궤도빔 윗면이 z=0, 길이 방향이 x. 폭 2.98m, 1량 15.1m, 빔을 감싸는 치마까지 높이 5.2m"""
    P=[];w=hexc(0xe9ebea);k=hexc(0x15191d);yl=hexc(0xf0b013);L=15.1
    for c in (-1,0,1):
        X=c*15.55;nose=c
        def shell(a,b,z,X=X,nose=nose):
            e=a*nose if nose else 0*a;t=ss(.80,1,e);return X+a*L/2-nose*.75*t*ss(-.5,1.,z),b*1.49*(1-.10*t)*(1-.06*ss(.7,1,z)),1.75+z*2.0-.10*t*ss(.6,1,z)
        o=rbox('car',18,6,8,shell,r=.14,edge=2)
        def col(p,n,X=X,nose=nose):
            z=p.z;end=nose and (p.x-X)*nose>L/2-.55
            return yl if (z<.95 and z>.30) or (end and z<1.45) else w
        P.append(Part('metal',o,col))
        for q in (-1,1):
            for x0 in np.linspace(-6.0,6.0,6):P.append(Part('pane',box('wn',(X+x0,q*1.492,2.20),(2.12,.02,1.16)),(.92,.95,0),flat=True,keep=True,ao=False,occlude=False))
            for x0 in (-3.6,3.6):P.append(Part('metal',box('dr',(X+x0,q*1.50,1.75),(.05,.02,2.4)),k,flat=True))
            P.append(Part('metal',box('bd',(X,q*1.487,2.20),(L-2.2,.012,1.32)),k,flat=True));P.append(Part('metal',box('sk',(X,q*1.18,-.62),(L-1.2,.50,1.30)),hexc(0x4a5258),flat=True))
        if nose:P.append(Part('pane',rbox('ws',3,5,4,lambda a,b,z,X=X,nose=nose:(X+nose*(L/2-.33-.36*(z+1)/2+a*.03),b*1.22,2.36+z*.78),r=.2,edge=1),(.75,.95,0),keep=True,ao=False));[P.append(Part('lamp',box('hl',(X+nose*(L/2+.0),q*.95,1.12),(.05,.34,.14)),(1,1,1),flat=True,keep=True)) for q in (-1,1)]
        P.append(Part('metal',rbox('ac',6,4,2,lambda a,b,z,X=X:(X+a*2.2,b*.8,3.80+z*.12),r=.3,edge=1),hexc(0xb9bfc1)))
        if c<1:P.append(Part('metal',box('jt',(X+7.775,0,1.75),(.5,2.3,3.0)),k,flat=True))
    return P
def railpier():
    """T자 교각. 위 받침이 z=8.2"""
    c=hexc(0xb7b5ae);o=prism('t',roundpoly([(-.95,0),(.95,0),(.95,5.7),(3.1,7.35),(3.1,8.2),(-3.1,8.2),(-3.1,7.35),(-.95,5.7)],[.05,.05,.6,.2,.05,.05,.2,.6]),'x',-.85,.85)
    return [Part('wall',o,(1,1,1),flat=True)]
def signal_pole():
    st=hexc(0x4d5863);return [Part('metal',cylz((0,0),.17,0,.95,14),st),Part('metal',sweep('p',[(0,0,0),(0,0,5.0),(0,0,5.95)],[.12,.095,.085],12),st),Part('metal',cylz((0,0),.24,0,.07,14),st),Part('metal',rbox('cab',5,5,6,lambda x,y,z:(x*.16,y*.12-.2,1.6+z*.30),r=.2),hexc(0x8d979f)),Part('metal',box('btn',(0,-.13,1.12),(.13,.10,.22)),hexc(0xe0b23c))]
def signal_head():
    """원점은 렌즈 높이(5.4m). 팔은 +x 기둥에서 -x로, 렌즈는 -y를 본다. three의 +z"""
    k=hexc(0x14191e);st=hexc(0x4d5863);P=[Part('metal',sweep('arm',[(0,0,.42),(-1.2,0,.50),(-3.0,0,.55),(-6.0,0,.55)],[.085,.075,.065,.05],10),st),Part('metal',sweep('brace',[(0,0,-.25),(-.9,0,.46)],.035,6),st)]
    P.append(Part('metal',rbox('back',12,4,6,lambda x,y,z:(-5+x*1.12,.12+y*.03,z*.36),r=.22),k));P.append(Part('metal',rbox('case',12,5,6,lambda x,y,z:(-5+x*.90,-.02+y*.15,z*.25),r=.25),hexc(0x20272e)))
    for x in (-5.5,-5.0,-4.5):
        n=14;V=[];F=[]
        for i in range(n+1):
            a=-.35+(math.pi+.7)*i/n
            for y,r in ((-.16,.205),(-.42,.205)):V.append((x+r*math.cos(a),y,r*math.sin(a)))
        for i in range(n):F.append((2*i,2*i+2,2*i+3,2*i+1))
        o=obj('visor',V,F);
        if sum(f.normal.z*f.center.z for f in o.data.polygons)<0:o.data.flip_normals()
        P.append(Part('metal',o,k,keep=True));q=o.copy();q.data=o.data.copy();q.data.flip_normals();bpy.context.scene.collection.objects.link(q);P.append(Part('metal',q,hexc(0x0c0f12),keep=True))
    for x in (-4.75,-5.25):P.append(Part('metal',box('h',(x,.06,.46),(.05,.05,.30)),st))
    return P
def jetfan():
    P=[];s=hexc(0x8f979d);n=20;V=[];F=[]
    prof=[(-1.5,.36),(-1.42,.42),(1.42,.42),(1.5,.36),(1.5,.31),(-1.5,.31)]
    for y,r in prof:
        for i in range(n):V.append((r*math.cos(2*math.pi*i/n),y,r*math.sin(2*math.pi*i/n)))
    for j in range(len(prof)):
        for i in range(n):F.append((j*n+i,j*n+(i+1)%n,((j+1)%len(prof))*n+(i+1)%n,((j+1)%len(prof))*n+i))
    P.append(Part('metal',obj('f',V,F),s,angle=40))
    for y in (-1.38,1.38):P.append(Part('metal',prism('d',[(.32*math.cos(2*math.pi*i/14),.32*math.sin(2*math.pi*i/14)) for i in range(14)],'y',y-.01,y+.01),hexc(0x22262a),flat=True,keep=True))
    for y in (-.9,.9):P.append(Part('metal',box('h',(0,y,.62),(.08,.10,.46)),hexc(0x5d666d)))
    return P
from people import person
PROPS=dict(person=lambda:person('man'),person_w=lambda:person('woman'),person_s=lambda:person('student'),person_o=lambda:person('office'),busstop=busstop,guide=guide,scooter=scooter,cabinet=cabinet,railcar=railcar,railpier=railpier,cedar=lambda:tree('cedar'),cedar_old=lambda:tree('cedar_old'),tree_round=lambda:tree('round'),tree_tall=lambda:tree('tall'),shrub=shrub,lamp=lamp,bench=bench,planter=planter,signal_pole=signal_pole,signal_head=signal_head,jetfan=jetfan)
