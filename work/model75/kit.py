"""Doppler 개발판 75 모델 공용 도구. Blender(bpy) 좌표: x 오른쪽, y 앞, z 위, 단위 m."""
import bpy,bmesh,math
import numpy as np
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree

def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def curve(points,x):
    """단조 보간(PCHIP). 요철 없이 제어점을 지난다."""
    p=np.array(points,float);p=p[np.argsort(p[:,0])];X,Y=p[:,0],p[:,1]
    h=np.diff(X);d=np.diff(Y)/h;m=np.zeros(len(X))
    for i in range(1,len(X)-1):
        if d[i-1]*d[i]>0:
            a,b=2*h[i]+h[i-1],h[i]+2*h[i-1];m[i]=(a+b)/(a/d[i-1]+b/d[i])
    m[0],m[-1]=d[0],d[-1]
    x=np.clip(np.asarray(x,float),X[0],X[-1]);i=np.clip(np.searchsorted(X,x)-1,0,len(h)-1)
    t=(x-X[i])/h[i];t2,t3=t*t,t*t*t
    return (2*t3-3*t2+1)*Y[i]+(t3-2*t2+t)*h[i]*m[i]+(-2*t3+3*t2)*Y[i+1]+(t3-t2)*h[i]*m[i+1]
def ss(a,b,x):
    t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
def bump(x,c,w):return np.exp(-((np.asarray(x,float)-c)/w)**2)

def obj(name,verts,faces,smooth=True):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(map(float,v)) for v in verts],[],[tuple(map(int,f)) for f in faces]);me.validate()
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)<0:bmesh.ops.reverse_faces(bm,faces=bm.faces)
    bm.to_mesh(me);bm.free()
    if smooth:me.shade_smooth()
    o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);return o

def rbox(name,nx,ny,nz,warp,r=.12,half=(1,1,1),edge=0):
    """모서리를 둥글린 상자 격자를 만들고 warp(x,y,z)로 조형한다. 면마다 고른 사각망이라 극점이 없다."""
    def ticks(n,h):
        k=edge or max(2,round(n*.22));a=math.pi/4
        e=[h-r+r*math.tan(a*i/k) for i in range(k+1)]
        c=np.linspace(-(h-r),h-r,max(2,n-2*k)+1)[1:-1]
        return np.array([-v for v in e[::-1]]+list(c)+e)
    T=[ticks(n,h) for n,h in zip((nx,ny,nz),half)]
    V=[];F=[]
    for ax in range(3):
        a,b=[i for i in range(3) if i!=ax]
        for s in (-1,1):
            A,B=T[a],T[b];o=len(V)
            for p in A:
                for q in B:
                    v=[0,0,0];v[ax]=s*half[ax];v[a]=p;v[b]=q;V.append(v)
            for i in range(len(A)-1):
                for j in range(len(B)-1):
                    k=o+i*len(B)+j;F.append((k,k+1,k+1+len(B),k+len(B)))
    V=np.array(V,float);H=np.array(half)-r;inner=np.clip(V,-H,H);d=V-inner;n=np.linalg.norm(d,axis=1,keepdims=True);n[n==0]=1
    V=inner+d/n*r
    x,y,z=warp(V[:,0],V[:,1],V[:,2]);return obj(name,np.stack([x,y,z],1),F)

def prism(name,pts,axis,lo,hi):
    """2D 윤곽을 한 축으로 밀어 낸 닫힌 절단체. axis 'x': (y,z), 'y': (x,z), 'z': (x,y)"""
    n=len(pts);V=[]
    for h in (lo,hi):
        for a,b in pts:V.append({'x':(h,a,b),'y':(a,h,b),'z':(a,b,h)}[axis])
    F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    return obj(name,V,F,False)
def roundpoly(pts,r,k=4):
    out=[];n=len(pts)
    for i in range(n):
        p=np.array(pts[i],float);a=np.array(pts[i-1],float)-p;b=np.array(pts[(i+1)%n],float)-p
        la,lb=np.linalg.norm(a),np.linalg.norm(b);rr=min(r[i] if hasattr(r,'__len__') else r,la*.45,lb*.45)
        if rr<1e-6:out.append(tuple(p));continue
        A,B=p+a/la*rr,p+b/lb*rr
        for j in range(k+1):
            t=j/k;out.append(tuple((1-t)**2*A+2*t*(1-t)*p+t*t*B))
    # 너무 가까운 점은 버려 절단체가 스스로 닿지 않게 한다
    q=[out[0]]
    for v in out[1:]:
        if math.hypot(v[0]-q[-1][0],v[1]-q[-1][1])>.0025:q.append(v)
    if math.hypot(q[0][0]-q[-1][0],q[0][1]-q[-1][1])<=.0025:q.pop()
    return q
