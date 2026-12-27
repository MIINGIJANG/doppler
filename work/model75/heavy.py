"""구급차, 소방차, 순찰차, 트럭, 버스. 실제 제조사나 기관 표식은 쓰지 않는다."""
from kit import *
from cars import car,DARK,TRIM,SILVER,PLATE,PILLAR,ribbon,openloop
import os
RED=hexc(0xd2202f);LIME=hexc(0xc9e24a);WHITE=(1,1,1);NAVY=hexc(0x1d4fb4);AMBER=hexc(0xf0a63a)
FONT=os.environ.get('DOPPLER_FONT','/root/.fonts/Pretendard-ExtraBold.otf')

def text(s,size,place,color,group='detail',fine=False):
    """place(u,v)->(x,y,z). 가운데 정렬한 글자를 면에 붙인다"""
    f=bpy.data.fonts.load(FONT,check_existing=True);c=bpy.data.curves.new('t','FONT');c.body=s;c.font=f;c.size=size;c.align_x='CENTER';c.align_y='CENTER';c.resolution_u=2
    o=bpy.data.objects.new('t',c);bpy.context.scene.collection.objects.link(o);dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o)
    # 굽은 면에 붙여도 글자가 면 속으로 파묻히지 않게 긴 변을 잘게 나눈다
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.triangulate(bm,faces=bm.faces)
    if fine:
        for _ in range(4):
            E=[e for e in bm.edges if e.calc_length()>size*.30]
            if not E:break
            bmesh.ops.subdivide_edges(bm,edges=E,cuts=1);bmesh.ops.triangulate(bm,faces=bm.faces)
    bm.to_mesh(me);bm.free()
    for v in me.vertices:v.co=Vector(place(v.co.x,v.co.y))
    q=bpy.data.objects.new('txt',me);bpy.context.scene.collection.objects.link(q);return q
def facing(o,d):
    if sum(f.normal.dot(Vector(d))*f.area for f in o.data.polygons)<0:o.data.flip_normals()
    return o
def rear_text(s,size,y,z,color,x=0):return Part('detail',facing(text(s,size,lambda u,v:(x+u,y,z+v),color),(0,-1,0)),color,flat=True,keep=True,occlude=False,ao=False)
def side_text(s,size,q,body,y,z,color):
    """옆면 곡면에 쏘아 붙인 글자"""
    body.data.calc_loop_triangles();t=BVHTree.FromPolygons([v.co.copy() for v in body.data.vertices],[tuple(k.vertices) for k in body.data.loop_triangles])
    def at(u,v):
        h=t.ray_cast(Vector((q*4,y+q*u,z+v)),Vector((-q,0,0)));return (h[0].x+q*.014 if h[0] else q*1.2,y+q*u,z+v)
    o=text(s,size,at,color,fine=True);return Part('detail',facing(o,(q,0,0)),color,flat=True,keep=True,occlude=False,ao=False)

def hood_text(s,size,body,y,color):
    """앞에서 바로 읽히도록 보닛에 내려 붙인 글자"""
    body.data.calc_loop_triangles();t=BVHTree.FromPolygons([v.co.copy() for v in body.data.vertices],[tuple(k.vertices) for k in body.data.loop_triangles])
    def at(u,v):
        h=t.ray_cast(Vector((-u,y-v*1.5,5)),Vector((0,0,-1)));return (-u,y-v*1.5,(h[0].z if h[0] else 1.2)+.016)
    return Part('detail',facing(text(s,size,at,color,fine=True),(0,0,1)),color,flat=True,keep=True,occlude=False,ao=False)
def slab(name,n,y0,y1,z0,z1,w,r=.10,top=None,front=0,back=0,lean=.0,plan=0,rake=0,sill=1.45,nose=0):
    """앞뒤가 다르게 기운 둥근 상자. top은 (y,z) 곡선"""
    yc,yl=(y0+y1)/2,(y1-y0)/2;h=(z1-z0)/2
    def warp(x,y,z):
        v=(z+h)/(2*h);Y=yc+y;t=curve(top,Y) if top else z1;Z=z0+(t-z0)*v;e=np.clip(y/yl,-1,1)
        X=x*(1-lean*ss(.45,1,(Z-z0)/(z1-z0)))*(1-plan*ss(.72,1,e))
        Y=Y-front*ss(.6,1,e)*(np.abs(x)/w)**2.2+back*ss(.6,1,-e)*(np.abs(x)/w)**2.6-rake*ss(.55,1,e)*np.clip((Z-sill)/(z1-sill),0,1)-nose*ss(.7,1,e)*np.clip((.95-Z)/.6,0,1)**1.5
        return X,Y,Z
    SHELLS.append(lambda k:rbox(name,*[max(4,round(2*v/k)) for v in (w,yl,h)],warp,r=r,half=(w,yl,h)))
    return rbox(name,*n,warp,r=r,half=(w,yl,h))
SHELLS=[]
def pr(ax,pts,lo,hi,r=0):return prism('c',roundpoly(pts,r) if r else pts,ax,lo,hi)
def rect(a,b,c,d):return [(a,c),(b,c),(b,d),(a,d)]
def door(pts,r=.08,sides=(-1,1),g=.0058):
    """닫힌 문 윤곽. 폭이 고른 틈으로 자른다"""
    P=openloop(roundpoly(pts,r,6));return [ribbon(P,g,q*.62,q*1.6) for q in sides]
def archedge(y,R,z0,z1,front=True,extra=.06+.05,n=8):
    """휠아치를 따라 도는 문 아래 모서리. z0에서 z1까지"""
    r=R+extra;a=[math.asin(min(1,(z-R-.01)/r)) for z in (z0,z1)];q=1 if front else -1
    return [(y-q*r*math.cos(t),R+.01+r*math.sin(t)) for t in np.linspace(a[0],a[1],n)]
