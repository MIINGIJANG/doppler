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
            for y in np.linspace(a+.2,b-.2,5)[1:-1]:F.box(x+.36,x+.43,y-.025,y+.025,.42,h-.85,'rtd')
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
        P=[Part(g,m.out(g),c,flat=True,keep=False,ao=g not in('pane','neon')) for (g,c),m in s.m.items()]
        for name,y,z,x in s.lit:
            o=facing(text(name,.42,lambda u,v:(x,y-u,z+v),(1,1,1)),(-1,0,0));P.append(Part('sign',o,(1,1,1),flat=True,keep=True))
        for ch,size,x,y,z,e in s.blades:P.append(Part('sign',facing(text(ch,size,lambda u,v:(x-e*u,y,z+v),(1,1,1)),(0,e,0)),(1,1,1),flat=True,keep=True,occlude=False))
        for t,size,y,z,x,c in s.front:P.append(Part('neon',facing(text(t,size,lambda u,v:(x,y-u,z+v),(1,1,1)),(-1,0,0)),hexc(c),flat=True,keep=True,occlude=False,ao=False))
        return P

def retail():
    b=Building(3);b.shell(7.1);b.shop(3.7,[('카페',0x2f6b57),('서점',0x3a4a63)],canopy=(0x3f7a66,0xb35a45));b.grid(0,-SPAN/2,SPAN/2,3.7,7.1,5,1,.38,.75,.85,.28,mull=1);b.parapet(7.1,up=.55,color=0xe6e1d6);b.roof(7.1,2)
    G=b.g('trim',hexc(0x5b8a4e))
    for y in np.linspace(-6,6,7):G.box(.5,1.2,y-.6,y+.6,7.6,8.0+.15*math.sin(y*3))
    b.ends(7.1,3.4,3.7);b.blade('서점',SPAN/2-.5,3.9,0x2f7a68,.55);return b.parts(),7.6
def brick():
    H=3.9;n=4;h=H+3.15*n;b=Building(8);b.shell(h);b.shop(H,[('빵집',0x7b4a35),('꽃집',0x4c6b4f),('약국',0x2d6a78)],canopy=(0x8d4238,));b.grid(0,-SPAN/2,SPAN/2,H,h,6,n,.52,.62,.78,.30,mull=1,frame=hexc(0x2d343b))
    T=b.g('trim',hexc(0xe3d9c8))
    for f in range(n):
        z=H+3.15*f;T.box(-.10,.02,-SPAN/2,SPAN/2,z-.09,z+.09,'r')
        cw=SPAN/6
        for c in range(6):y=-SPAN/2+cw*(c+.5);T.box(-.12,.05,y-.78,y+.78,z+.68,z+.80,'r');T.box(-.07,.05,y-.80,y+.80,z+2.50,z+2.72,'r')
    b.parapet(h,up=.65,over=.32,color=0xe3d9c8)
    for y in np.linspace(-6.8,6.8,18):T.box(-.28,.0,y-.10,y+.10,h-.42,h-.05,'rt')
    b.ends(h,3.15,H,frame=0xe3d9c8);b.blade('한의원',-SPAN/2+.45,H+.7,0x8d2f3a);b.blade('학원',SPAN/2-.45,H+3.6,0x255e9c);b.roof(h);return b.parts(),h+.65