def cyl(name,c,r,x0,x1,n=28):
    return prism(name,[(c[0]+r*math.cos(2*math.pi*i/n),c[1]+r*math.sin(2*math.pi*i/n)) for i in range(n)],'x',x0,x1)
def box(name,c,s):
    x,y,z=c;w,l,h=[v/2 for v in s];return prism(name,[(x-w,y-l),(x+w,y-l),(x+w,y+l),(x-w,y+l)],'z',z-h,z+h)
def sweep(name,path,r,n=8,closed=False):
    P=[Vector(p) for p in path];V=[];F=[];m=len(P)
    for i,p in enumerate(P):
        a=P[i-1] if (i or closed) else P[0];b=P[(i+1)%m] if (i<m-1 or closed) else P[-1];t=(b-a).normalized()
        u=t.cross(Vector((0,0,1))) if i==0 or closed else u-t*u.dot(t);u=u.normalized() if u.length>1e-3 else Vector((1,0,0));w=u.cross(t).normalized()
        rr=r[i] if hasattr(r,'__len__') else r
        for j in range(n):V.append(p+(u*math.cos(2*math.pi*j/n)+w*math.sin(2*math.pi*j/n))*rr)
    for i in range(m if closed else m-1):
        for j in range(n):
            a,b=i*n+j,i*n+(j+1)%n;c=(i+1)%m*n;F.append((a,b,c+(j+1)%n,c+j))
    if not closed:F+=[tuple(range(n)),tuple(range(m*n-1,(m-1)*n-1,-1))]
    return obj(name,V,F)

def closed(o):
    bm=bmesh.new();bm.from_mesh(o.data);bad=sum(not e.is_manifold for e in bm.edges);bm.free();return not bad
def boolean(a,cutters,op='DIFFERENCE'):
    for c in cutters:assert closed(c),'열린 절단체 '+c.name
    """a에 절단체를 적용한 새 물체. 원본은 남긴다."""
    o=a.copy();o.data=a.data.copy();bpy.context.scene.collection.objects.link(o)
    for c in cutters:
        m=o.modifiers.new('b','BOOLEAN');m.operation=op;m.object=c;m.solver='MANIFOLD'
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me
    assert op!='DIFFERENCE' or len(me.polygons),'절단 실패 '+a.name
    return o
def join(name,objs):
    V=[];F=[]
    for o in objs:
        k=len(V);V+=[tuple(o.matrix_world@v.co) for v in o.data.vertices];F+=[tuple(k+i for i in p.vertices) for p in o.data.polygons]
    me=bpy.data.meshes.new(name);me.from_pydata(V,[],F);o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);return o
def shrink(a,d,name='core'):
    """표면을 안쪽으로 d만큼 옮긴 복사본"""
    me=a.data.copy();n=np.zeros(len(me.vertices)*3);me.vertices.foreach_get('normal',n);p=np.zeros_like(n);me.vertices.foreach_get('co',p);me.vertices.foreach_set('co',p-n*d);me.update()
    o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);return o
def mirror(o):
    me=o.data.copy()
    for v in me.vertices:v.co.x*=-1
    me.flip_normals();q=bpy.data.objects.new(o.name+'R',me);bpy.context.scene.collection.objects.link(q);return q
def drop(*objs):
    for o in objs:
        for q in (o if isinstance(o,(list,tuple)) else [o]):bpy.data.objects.remove(q,do_unlink=True)

class Part:
    """한 재질 묶음. src가 있으면 절단 전 곡면의 법선을 그대로 써서 절단면 주변 음영이 깨지지 않는다."""
    def __init__(s,group,o,color=(1,1,1),src=None,flat=False,angle=35,keep=False,occlude=True,ao=True,deg=2.2):s.deg=deg;s.occlude,s.ao=occlude,ao and group not in('head','ruby','led','beacon','blue');s.group,s.o,s.color,s.src,s.flat,s.angle,s.keep=group,o,color,src,flat,angle,keep