class Skin:
    """겉면을 차례로 도려내며 재질을 나눈다. 안쪽 심이 유리나 어두운 틈으로 보인다"""
    def room(s,y0,y1,z0,z1,d=.07):
        """안을 비운다. 유리 너머로 실내가 보이게 된다"""
        keep=pr('y',rect(-9,9,z0,z1),y0,y1);s.hole=[boolean(shrink(s.src,d),[keep],'INTERSECT')];s.wide=[boolean(shrink(s.src,d-.012),[pr('y',rect(-9,9,z0-.012,z1+.012),y0-.012,y1+.012)],'INTERSECT')]
        s.core=boolean(s.core,s.hole)
    def __init__(s,body,arches=(),gap=.016,wheels=()):s.hole=None;s.wheels=wheels;s.src=body;s.skin=boolean(body,arches) if arches else body;s.core=boolean(shrink(body,gap),arches) if arches else shrink(body,gap);s.parts=[]
    def pocket(s,group,cut,color=WHITE):
        cut=cut if isinstance(cut,list) else [cut];s.skin=boolean(s.skin,cut)
        for c in cut:s.parts.append(Part(group,boolean(s.core,[c],'INTERSECT'),color,src=s.src,deg=.7,ao=color!=hexc(0xaeb7bf),occlude=not(s.hole and group=='glass')));
        s.core=boolean(s.core,cut)
    def seam(s,cuts):s.skin=boolean(s.skin,cuts)
    def band(s,cut,color,group='detail'):
        s.parts.append(Part(group,boolean(s.skin,[cut],'INTERSECT'),color,src=s.src,deg=.7,angle=30));s.skin=boolean(s.skin,[cut])
    def done(s,group='paint',color=WHITE,core=DARK):
        def coat(p,n):
            for y,r in s.wheels:
                v=Vector((0,p.y-y,p.z-r-.01))
                if v.length<r+.085 and n.dot(v)<-.25*v.length:return (.02,.022,.026)
            return color
        if s.hole:s.skin=boolean(s.skin,s.wide)
        s.parts.append(Part(group,s.skin,coat,src=s.src,deg=.7,angle=30));
        # 안쪽 벽은 밝은 내장재, 겉에서 보이는 틈은 검은색
        inner=lambda p,n:hexc(0xb9bcbc) if s.hole and s.near(p) else core
        s.parts.append(Part('detail',s.core,inner if s.hole else core,src=None if s.hole else s.src,deg=.7,angle=30));return s.parts
    def near(s,p):
        if not hasattr(s,'tree'):o=s.hole[0].data;o.calc_loop_triangles();s.tree=BVHTree.FromPolygons([v.co.copy() for v in o.vertices],[tuple(k.vertices) for k in o.loop_triangles])
        return s.tree.find_nearest(p)[3]<.004
def arches(axles,R,W,inner=.62,extra=.06):return [cyl('a',(y,R+.01),R+extra,q*inner,q*(W+.4),28) for y in axles for q in (-1,1)]
def liners(axles,R,W,inner=.63,extra=.042):
    out=[]
    for y in axles:
        for q in (-1,1):
            k=18;V=[];F=[]
            for i in range(k+1):
                a=.05+(math.pi-.1)*i/k
                for x in (inner,W-.05):V.append((q*x,y+(R+extra)*math.cos(a),R+.01+(R+extra)*math.sin(a)))
            for i in range(k):F.append((2*i,2*i+1,2*i+3,2*i+2))
            o=obj('l',V,F);
            if sum(f.normal.z*(f.center.z-R) for f in o.data.polygons)>0:o.data.flip_normals()
            out.append(Part('detail',o,hexc(0x0c0f13),keep=True))
    return out
def mirrors(x,y,z,s=1.0):
    out=[]
    for q in (-1,1):
        out.append(Part('detail',rbox('m',5,4,6,lambda a,b,c:(q*(x+a*.075*s),y+b*.07*s,z+c*.16*s),r=.5),TRIM));out.append(Part('detail',box('a',(q*(x-.12*s),y+.01,z-.10*s),(.18*s,.035,.03)),DARK))
    return out
def chevrons(sk,x0,x1,z0,z1,y0,y1,colors,n=9,rise=.32,axis='y'):
    """뒤에서 잘 보이는 빗금. 가운데에서 바깥 아래로 흐른다"""
    d=(x1-x0)/n
    base=sk.skin
    for i in range(-4,n+4):
        a=x0+i*d;c=colors[i%2]
        pts=[(a,z0),(a+d,z0),(a+d+rise,z1),(a+rise,z1)]
        # 칸을 사각 영역으로 자른다
        P=[p for p in clip(pts,x0,x1)]
        if len(P)<3:continue
        sk.band(prism('c',P,axis,y0,y1),c)
def clip(p,a,b):
    for s,lim in ((1,a),(-1,b)):
        out=[]
        for i in range(len(p)):
            u,v=p[i-1],p[i];iu,iv=s*(u[0]-lim)>=0,s*(v[0]-lim)>=0
            if iu!=iv:t=(lim-u[0])/(v[0]-u[0]);out.append((lim,u[1]+t*(v[1]-u[1])))
            if iv:out.append(v)
        p=out
        if not p:return p
    q=[]
    for v in p:
        if not q or abs(v[0]-q[-1][0])+abs(v[1]-q[-1][1])>1e-6:q.append(v)
    if len(q)>1 and abs(q[0][0]-q[-1][0])+abs(q[0][1]-q[-1][1])<1e-6:q.pop()
    return q
def grille(y,z0,z1,w,n,out,color=TRIM):
    for i in range(n):out.append(Part('detail',box('g',(0,y,z0+(z1-z0)*(i+.5)/n),(w,.03,(z1-z0)/n*.45)),color,flat=True))

CLOTH=hexc(0x3c4654);GREY=hexc(0xc9cdcf);STEEL=hexc(0x9aa3aa)
def seat_(P,x,y,z,w=.24,h=.66,c=CLOTH,head=True):
    add=lambda o,col=c:P.append(Part('cabin',o,col))
    add(rbox('c',4,4,2,lambda a,b,k:(x+a*w,y+b*.23,z+k*.06),r=.35,edge=1));add(rbox('b',4,2,4,lambda a,b,k:(x+a*w*(1-.12*(k+1)/2),y-.24+b*.05-.07*(k+1)/2,z+.05+h*(k+1)/2),r=.35,edge=1))
    if head:add(rbox('r',3,2,2,lambda a,b,k:(x+a*.12,y-.33+b*.04,z+h+.17+k*.075),r=.45,edge=1))