def fins():
    H=4.4;n=6;h=H+3.4*n;b=Building(11);b.shell(h);b.shop(H,[('은행',0x27517a),('편의점',0x4d7a3e)],frame=0x59636c);b.grid(0,-SPAN/2,SPAN/2,H,h,8,n,.10,.34,.46,.42,lit=.45,mull=0)
    T=b.g('trim',hexc(0xf0f1ee))
    for y in np.linspace(-SPAN/2+.12,SPAN/2-.12,17):T.box(-.46,.04,y-.075,y+.075,H-.05,h+.6,'r')
    for f in range(n+1):z=H+3.4*f;T.box(-.20,.02,-SPAN/2,SPAN/2,z-.12,z+.14,'r')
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
    H=3.7;n=6;h=H+2.95*n;b=Building(23);b.shell(h);b.shop(H,[('세탁소',0x5d6f86),('분식',0xb4553f),('문구점',0x47705f)],frame=0x3b444d);b.grid(0,-SPAN/2,SPAN/2,H,h,4,n,.55,.45,.20,.35,lit=.5,mull=2)
    T=b.g('trim',hexc(0xf3f1ec));R=b.g('rail',(1,1,1));K=b.g('trim',hexc(0x59646e))
    for f in range(n):
        z=H+2.95*f
        for q in ((-1,1) if f%2 else (-.35,.35)):
            y=q*SPAN*.25 if f%2 else q*SPAN*.875
            a,c=y-2.7,y+2.7;T.box(-1.25,.02,a,c,z-.02,z+.17,'r');R.quad((-1.20,a+.04,z+.20),(-1.20,a+.04,z+1.12),(-1.20,c-.04,z+1.12),(-1.20,c-.04,z+.20))
            K.box(-1.24,-1.16,a,c,z+1.12,z+1.19);
            for e in (a,c-.06):K.box(-1.22,0,e,e+.06,z+1.12,z+1.18,'r');R.quad((-1.2,e+.03,z+.2),(-1.2,e+.03,z+1.12),(0,e+.03,z+1.12),(0,e+.03,z+.2))
            if (f+int(y))%3==0:
                G=b.g('trim',hexc(0x5f9150))
                for yy in np.linspace(a+.5,c-.5,4):G.box(-1.08,-.72,yy-.38,yy+.38,z+.17,z+.62+.2*math.sin(yy*5))
    b.parapet(h,up=.8,color=0xf3f1ec);b.ends(h,2.95,H,frame=0xf3f1ec);b.blade('미용실',-SPAN/2+.45,H+.5,0xc2476f,.52);b.blade('문구',SPAN/2-.45,H+.4,0x2f8f6b,.52);b.roof(h);return b.parts(),h+.8
def terrace():
    H=4.1;b=Building(31);h=H+3.3*3;b.shell(H+3.3*2);b.shop(H,[('갤러리',0x37424d),('식당',0x8a5a3c)],frame=0x31393f);b.grid(0,-SPAN/2,SPAN/2,H,H+6.6,5,2,.30,.45,.55,.36,mull=1)
    W=b.g('trim',hexc(0x8b6f55))
    for y in np.arange(-SPAN/2+.12,SPAN/2,.36):W.box(-.10,.0,y-.05,y+.05,H+3.02,H+3.62,'r')
    y=SPAN/2;b.g('wall').box(2.6,DEPTH,-y,y,H+6.6,h,'ld');b.grid(2.6,-y,y,H+6.6,h,5,1,.14,.35,.12,.25,lit=.5);b.g('wall').box(-.05,.25,-y,y,H+6.55,H+7.35)
    G=b.g('trim',hexc(0x4f8347));G2=b.g('trim',hexc(0x79a15a))
    for i,yy in enumerate(np.linspace(-6.4,6.4,11)):(G if i%2 else G2).box(.30,1.0+.2*(i%3),yy-.62,yy+.62,H+6.6,H+7.55+.35*(i%3))
    b.g('trim',hexc(0xeceae4)).box(2.1,DEPTH,-y-.2,y+.2,h-.02,h+.28);b.ends(H+6.6,3.3,H,frame=0xeceae4);b.blade('공방',SPAN/2-.45,H+.6,0x9a6a2f,.58);b.roof(h,1);return b.parts(),h+.3