def bake(parts,ground=True,rays=40,reach=2.2,cull=True,floor=.0,power=1.0,under=.42):
    """보이지 않는 면을 지우고 꼭짓점 AO를 계산해 {group:(pos,nrm,col,idx)}로 돌려준다."""
    V=[];T=[];owner=[]
    for p in parts:
        if p.src is not None:simplify(p.o,p.deg)
    for k,p in enumerate(parts):
        p.o.data.calc_loop_triangles();mw=p.o.matrix_world;o=len(V);V+=[mw@v.co for v in p.o.data.vertices];
        if p.occlude:
            for t in p.o.data.loop_triangles:T.append(tuple(o+i for i in t.vertices));owner.append(k)
    tree=BVHTree.FromPolygons([tuple(v) for v in V],T)
    g=(1+5**.5)/2;S=[]
    for i in range(rays):
        z=1-(i+.5)/rays;a=2*math.pi*i/g;q=math.sqrt(1-z*z);S.append(Vector((q*math.cos(a),q*math.sin(a),z)))
    def sky(p,n):
        q=n.to_track_quat('Z','Y');o=p+n*.004;acc=0;free=0;tot=0
        for d in S:
            w=d.z;v=q@d;tot+=w;h=tree.ray_cast(o,v,reach)
            if h[0] is not None:acc+=w*min(1,h[3]/reach)**1.4*.75;continue
            free+=1
            acc+=w*(1 if v.z>0 or not ground else under+(1-under)*min(1,max(0,(o.z-floor)/max(.05,-v.z))/4))
        return acc/tot,free
    out={}
    for k,p in enumerate(parts):
        me=p.o.data;mw=p.o.matrix_world;ref=None
        if p.src is not None:
            s=p.src.data;s.calc_loop_triangles();sv=[v.co.copy() for v in s.vertices];sn=[v.normal.copy() for v in s.vertices];st=[tuple(t.vertices) for t in s.loop_triangles];ref=BVHTree.FromPolygons(sv,st)
        fn=[(mw.to_3x3()@f.normal).normalized() for f in me.polygons];adj={}
        for f in me.polygons:
            for v in f.vertices:adj.setdefault(v,[]).append((f.index,f.area))
        ca=math.cos(math.radians(p.angle));B=out.setdefault(p.group,dict(p=[],n=[],c=[],i=[],m={}));cache={}
        col=p.color
        for t in me.loop_triangles:
            f=fn[t.polygon_index];corner=[];vis=0
            for v in t.vertices:
                P=mw@me.vertices[v].co;n=f
                if not p.flat:
                    if ref is not None:
                        loc,_,ti,_=ref.find_nearest(P)
                        a,b,c=st[ti];from_=interp(loc,sv[a],sv[b],sv[c]);m=(sn[a]*from_[0]+sn[b]*from_[1]+sn[c]*from_[2]).normalized();
                        if m.dot(f)>.72:n=m
                    else:
                        m=Vector((0,0,0))
                        for i,ar in adj[v]:
                            if fn[i].dot(f)>ca:m+=fn[i]*ar
                        if m.length>1e-12:n=m.normalized()
                key=(v,round(n.x,1),round(n.y,1),round(n.z,1))
                if key not in cache:cache[key]=sky(P,n)
                a,free=cache[key];vis+=free;corner.append((P,n,a))
            if cull and not p.keep and vis==0:
                mid=sum((c[0] for c in corner),Vector())/3
                if sky(mid,f)[1]==0:continue
            for P,n,a in corner:
                c=col(P,n) if callable(col) else col;q=a**power if p.ao else .92;kk=(round(P.x,4),round(P.y,4),round(P.z,4),round(n.x,2),round(n.y,2),round(n.z,2),round(c[0],3),round(c[1],3),round(c[2],3))
                i=B['m'].get(kk)
                if i is None:i=B['m'][kk]=len(B['p']);B['p'].append(tuple(P));B['n'].append(tuple(n));B['c'].append(tuple(x*q for x in c[:3]))
                B['i'].append(i)
    return {g:(np.array(b['p'],'f4'),np.array(b['n'],'f4'),np.array(b['c'],'f4'),np.array(b['i'],'u4').reshape(-1,3)) for g,b in out.items() if b['i']}
def interp(p,a,b,c):
    v0,v1,v2=b-a,c-a,p-a;d00,d01,d11,d20,d21=v0.dot(v0),v0.dot(v1),v1.dot(v1),v2.dot(v0),v2.dot(v1);k=d00*d11-d01*d01
    if abs(k)<1e-14:return (1,0,0)
    v=(d11*d20-d01*d21)/k;w=(d00*d21-d01*d20)/k;return (1-v-w,v,w)

def simplify(o,deg=2.2):
    """거의 평평한 이웃 면을 합친다. 법선은 원래 곡면에서 가져오므로 음영은 그대로다"""
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.dissolve_limit(bm,angle_limit=math.radians(deg),verts=bm.verts,edges=bm.edges,use_dissolve_boundaries=False);bmesh.ops.triangulate(bm,faces=bm.faces,quad_method='SHORT_EDGE',ngon_method='BEAUTY');bm.to_mesh(o.data);bm.free()

def hexc(h):
    """sRGB 16진수 → 선형 RGB"""
    return tuple(((v/255+.055)/1.055)**2.4 if v/255>.04045 else v/255/12.92 for v in ((h>>16)&255,(h>>8)&255,h&255))
def tris(m):return sum(len(v[3]) for v in m.values())
def verts(m):return sum(len(v[0]) for v in m.values())