def dash_(P,y,z,w,wheel=-.42):
    P.append(Part('cabin',rbox('dash',8,4,3,lambda a,b,k:(a*w,y+b*.20-.06*a*a,z-.12+k*.13),r=.3,edge=1),hexc(0x23282e)));P.append(Part('cabin',box('sc',(.12,y-.215,z-.03),(.34,.02,.17)),hexc(0x1d3a5c),flat=True))
    c=Vector((wheel,y-.36,z-.02));u=Vector((1,0,0));v=Vector((0,-.55,.83)).normalized()
    P.append(Part('cabin',sweep('w',[tuple(c+(u*math.cos(q)+v*math.sin(q))*.21) for q in np.linspace(0,2*math.pi,14,endpoint=False)],.017,5,closed=True),hexc(0x1b1f24)));P.append(Part('cabin',sweep('sp',[tuple(c-u*.2),tuple(c),tuple(c+u*.2)],.022,5),hexc(0x1b1f24)))
def trimline(q,W,y0,y1,z,s=.03,c=None,x=.004):return Part('detail',box('t',(q*(W+x),(y0+y1)/2,z),(.022,y1-y0,s)),c or TRIM,flat=True)
def flare(ax,R,W,extra=.085):
    """바퀴 둘레 검은 몰딩"""
    out=[]
    for y in ax:
        for q in (-1,1):out.append(Part('detail',sweep('fl',[(q*(W-.004),y+(R+extra)*math.cos(a),R+.01+(R+extra)*math.sin(a)) for a in np.linspace(-.12,math.pi+.12,15)],.024,5),TRIM))
    return out
def cells(P,y,z,x0,x1,n,h=.085,d=.17):
    """경광등 안의 칸막이와 양 끝 마개"""
    for i in range(n+1):
        x=x0+(x1-x0)*i/n;w=.03 if 0<i<n else .055;P.append(Part('detail',box('cell',(x,y-.05*(x/ max(abs(x0),abs(x1)))**2,z),(w,d*2+.012,h*2+.010)),DARK if 0<i<n else SILVER,flat=True))

def wipers(b,L):
    b.data.calc_loop_triangles();t=BVHTree.FromPolygons([v.co.copy() for v in b.data.vertices],[tuple(k.vertices) for k in b.data.loop_triangles]);P=[]
    for (x0,y0),(x1,y1) in L:
        pts=[]
        for k in np.linspace(0,1,9):
            x,y=x0+(x1-x0)*k,y0+(y1-y0)*k;h=t.ray_cast(Vector((x,y,5)),Vector((0,0,-1)))[0]
            if h:pts.append((x,y+.012,h.z+.022))
        P.append(Part('detail',sweep('wp',pts,.011,5),DARK))
    return P