def arcade():
    """아치 창이 있는 벽돌 건물"""
    H=4.3;n=3;h=H+3.7*n;b=Building(41);b.shell(h);b.shop(H,[('책방',0x37475a),('찻집',0x5d7a4a)],frame=0x2a3037);W=b.g('wall');T=b.g('trim',hexc(0xe8e0d0));cols=5;cw=SPAN/cols
    for f in range(n):
        z=H+3.7*f
        for c in range(cols):
            m=-SPAN/2+cw*(c+.5);w=.78;lo=z+.72;sp=z+2.25;k=8;arc=[(m-w*math.cos(math.pi*i/k),sp+w*math.sin(math.pi*i/k)) for i in range(k+1)];a,e=m-cw/2,m+cw/2;q=z+3.7;d=.26
            W.quad((0,a,z),(0,a,lo),(0,e,lo),(0,e,z));W.quad((0,a,lo),(0,a,sp),(0,m-w,sp),(0,m-w,lo));W.quad((0,m+w,lo),(0,m+w,sp),(0,e,sp),(0,e,lo));W.quad((0,a,sp),(0,a,q),(0,m-w,q),(0,m-w,sp));W.quad((0,m+w,sp),(0,m+w,q),(0,e,q),(0,e,sp))
            for i in range(k):(y0,z0),(y1,z1)=arc[i],arc[i+1];W.quad((0,y0,z0),(0,y0,q),(0,y1,q),(0,y1,z1));T.quad((0,y0,z0),(0,y1,z1),(d,y1,z1),(d,y0,z0))
            T.quad((0,m-w,lo),(0,m-w,sp),(d,m-w,sp),(d,m-w,lo));T.quad((0,m+w,sp),(0,m+w,lo),(d,m+w,lo),(d,m+w,sp));T.box(-.12,d,m-w-.12,m+w+.12,lo-.14,lo,'r')
            t=.55+.45*b.r.random() if b.r.random()<.45 else .02;G=b.g('pane',(t,.5+.5*b.r.random(),0));G.quad((d,m-w,lo),(d,m-w,sp),(d,m+w,sp),(d,m+w,lo))
            for i in range(k//2):(y0,z0),(y1,z1),(y2,z2),(y3,z3)=arc[i],arc[i+1],arc[k-i-1],arc[k-i];G.quad((d,y0,z0),(d,y1,z1),(d,y2,z2),(d,y3,z3))
            F=b.g('trim',hexc(0x2d343b));F.box(d-.05,d,m-.03,m+.03,lo,sp+w,'rtd');F.box(d-.05,d,m-w,m+w,sp-.03,sp+.03,'r')
            # 아치 둘레 돌
            for i in range(k):
                (y0,z0),(y1,z1)=arc[i],arc[i+1];u=lambda y,zz,g:(m+(y-m)*g,sp+(zz-sp)*g);p=u(y0,z0,1.24);r_=u(y1,z1,1.24);T.quad((-.06,y0,z0),(-.06,*p),(-.06,*r_),(-.06,y1,z1));T.quad((-.06,*p),(0,*p),(0,*r_),(-.06,*r_))
        T.box(-.12,.02,-SPAN/2,SPAN/2,z-.12,z+.10,'r')
    b.parapet(h,up=.8,over=.30,color=0xe8e0d0);b.ends(h,3.7,H,frame=0xe8e0d0);b.blade('사진관',SPAN/2-.45,H+.8,0x46508f,.56);b.roof(h,2);return b.parts(),h+.8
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

def blob(c,r,seed,sub=2,sq=(1,1,1),amp=.16):
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1);rr=random.Random(seed);ph=[rr.uniform(0,6.28) for _ in range(6)]
    for v in bm.verts:
        p=v.co;k=1+amp*(math.sin(4.1*p.x+ph[0])*math.cos(3.7*p.y+ph[1])+.6*math.sin(7.3*p.z+5*p.x+ph[2])*math.cos(6.1*p.y+ph[3]))
        v.co=Vector((c[0]+p.x*r*k*sq[0],c[1]+p.y*r*k*sq[1],c[2]+p.z*r*k*sq[2]))
    me=bpy.data.meshes.new('b');bm.to_mesh(me);bm.free();me.shade_smooth();o=bpy.data.objects.new('b',me);bpy.context.scene.collection.objects.link(o);return o
def cards(centers,seed,size,n,tone,down=.0):
    """잎 다발 판. 색의 R, G가 텍스처 좌표이고 B가 밝기다. 법선은 수관 중심에서 바깥으로 향한다"""
    rr=random.Random(seed);P=[];N=[];C=[];I=[];g=(1+5**.5)/2;tot=sum(R.x*R.y+R.z*R.x for _,R in centers);lo=min(c.z-R.z for c,R in centers);hi=max(c.z+R.z for c,R in centers)
    mid=sum((c for c,_ in centers),Vector())/len(centers)
    for c,R in centers:
        m=max(4,round(n*(R.x*R.y+R.z*R.x)/tot))
        for i in range(m):
            z=1-2*(i+.5)/m;a=2*math.pi*i/g+rr.random()*.5;q=math.sqrt(1-z*z);d=Vector((q*math.cos(a),q*math.sin(a),z));p=c+Vector((d.x*R.x,d.y*R.y,d.z*R.z))*(.74+.30*rr.random()**1.5+(.16 if rr.random()<.12 else 0))
            # 다른 덩어리 속에 묻힌 잎은 버린다
            if any(((p-e)[0]/S.x)**2+((p-e)[1]/S.y)**2+((p-e)[2]/S.z)**2<.45 for e,S in centers if e!=c):continue
            f=(d+Vector((rr.uniform(-.7,.7),rr.uniform(-.7,.7),rr.uniform(-.5,.7)))).normalized();u=f.cross(Vector((0,0,1)));u=u.normalized() if u.length>.05 else Vector((1,0,0));v=u.cross(f);w=rr.uniform(0,6.28);u,v=u*math.cos(w)+v*math.sin(w),v*math.cos(w)-u*math.sin(w)
            s=size*rr.uniform(.78,1.2);out=((p-mid).normalized()*.55+d*.6+Vector((0,0,.25))).normalized()
            h=(p.z-lo)/(hi-lo);b=min(1,max(.12,.34+.48*h+.16*d.z+rr.uniform(-.09,.09)));k=len(P)
            for x,y in ((-1,-1),(1,-1),(1,1),(-1,1)):P.append(tuple(p+u*x*s+v*y*s));N.append(tuple((out+(u*x+v*y)*.32).normalized()));C.append(((x+1)/2,(y+1)/2,b))
            I+=[(k,k+1,k+2),(k,k+2,k+3)]
    return (np.array(P,'f4'),np.array(N,'f4'),np.array(C,'f4'),np.array(I,'u4'))