def ambulance():
    W=1.02;ax=(2.0,-1.55);R=.39;F=2.86;B=-2.86
    top=[(-2.9,2.56),(-2.4,2.62),(.7,2.64),(1.05,2.58),(1.40,2.30),(1.78,1.86),(2.14,1.42),(2.30,1.27),(2.55,1.18),(2.9,1.02)]
    b=slab('amb',(16,44,17),B,F,.30,2.62,W,r=.19,top=top,front=.26,back=.03,lean=.085,plan=.07)
    sk=Skin(b,arches(ax,R,W),wheels=[(y,R) for y in ax]);sk.room(-2.72,1.98,.86,2.56)
    sk.pocket('glass',pr('z',[(.90*k,2.13-.12*k*k) for k in np.linspace(1,-1,13)]+[(.79*k,1.40+.02*k*k) for k in np.linspace(-1,1,13)],1.30,3))
    for q in (-1,1):
        sk.pocket('glass',pr('x',[(1.99,1.35),(1.90,1.50),(1.40,2.09),(.90,2.09),(.90,1.35)],q*.7,q*1.4,.055))
        sk.pocket('glass',pr('x',rect(-1.45,-.35,1.62,2.08),q*.8,q*1.4,.07))
        sk.pocket('glass',pr('y',rect(*sorted((q*.10,q*.80)),1.52,2.10),B-.3,B+.25,.06))
        sk.pocket('ruby',pr('y',rect(*sorted((q*.905,q*1.3)),.92,1.42),B-.3,B+.16))
        sk.pocket('detail',pr('y',[(q*x,z) for x,z in [(.66,.80),(1.3,.80),(1.3,1.06),(.86,1.05),(.60,.95)]],F-.55,F+.4),hexc(0x0b0e12))
    sk.pocket('detail',pr('y',[(-.54,.66),(.54,.66),(.57,.90),(-.57,.90)],F-.4,F+.4,.03),DARK)
    sk.pocket('detail',pr('y',rect(-.50,.50,.34,.52),F-.4,F+.4,.04),DARK)
    for q in (-1,1):sk.pocket('head',pr('y',rect(*sorted((q*.62,q*.82)),.50,.58),F-.5,F+.4,.02))
    # 이음선
    g=.007;S=[]
    S+=door([(.82,.50),*archedge(2.0,R,.50,.88),(2.09,1.02),(2.11,1.24),(1.97,1.53),(1.445,2.17),(.82,2.17)],.05)
    S+=door([(-.34,.50),(.74,.50),(.74,2.25),(-.34,2.25)],.10,(1,))
    S+=[pr('y',rect(-g,g,.52,2.32),B-.3,B+.25),pr('y',rect(-.88,.88,2.32-g,2.32+g),B-.3,B+.25)]
    for q in (-1,1):S.append(pr('y',rect(q*.88-g,q*.88+g,.52,2.32),B-.3,B+.25))
    sk.seam(S)
    # 보닛 틈과 앞 범퍼 위의 붉은 띠
    sk.seam([pr('z',[(q*.80-g,2.02),(q*.80+g,2.02),(q*.70+g,2.62),(q*.70-g,2.62)],1.0,2.0) for q in (-1,1)]+[pr('z',rect(-.70,.70,2.615,2.63),.9,2.0)])
    sk.band(pr('y',rect(-1.3,1.3,.595,.645),2.0,F+.4),RED)
    # 뒷문 빗금과 옆면 형광 띠
    chevrons(sk,-.875,-.012,.56,1.40,B-.3,B+.22,(RED,LIME),n=4,rise=.42)
    chevrons(sk,.012,.875,.56,1.40,B-.3,B+.22,(LIME,RED),n=4,rise=-.42)
    for q in (-1,1):
        n=13;y0,y1=-2.80,2.62
        for i in range(n):
            a=y0+(y1-y0)*i/n;c=y0+(y1-y0)*(i+1)/n
            sk.band(pr('x',rect(a,c,1.02,1.20),q*.8,q*1.4),RED if i%2 else LIME)
        sk.band(pr('x',rect(y0,y1,1.225,1.262),q*.8,q*1.4),RED)
    sk.band(pr('z',rect(-.80,.80,2.30,2.78),1.0,1.4),RED) if False else None
    for box_ in (pr('y',rect(-1.3,1.3,0,.46),F-.8,F+.4),pr('y',rect(-1.3,1.3,0,.52),B-.4,B+.5),pr('x',rect(-2.4,2.2,0,.44),-1.4,1.4)):sk.band(box_,TRIM)
    P=sk.done()
    P+=liners(ax,R,W)+mirrors(1.20,1.72,1.52)
    P.append(hood_text('구급차',.21,b,2.40,hexc(0xa00716)))
    # 운전석과 환자실
    for q in (-1,1):seat_(P,q*.48,.78,1.02)
    dash_(P,1.62,1.36,.86,-.48)
    P.append(Part('cabin',box('wall',(0,.26,1.70),(1.86,.05,1.66)),GREY,flat=True));P.append(Part('cabin',box('win',(0,.291,1.95),(.70,.01,.42)),hexc(0x31404c),flat=True))
    P.append(Part('cabin',box('cab',(.72,-1.35,1.38),(.42,2.6,1.0)),GREY,flat=True));P.append(Part('cabin',box('cab2',(.78,-1.35,2.24),(.30,2.6,.36)),hexc(0xe3e5e4),flat=True))
    for y in np.arange(-2.4,-.2,.55):P.append(Part('cabin',box('gap',(.505,y,1.38),(.008,.02,.92)),hexc(0x6d767c),flat=True))
    P.append(Part('cabin',box('bed',(-.12,-1.55,1.28),(.56,1.86,.12)),hexc(0xe67a22),flat=True));P.append(Part('cabin',box('bedf',(-.12,-1.55,1.12),(.50,1.7,.05)),STEEL,flat=True));P.append(Part('cabin',rbox('pil',4,3,2,lambda x,y,z:(-.12+x*.22,-.86+y*.15,1.38+z*.05),r=.4,edge=1),hexc(0xf0f1ef)))
    P.append(Part('cabin',box('bn',(-.74,-1.5,1.10),(.32,1.7,.44)),hexc(0x2f5f86),flat=True))
    for x in (-.35,.35):P.append(Part('head',box('lt',(x,-1.35,2.545),(.10,2.2,.012)),(1,1,1),flat=True,occlude=False))
    # 바깥 세부: 문 레일, 경첩, 손잡이, 물받이, 옆등, 흙받이
    P+=flare(ax,R,W)
    for q in (-1,1):
        P.append(trimline(q,W,-2.30,-.40,1.335,.028,hexc(0x8b949b)));P.append(trimline(q,W-.075,-2.7,.9,2.535,.022,hexc(0xc4cacd)));P.append(trimline(q,W,-1.0,1.42,.545,.05,TRIM))
        for y in (-2.45,-1.35,-.25):P.append(Part('detail',box('side',(q*(W-.052),y,2.44),(.03,.20,.07)),DARK,flat=True));P.append(Part('beacon',box('sl',(q*(W-.035),y,2.44),(.02,.165,.045)),(1,1,1),flat=True))
        for y in (1.30,-2.70):P.append(Part('detail',box('mk',(q*(W+.004),y,.92),(.014,.09,.035)),AMBER,flat=True))
        for z in (.72,1.44,2.02):P.append(Part('detail',box('hinge',(q*.905,B-.012,z),(.06,.035,.12)),hexc(0xd9dcdd)))
        P.append(Part('detail',box('flap',(q*.86,-2.04,.36),(.26,.02,.30)),DARK,flat=True));P.append(Part('detail',box('rl',(q*.30,B-.022,2.02),(.02,.02,.5)),STEEL,flat=True))
    cells(P,.72,2.757,-.70,.70,6,.076,.150)
    # 와이퍼 두 개
    P+=wipers(b,[((.62,2.10),(.02,1.90)),((-.10,2.12),(-.70,1.90))])
    fy=lambda x:F-.24*(abs(x)/W)**2.2
    for z,w in ((.70,.52),(.75,.53),(.80,.54),(.85,.55)):P.append(Part('detail',sweep('sl',[(x,fy(x)-.010,z) for x in np.linspace(-w,w,9)],.010,5),hexc(0x4b545c)))
    P.append(Part('detail',sweep('gf',[(x,fy(x)+.002,z) for x,z in [(-.57,.915),(-.2,.915),(.2,.915),(.57,.915)]],.013,6),SILVER))
    # 전조등 안쪽: 검은 바탕과 둥근 등
    for q in (-1,1):
        for x,rr in ((.70,.054),(.815,.048)):
            yy=fy(x)-.030;ring=[(q*x+rr*math.cos(2*math.pi*i/18),.90+rr*math.sin(2*math.pi*i/18)) for i in range(18)];rg2=[(q*x+(rr+.014)*math.cos(2*math.pi*i/18),.90+(rr+.014)*math.sin(2*math.pi*i/18)) for i in range(18)]
            P.append(Part('detail',prism('lb',rg2,'y',yy-.08,yy+.024),hexc(0x9aa3aa),angle=40));P.append(Part('head',prism('ln',ring,'y',yy-.08,yy+.030),WHITE,flat=True))
    
    for q in (-1,1):P.append(Part('beacon',rbox('gl',6,3,3,lambda x,y,z:(q*.36+x*.12,F-.03+y*.035-.02*x*q,.965+z*.030),r=.4)))
    for q,y in ((-1,.95),(1,.95),(1,-.22)):P.append(Part('detail',box('hd',(q*(W+.012),y+.02,1.29 if y>0 else 1.36),(.03,.17,.035)),DARK))
    P.append(Part('detail',box('step',(0,B-.06,.42),(1.7,.20,.07)),TRIM));
    P+=[rear_text('구급차',.255,B-.012,2.20,RED)]
    for q in (-1,1):
        P.append(side_text('구급차',.40,q,b,.26,1.56,RED))
        P.append(Part('detail',box('hd',(q*.12,B-.02,1.46),(.035,.03,.13)),DARK))
        P.append(Part('beacon',rbox('bc',6,4,4,lambda x,y,z:(q*.80+x*.16,B+.12+y*.07,2.66+z*.07),r=.45)))
        P.append(Part('detail',box('bb',(q*.80,B+.12,2.60),(.36,.17,.06)),DARK))
    # 지붕 앞 경광등과 공조기
    P.append(Part('detail',rbox('base',12,4,3,lambda x,y,z:(x*.72,.72+y*.17-.05*x*x,2.665+z*.03),r=.35),DARK))
    P.append(Part('beacon',rbox('bar',16,4,4,lambda x,y,z:(x*.70,.72+y*.145-.05*x*x,2.755+z*.072),r=.45)))
    P.append(Part('detail',rbox('ac',8,8,3,lambda x,y,z:(x*.48,-1.15+y*.62,2.68+z*.075),r=.3),hexc(0xd6dbe0)))
    return P,dict(front=ax[0],rear=ax[1],R=R,W=W,beacon=2.76,by=.72)

def firetruck():
    W=1.20;R=.50;ax=(2.35,-1.75);F=3.75;B=-3.75;CAB=1.35
    c=slab('cab',(16,18,18),CAB,F,.42,2.92,W,r=.14,top=[(CAB,2.90),(3.05,2.89),(3.45,2.80),(3.75,2.66)],front=.16,lean=.045,plan=.04,rake=.30,sill=1.42,nose=.10)
    sk=Skin(c,arches((ax[0],),R,W,.7,.075),wheels=[(ax[0],R)]);sk.room(CAB+.08,F-.16,1.39,2.78)
    sk.pocket('glass',pr('y',[(-1.02,1.48),(1.02,1.48),(.94,2.48),(-.94,2.48)],F-.5,F+.5,.08))
    for q in (-1,1):
        sk.pocket('glass',pr('x',[(2.56,1.56),(3.40,1.56),(3.40,1.78),(3.26,2.44),(2.56,2.44)],q*.8,q*1.6,.06));sk.pocket('glass',pr('x',rect(1.56,2.32,1.56,2.44),q*.8,q*1.6,.06))
        sk.pocket('detail',pr('y',rect(*sorted((q*.70,q*1.4)),.90,1.17),F-.45,F+.4,.05),hexc(0x0b0e12))
    sk.pocket('detail',pr('y',rect(-.60,.60,.86,1.34),F-.08,F+.4,.05),hexc(0x090b0e))
    g=.008;S=[]
    S+=door([(2.47,1.13),(3.49,1.13),(3.49,1.80),(3.33,2.53),(2.47,2.53)],.07)+door([(1.47,1.13),(2.41,1.13),(2.41,2.53),(1.47,2.53)],.07)
    S+=[pr('y',rect(-1.12,1.12,1.405-g,1.405+g),F-.5,F+.4)]+[pr('y',rect(q*.655-g,q*.655+g,.84,1.40),F-.5,F+.4) for q in (-1,1)]+[pr('x',rect(CAB+.02,F-.1,2.66-g,2.66+g),q*.9,q*1.6) for q in (-1,1)]
    sk.seam(S)
    sk.band(pr('x',rect(-9,9,1.24,1.40),-2,2),WHITE);sk.band(pr('x',rect(-9,9,1.18,1.225),-2,2),LIME)
    sk.band(pr('z',rect(-2,2,CAB-1,F+1),.0,.70),hexc(0xd4d9de))
    P=sk.done('paint')
    b=slab('body',(14,22,15),B,CAB-.08,.55,2.95,W,r=.05)
    sk=Skin(b,arches((ax[1],),R,W,.7,.075),wheels=[(ax[1],R)])
    for q in (-1,1):
        for y0,y1 in ((-3.55,-2.50),(-1.02,-.02),(.10,1.08)):sk.pocket('detail',pr('x',rect(y0,y1,.86 if y0<-2 or y0>-1.5 else .86,2.30),q*.9,q*1.6,.02),hexc(0xaeb7bf))
        sk.pocket('detail',pr('x',rect(-2.38,-1.14,1.30,2.30),q*.9,q*1.6,.02),hexc(0xaeb7bf))
        sk.pocket('ruby',pr('y',rect(*sorted((q*.98,q*1.13)),.95,1.45),B-.3,B+.2,.02))
    sk.pocket('detail',pr('y',rect(-.62,.62,1.02,2.25),B-.3,B+.2,.02),hexc(0xaeb7bf))
    for q in (-1,1):chevrons(sk,*sorted((q*.64,q*.965)),.72,2.5,B-.3,B+.2,(RED,LIME),n=2,rise=q*-.35)
    sk.seam([pr('x',rect(y-.008,y+.008,.60,2.40),q*(W-.05),q*1.6) for q in (-1,1) for y in (-3.62,-2.44,-1.08,.04,1.14)]+[pr('x',rect(-3.66,1.18,2.36,2.376),q*(W-.05),q*1.6) for q in (-1,1)])
    sk.band(pr('x',rect(-9,9,2.42,2.58),-2,2),WHITE);sk.band(pr('x',rect(-9,9,.0,.80),-2,2),hexc(0x9ba2a7))
    P+=sk.done('paint')
    for q in (-1,1):
        for y in (2.64,1.64):P.append(Part('detail',box('hd',(q*(W+.012),y,1.47),(.03,.18,.04)),DARK))
        P.append(Part('detail',box('foot',(q*(W-.10),3.12,.62),(.22,.62,.05)),TRIM))
    # 셔터 골
    for q in (-1,1):
        for y0,y1,z0 in ((-3.55,-2.50,.86),(-1.02,-.02,.86),(.10,1.08,.86),(-2.38,-1.14,1.30)):
            for z in np.arange(z0+.09,2.28,.115):P.append(Part('detail',box('s',(q*(W-.012),(y0+y1)/2,z),(.012,y1-y0-.05,.03)),hexc(0x7d868f),flat=True))
    for z in np.arange(1.12,2.2,.115):P.append(Part('detail',box('s',(0,B+.012,z),(1.18,.012,.03)),hexc(0x7d868f),flat=True))
    P+=liners(ax,R,W,.72,.058)+mirrors(1.38,3.30,2.0,1.3)+flare(ax,R,W,.095)
    for q in (-1,1):seat_(P,q*.62,2.70,1.36,.26)
    for x in (-.80,-.27,.27,.80):seat_(P,x,1.78,1.36,.23,.62,hexc(0x30363d))
    dash_(P,3.38,1.62,1.02,-.62)
    for q in (-1,1):
        P.append(Part('detail',sweep('grab',[(q*(W+.035),2.40,1.15),(q*(W+.05),2.42,1.5),(q*(W+.035),2.44,1.95)],.016,6),SILVER))
        for y in (-3.3,-1.75,-.2):P.append(Part('beacon',box('sl',(q*(W+.005),y,2.36),(.02,.20,.06)),(1,1,1),flat=True))
        for y in (-3.02,-.52,.59):P.append(Part('detail',box('bar',(q*(W+.012),y,.905),(.03,.62,.035)),SILVER,flat=True))
    cells(P,3.0,3.032,-.93,.93,8,.088,.175)
    for q in (-1,1):P.append(Part('detail',sweep('wp',[(q*.12,F-.005,1.52),(q*.40,F-.045,1.60),(q*.70,F-.115,1.70)],.013,4),DARK))
    # 사다리
    for h,x0 in ((3.12,.30),):
        for q in (-1,1):P.append(Part('detail',box('lr',(.36+q*x0,-1.35,h),(.05,4.5,.09)),SILVER))
        for y in np.linspace(-3.5,.8,15):P.append(Part('detail',box('ru',(.36,y,h),(.58,.035,.035)),SILVER,flat=True))
    P.append(Part('detail',box('hose',(-.62,-1.5,3.02),(.75,3.2,.16)),hexc(0x4b535b)));P.append(Part('detail',rbox('bump',16,5,5,lambda x,y,z:(x*1.18,F+.05+y*.15-.10*x*x*(y>-2),.62+z*.16),r=.18),hexc(0xd4d9de)))
    fy=lambda x:F+.05+.152-.10*(x/1.18)**2
    for q in (-1,1):
        P.append(Part('detail',box('lh',(q*.86,fy(.86)-.03,.62),(.38,.10,.20)),DARK));[P.append(Part('head',box('ll',(q*(.86+k),fy(.86)+.022,.62),(.10,.012,.085)),(1,1,1),flat=True)) for k in (-.07,.07)]
        for i in range(4):
            a=q*(.08+.15*i);P.append(Part('detail',prism('hz',[(a,.50),(a+q*.075,.50),(a+q*.165,.74),(a+q*.09,.74)],'y',fy(a)-.03,fy(a)+.006),RED,flat=True))
        P.append(Part('beacon',rbox('gl',6,3,3,lambda x,y,z:(q*.76+x*.11,F-.01+y*.05-.13*.4,1.30+z*.035),r=.4)))
    P.append(Part('detail',box('tray',(0,F+.06,.79),(1.3,.20,.05)),DARK));P.append(Part('detail',sweep('hr',[(-.55,F+.06,.85),(.55,F+.06,.85)],.05,10),hexc(0xb9a06a)))
    CH=hexc(0xc9d0d5)
    for z in (.94,1.02,1.18,1.26):P.append(Part('detail',box('gs',(0,F-.002,z),(1.14,.035,.030)),CH))
    P.append(Part('detail',rbox('gm',12,3,3,lambda x,y,z:(x*.57,F+.010+y*.022,1.10+z*.030),r=.4,edge=1),CH))
    for x in (-.38,-.19,0,.19,.38):P.append(Part('detail',box('gv',(x,F-.014,1.10),(.014,.02,.42)),hexc(0x2a3036),flat=True))
    P.append(Part('detail',sweep('gf',[(-.60,F-.010,.86),(.60,F-.010,.86),(.60,F-.010,1.34),(-.60,F-.010,1.34)],.020,6,closed=True),CH))
    # 전조등: 검은 틀 안의 둥근 등 두 개와 방향등
    for q in (-1,1):
        for x,rr,g,c in ((.80,.076,'head',WHITE),(.968,.066,'head',WHITE)):
            yy=F+.012-.16*((x+.06)/1.2)**2.2;ring=lambda r:[(q*x+r*math.cos(2*math.pi*i/20),1.035+r*math.sin(2*math.pi*i/20)) for i in range(20)]
            P.append(Part('detail',prism('lr',ring(rr+.018),'y',yy-.05,yy+.006),CH,angle=40));P.append(Part('detail',prism('lb',ring(rr+.004),'y',yy-.05,yy+.010),hexc(0x3a4148),flat=True));P.append(Part(g,prism('ln',ring(rr*.80),'y',yy-.05,yy+.018),c,flat=True))
    P.append(Part('detail',box('step',(0,B-.10,.60),(2.3,.24,.09)),TRIM));
    P.append(rear_text('소방차',.30,B-.012,2.70,WHITE))
    for q in (-1,1):P.append(side_text('소방차',.36,q,b,-1.25,2.70,WHITE))
    P.append(Part('detail',rbox('base',14,4,3,lambda x,y,z:(x*.95,3.0+y*.20-.06*x*x,2.92+z*.04),r=.35),DARK));P.append(Part('beacon',rbox('bar',18,4,4,lambda x,y,z:(x*.93,3.0+y*.17-.06*x*x,3.03+z*.085),r=.45)))
    for q in (-1,1):P.append(Part('beacon',rbox('bc',5,4,4,lambda x,y,z:(q*.98+x*.13,B+.16+y*.08,3.02+z*.08),r=.45)))
    return P,dict(front=ax[0],rear=ax[1],R=R,W=W,beacon=3.03,by=3.0)