def crown(kind):
    rr=random.Random(4 if kind=='round' else 9);V=Vector
    if kind=='round':return [(V((0,0,4.55)),V((1.25,1.25,1.15))),(V((.95,.25,4.05)),V((.95,.95,.80))),(V((-.85,.55,4.15)),V((.98,.92,.82))),(V((-.25,-.95,4.0)),V((1.0,.90,.80))),(V((.25,.90,3.80)),V((.85,.85,.66))),(V((.62,-.62,4.75)),V((.80,.80,.72)))]
    return [(V((0,0,3.25)),V((.88,.88,.85))),(V((.22,.12,4.15)),V((.96,.92,.90))),(V((-.20,-.16,4.95)),V((.86,.88,.90))),(V((.08,.05,5.75)),V((.62,.62,.82))),(V((-.42,.35,3.85)),V((.66,.66,.72))),(V((.35,-.42,3.55)),V((.62,.62,.66)))]
def tree(kind):
    P=[];bark=hexc(0x7a6552);tr=1.0 if kind=='round' else .85;K=crown(kind);deep=hexc(0x2c4a24 if kind=='round' else 0x284629)
    P.append(Part('bark',sweep('t',[(0,0,-.05),(.03,.02,.9),(.0,.05,1.9),(.05,0,2.9),(0,0,3.8)],[.17*tr,.12*tr,.10*tr,.08*tr,.04],8),bark))
    for i,(c,R) in enumerate(K[1:]):
        z=1.9+.16*i;P.append(Part('bark',sweep('br',[(0,0,z),tuple(Vector((c.x*.35,c.y*.35,(z+c.z)/2-.1))),tuple(c)],[.06,.045,.02],5),bark))
    # 안쪽을 채우는 어두운 수관
    for i,(c,R) in enumerate(K):P.append(Part('core',blob(c,1.0,i+5,2 if i==0 else 1,tuple(R*.74),.16),lambda p,n:tuple(a*(.55+.55*max(0,min(1,(p.z-2.9)/2.8))) for a in deep),angle=180))
    return P
LEAVES=dict(tree_round=lambda:cards(crown('round'),3,.34,430,None),tree_tall=lambda:cards(crown('tall'),5,.31,400,None),
 shrub=lambda:cards([(Vector((0,-.95,.42)),Vector((.50,.50,.38))),(Vector((.04,-.22,.46)),Vector((.54,.54,.42))),(Vector((-.02,.48,.43)),Vector((.50,.52,.39))),(Vector((.02,1.06,.38)),Vector((.44,.44,.34)))],8,.20,130,None))
def shrub():
    P=[];deep=hexc(0x2c4d26)
    for i,(x,y,r) in enumerate([(0,-.95,.46),(.04,-.22,.50),(-.02,.48,.46),(.02,1.06,.41)]):P.append(Part('core',blob((x,y,.38),r,i+31,1,(1.0,1.0,.74),.10),lambda p,n:tuple(a*(.6+.6*max(0,min(1,p.z/.8))) for a in deep),angle=180))
    return P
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
    P.append(Part('metal',box('soil',(0,0,.13),(1.8,5.34,.16)),hexc(0x4d6a35),flat=True,ao=False))
    return P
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
PROPS=dict(tree_round=lambda:tree('round'),tree_tall=lambda:tree('tall'),shrub=shrub,lamp=lamp,bench=bench,planter=planter,signal_pole=signal_pole,signal_head=signal_head,jetfan=jetfan)