def police():
    P,s=car('sedan');out=[]
    for p in P:
        if p.group=='paint' and p.src is not None and p.o.name.startswith('lower'):
            for q in (-1,1):
                c=pr('x',[(-2.05,.50),(1.98,.50),(2.02,.66),(-.2,.70),(-2.05,.80)],q*.6,q*1.3)
                out.append(Part('detail',boolean(p.o,[c],'INTERSECT'),NAVY,src=p.src,angle=30));p.o=boolean(p.o,[c])
                c=pr('x',[(-2.05,.455),(1.98,.455),(1.98,.488),(-2.05,.488)],q*.6,q*1.3)
                out.append(Part('detail',boolean(p.o,[c],'INTERSECT'),AMBER,src=p.src,angle=30));p.o=boolean(p.o,[c])
        out.append(p)
    out.append(Part('detail',rbox('base',12,4,3,lambda x,y,z:(x*.56,-.10+y*.15-.03*x*x,1.468+z*.025-.03*x*x),r=.35),DARK))
    for q,g in ((-1,'beacon'),(1,'blue')):out.append(Part(g,rbox('bar',9,4,4,lambda x,y,z:(q*.285+x*.265,-.10+y*.125,1.535+z*.055),r=.45)))
    return out,dict(s,beacon=1.55,by=-.1)

def truck():
    W=1.20;R=.47;ax=(3.0,-2.0,-3.0);F=4.5;B=-4.33
    c=slab('cab',(16,16,18),2.42,F,.42,2.92,1.18,r=.14,top=[(2.42,2.86),(3.5,2.84),(4.0,2.76),(4.5,2.58)],front=.18,lean=.05,plan=.05,rake=.36,sill=1.42,nose=.12)
    sk=Skin(c,arches((ax[0],),R,1.18,.7,.075),wheels=[(ax[0],R)]);sk.room(2.52,F-.16,1.20,2.70)
    sk.pocket('glass',pr('y',[(-1.0,1.50),(1.0,1.50),(.90,2.36),(-.90,2.36)],F-.6,F+.5,.08))
    for q in (-1,1):
        sk.pocket('glass',pr('x',[(3.02,1.52),(4.00,1.52),(4.00,1.68),(3.80,2.36),(3.02,2.36)],q*.8,q*1.6,.06));sk.pocket('head',pr('y',[(q*x,z) for x,z in roundpoly([(.62,.80),(1.4,.80),(1.4,1.00),(.56,.96)],.03)],F-.5,F+.4));sk.pocket('detail',pr('y',[(q*x,z) for x,z in [(.60,.74),(1.4,.74),(1.4,.795),(.61,.795)]],F-.5,F+.4),DARK);sk.pocket('head',pr('y',rect(*sorted((q*.70,q*.92)),.48,.57),F-.4,F+.4,.02))
    sk.pocket('detail',pr('y',rect(-.86,.86,1.02,1.36),F-.4,F+.4,.04),DARK)
    sk.seam([pr('y',rect(-1.1,1.1,1.395,1.409),F-.5,F+.4)]+[pr('y',rect(q*.91-.007,q*.91+.007,.70,1.40),F-.5,F+.4) for q in (-1,1)]+[pr('y',rect(-1.1,1.1,.695,.709),F-.5,F+.4)]+door([(2.92,1.16),(3.30,1.12),*archedge(3.0,R,1.0,.72,False),(4.08,.72),(4.10,1.70),(3.87,2.46),(2.92,2.46)],.06))
    sk.band(pr('z',rect(-2,2,0,9),0,.62),TRIM);P=sk.done('paint')
    fy=lambda x:F-.16*(abs(x)/1.18)**2.2
    for z in (1.09,1.17,1.25):P.append(Part('detail',sweep('sl',[(x,fy(x)-.008,z) for x in np.linspace(-.82,.82,9)],.014,5),SILVER))
    
    for q in (-1,1):P.append(Part('detail',sweep('wp',[(q*.10,F-.005,1.50),(q*.36,F-.045,1.56),(q*.62,F-.11,1.64)],.012,4),DARK))
    for q in (-1,1):P.append(Part('detail',box('hd',(q*1.19,3.10,1.40),(.03,.18,.04)),DARK))
    f=rbox('fair',10,8,6,lambda x,y,z:(x*1.02,2.98+y*.55,3.08+z*.30*(1-.75*ss(-.3,1,y))-.28*ss(-.3,1,y)*.6),r=.3);P.append(Part('paint',f))
    b=slab('cargo',(14,26,14),B,2.28,.98,3.74,W+.02,r=.035);sk=Skin(b);S=[]
    for q in (-1,1):
        for y in np.linspace(-3.6,1.6,9):S.append(pr('x',rect(y-.012,y+.012,1.14,3.6),q*(W-.0),q*1.6))
    S+=[pr('y',rect(-.01,.01,1.12,3.62),B-.3,B+.1)];sk.seam(S)
    sk.band(pr('x',rect(-9,9,.9,1.13),-2,2),hexc(0x8d959c));sk.band(pr('x',rect(-9,9,3.62,3.9),-2,2),hexc(0x8d959c));P+=sk.done('detail',hexc(0xe4e7e9),hexc(0x9da3a8))
    for q in (-1,1):
        for x in (.22,.62):P.append(Part('detail',box('bar',(q*x,B-.03,2.35),(.035,.035,2.4)),SILVER))
        P.append(Part('ruby',box('tl',(q*.92,B-.02,.80),(.34,.05,.12))));P.append(Part('detail',box('flap',(q*.95,B+.35,.45),(.45,.02,.5)),DARK))
        P.append(Part('detail',box('guard',(q*1.10,.1,.72),(.05,2.7,.34)),hexc(0x9aa3ab)));P.append(Part('detail',box('chev',(q*.92,B-.005,1.06),(.42,.02,.10)),RED,flat=True))
    P.append(Part('detail',box('chas',(0,-1.0,.78),(.9,6.4,.22)),DARK));P.append(Part('detail',box('bmp',(0,B+.03,.62),(2.2,.10,.13)),TRIM));
    P+=mirrors(1.36,3.95,1.95,1.35)+flare(ax[:1],R,1.18,.095)
    for q in (-1,1):seat_(P,q*.60,3.02,1.36,.27)
    dash_(P,3.92,1.62,1.0,-.60)
    for q in (-1,1):
        for y in np.linspace(-3.8,1.8,7):P.append(Part('detail',box('mk',(q*(W+.034),y,1.05),(.012,.10,.035)),AMBER,flat=True))
        P.append(Part('detail',rbox('tank',5,8,5,lambda x,y,z:(q*.88+x*.24,1.72+y*.42,.72+z*.24),r=.4),STEEL))
        P.append(Part('detail',box('step',(q*1.10,3.62,.60),(.16,.44,.05)),DARK));P.append(Part('detail',sweep('grab',[(q*1.215,2.86,1.3),(q*1.235,2.86,1.7),(q*1.215,2.86,2.1)],.016,6),SILVER))
    return P,dict(front=ax[0],rear=ax[1],R=R,W=W,axles=ax)

def bus():
    W=1.20;R=.47;ax=(2.15,-2.35);F=4.0;B=-4.0
    b=slab('bus',(14,34,18),B,F,.34,3.10,W,r=.15,front=.14,back=.05,lean=.035,plan=.02)
    sk=Skin(b,arches(ax,R,W,.7,.07),wheels=[(y,R) for y in ax]);sk.room(B+.45,F-.14,1.02,2.94)
    sk.pocket('glass',pr('y',rect(-1.10,1.10,1.12,2.62),F-.6,F+.5,.10));sk.pocket('glass',pr('y',rect(-.98,.98,1.72,2.62),B-.5,B+.3,.08))
    for q in (-1,1):
        for y0,y1 in (((-3.72,-.78),(.78,2.66)) if q>0 else ((-3.72,3.60),)):sk.pocket('glass',pr('x',rect(y0,y1,1.50,2.58),q*.8,q*1.6,.08))
        sk.pocket('ruby',pr('y',rect(*sorted((q*.96,q*1.4)),.86,1.42),B-.3,B+.20,.02));sk.pocket('head',pr('y',[(q*x,z) for x,z in roundpoly([(.64,.72),(1.4,.72),(1.4,.93),(.72,.90)],.04)],F-.45,F+.4));sk.pocket('detail',pr('y',[(q*x,z) for x,z in [(.58,.655),(1.4,.655),(1.4,.715),(.60,.715)]],F-.45,F+.4),DARK);sk.pocket('head',pr('y',rect(*sorted((q*.62,q*.80)),.42,.49),F-.4,F+.4,.015))
    sk.pocket('glass',pr('x',rect(2.84,3.68,.44,2.58),.8,1.6,.06));sk.pocket('glass',pr('x',rect(-.60,.60,.44,2.58),.8,1.6,.05))
    sk.seam(door([(2.78,.38),(3.74,.38),(3.74,2.66),(2.78,2.66)],.07,(1,))+door([(-.68,.38),(.68,.38),(.68,2.66),(-.68,2.66)],.06,(1,)))
    sk.band(pr('z',rect(-2,2,-9,9),0,.50),TRIM);sk.band(pr('x',rect(-9,9,1.16,1.24),-2,2),hexc(0xf2f4f5))
    sk.band(pr('z',rect(-2,2,-9,9),2.92,3.4),hexc(0xeef1f3));P=sk.done('paint')
    for q in (-1,1):
        for y in ((-2.74,-1.76,1.72) if q>0 else (-2.5,-1.25,0,1.25,2.5)):P.append(Part('detail',box('p',(q*(W-.022),y,2.04),(.02,.05,1.06)),DARK,flat=True))
    P+=liners(ax,R,W,.72,.055)+mirrors(1.30,3.86,2.35,1.2)+flare(ax,R,W,.09)
    blue=hexc(0x2c4f86)
    for y in np.arange(-3.0,2.3,.86):
        for x in (-.86,-.42)+(() if -.9<y<.9 else (.62,)):seat_(P,x,y,1.30,.20,.50,blue,False)
    seat_(P,-.62,3.12,1.30,.25);dash_(P,3.66,1.44,1.02,-.62)
    for x in (-.18,.34):
        P.append(Part('cabin',sweep('rail',[(x,-3.3,2.72),(x,2.6,2.72)],.016,5),hexc(0xd8a21c)))
        for y in np.arange(-2.6,2.7,1.72):P.append(Part('cabin',sweep('pole',[(x,y,1.05),(x,y,2.86)],.016,5),hexc(0xd8a21c)))
    P.append(Part('head',box('lt',(.08,-.4,2.925),(.16,6.0,.01)),(1,1,1),flat=True,occlude=False))
    for q in (-1,1):
        for y in (-3.0,-.2,2.9):P.append(Part('detail',box('mk',(q*(W+.004),y,.78),(.014,.10,.035)),AMBER,flat=True))
        P.append(trimline(q,W,-3.7,3.6,.62,.03,TRIM))
    for y,z,h_ in ((3.26,1.51,2.1),(0,1.51,2.1)):P.append(Part('detail',box('dl',(W-.006,y,z),(.03,.07,h_)),PILLAR,flat=True))
    P.append(Part('detail',rbox('ac',10,14,3,lambda x,y,z:(x*.72,-.5+y*1.5,3.17+z*.10),r=.25),hexc(0xdfe4e8)))
    P.append(Part('detail',box('signb',(0,F-.01,2.79),(1.62,.05,.24)),DARK));P.append(Part('detail',facing(text('74  시청',.17,lambda u,v:(-u,F+.02,2.79+v),AMBER),(0,1,0)),AMBER,flat=True,keep=True,ao=False))
    for q in (-1,1):P.append(Part('detail',sweep('wp',[(q*.08,F+.004,1.15),(q*.66,F-.03,1.30)],.012,4),TRIM))
    
    for z in np.arange(.95,1.6,.09):P.append(Part('detail',box('v',(0,B-.004,z),(1.3,.012,.035)),TRIM,flat=True))
    return P,dict(front=ax[0],rear=ax[1],R=R,W=W)
MAKE=dict(amb=ambulance,fire=firetruck,police=police,truck=truck,bus=bus)
