"""모델 하나를 만들고 구워 npz로 저장한다. python one.py <폴더> <이름> <출력>"""
import sys,json,os
sys.path.insert(0,sys.argv[1])
from kit import *
import cars,heavy,street
TEX={}
def wrap(shells,mesh,parts,s,name):
    """먼 거리용. 자르기 전의 매끈한 겉면을 성기게 다시 만들고, 자세한 모델에 광선을 쏘아 재질과 색을 옮겨 칠한다"""
    P=[];T=[];O=[]
    for g,(p,n,c,i) in mesh.items():
        if g=='cabin':continue
        k=len(P);P+=[Vector(v) for v in p.tolist()];T+=[tuple(k+x for x in t) for t in i.tolist()];O+=[(g,c,t) for t in i.tolist()]
    B=BVHTree.FromPolygons(P,T);out={}
    def look(q,n):
        h=B.ray_cast(q+n*.10,-n,.34)
        if h[0] is None:return None
        g,c,t=O[h[2]];a=P[T[h[2]][0]],P[T[h[2]][1]],P[T[h[2]][2]];w=interp(h[0],*a);return g,tuple(sum(w[k]*float(c[t[k]][x]) for k in range(3)) for x in range(3))
    R=s['R'];ax=s.get('axles') or (s['front'],s['rear']);W=s['W'];V=[];N=[];F=[]
    # 겉면 상자: 앞뒤 y0~y1, 좌우 -w~w, 높이 0~h. 다섯 방향에서 찍은 그림을 이 상자에 맞춰 붙인다
    A=np.array([v.co for o in shells for v in o.data.vertices]);y0,y1=A[:,1].min()-.01,A[:,1].max()+.01;w=float(np.abs(A[:,0]).max())+.01;h=float(A[:,2].max())+.01
    S=[];SF=[]
    for o in shells:k=len(S);S+=[v.co.copy() for v in o.data.vertices];SF+=[tuple(k+x for x in f.vertices) for f in o.data.polygons]
    G=BVHTree.FromPolygons(S,SF);px=.030 if w<1 else .034
    code=dict(gloss=2,paint=0,detail=1,glass=2,head=3,ruby=3,led=3,beacon=3,blue=3)
    def shot(origin,right,up,d,a,b):
        nx,ny=max(8,round(a/px)),max(8,round(b/px));im=np.zeros((ny,nx,6),'f4');dv=Vector(d)
        for r in range(ny):
            for c in range(nx):
                q=Vector(origin)+Vector(right)*((c+.5)/nx*a)+Vector(up)*((r+.5)/ny*b);e=G.ray_cast(q,dv)
                if e[0] is None:continue
                t=look(e[0],-dv);im[r,c,5]=1
                if t is None:im[r,c]=(.03,.033,.038,0,0,1);continue
                g,k=t;m=code[g];base=dict(ruby=(.20,.012,.02),head=(.80,.85,.9),beacon=(.45,.01,.02),blue=(.02,.08,.5)).get(g,k)
                if g=='led':base=(.75,.8,.85) if e[0].y>0 else (.55,.02,.03)
                im[r,c,:3]=base;im[r,c,3]=m==0;im[r,c,4]=1 if m==3 else .5 if m==2 else 0
        return im
    L=y1-y0
    T5=[shot((4,y0,0),(0,1,0),(0,0,1),(-1,0,0),L,h),shot((-4,y0,0),(0,1,0),(0,0,1),(1,0,0),L,h),shot((-w,y0,6),(0,1,0),(1,0,0),(0,0,-1),L,2*w),shot((-w,9,0),(1,0,0),(0,0,1),(0,-1,0),2*w,h),shot((-w,-9,0),(1,0,0),(0,0,1),(0,1,0),2*w,h)]
    for im in T5:      # 빈 칸은 이웃 색으로 채워 가장자리가 검게 번지지 않게 한다
        for _ in range(40):
            hole=im[...,5]==0
            if not hole.any():break
            acc=np.zeros_like(im)
            for d,a in ((1,0),(-1,0),(1,1),(-1,1)):
                m=np.roll(im,d,a);idx=[slice(None)]*2;idx[a]=0 if d>0 else -1;m[tuple(idx)]=0;acc+=m*m[...,5:]
            ok=hole&(acc[...,5]>0);im[ok]=acc[ok]/acc[ok][:,5:]
    TEX.update({f'tex{k}':v[...,:5] for k,v in enumerate(T5)});TEX['texbox']=np.array([y0,y1,w,h],'f4')
    for o in shells:
        me=o.data;nn=[v.normal.copy() for v in me.vertices];ref=BVHTree.FromPolygons([v.co.copy() for v in me.vertices],[tuple(f.vertices) for f in me.polygons]);sm=o
        me=boolean(o,[cyl('a',(y,R+.012),R+.055,q*.56,q*(W+.5),16) for y in ax for q in (-1,1)]).data;me.calc_loop_triangles();seen={}
        for t in me.loop_triangles:
            f=me.polygons[t.polygon_index].normal;P3=[me.vertices[k].co.copy() for k in t.vertices];mid=(P3[0]+P3[1]+P3[2])/3
            if f.length<.5 or t.area<1e-6:continue
            cutf=ref.find_nearest(mid)[3]>.045
            if cutf and abs(mid.x)<W-.10:continue            # 바퀴 자리 안쪽 면은 안감이 대신한다
            for v in P3:
                if cutf:n=f
                else:
                    a=min(sm.data.polygons[ref.find_nearest(v)[2]].vertices,key=lambda k:(sm.data.vertices[k].co-v).length);n=nn[a];n=n if n.dot(f)>.5 else f
                key=tuple(round(x,3) for x in (*v,*n))
                if key not in seen:seen[key]=len(V);V.append(tuple(v));N.append(tuple(n))
                F.append(seen[key])
    out['shell']=(np.array(V,'f4'),np.array(N,'f4'),np.ones((len(V),3),'f4'),np.array(F,'u4').reshape(-1,3))
    # 겉면에 붙은 큰 물건(거울, 경광등, 사다리, 범퍼)만 따로 줄여 더한다
    keep=[]
    for p in parts:
        if p.src is not None or p.group in('cabin','glass') or not len(p.o.data.vertices):continue
        V=np.array([v.co for v in p.o.data.vertices]);d=V.max(0)-V.min(0)
        if np.sort(d)[1]<.10 or np.linalg.norm(d)<.24 or p.o.name.startswith(('txt','heat','lens','cal','fin2','refl','wp','cell','fl','ru','gs','gv')):continue
        n=len(p.o.data.polygons)
        if n>60 and not p.o.name.startswith('l'):
            m=p.o.modifiers.new('d','DECIMATE');m.ratio=max(.16,40/n);p.o.data=bpy.data.meshes.new_from_object(p.o.evaluated_get(bpy.context.evaluated_depsgraph_get()));p.o.modifiers.clear()
        p.keep=True;keep.append(p)
    if keep:
        for g,q in bake(keep,rays=12).items():
            if g in out:a=out[g];k=len(a[0]);out[g]=tuple(np.concatenate([x,y]) for x,y in zip(a[:3],q[:3]))+(np.concatenate([a[3],q[3]+k]),)
            else:out[g]=q
    return out
if __name__=='__main__':
    name,dst=sys.argv[2:4];clear();meta={};far=None
    if name in cars.SPEC:p,s=cars.car(name);meta=s
    elif name in heavy.MAKE:p,s=heavy.MAKE[name]();meta=s
    elif name=='wheel_hd':p=cars.wheel_hd()
    elif name in('wheel','wheel_far'):p=cars.wheel(name=='wheel_far')
    elif name in street.BUILD:p,h=street.BUILD[name]();meta=dict(height=h)
    else:p=street.PROPS[name]()
    m=bake(p,ground=not name.startswith('wheel') and name not in('jetfan','signal_head'),rays=40 if name not in street.BUILD else 24,reach=2.2 if name not in street.BUILD else 1.8)
    if name in street.LEAVES:m['leaf']=street.LEAVES[name]()
    d={f'{g}/{k}':v for g,q in m.items() for k,v in zip('pnci',q)}
    if name.startswith('person'):import folk;folk.encode(d)
    if name in cars.SPEC or name in heavy.MAKE:
        if name in cars.SPEC or name=='police':q=cars.SPEC['sedan' if name=='police' else name];shells=[cars.lower(q,(10,26,8)),cars.cabin(q,20,11)]
        else:shells=[f(.27 if name in('amb','fire') else .36) for f in heavy.SHELLS]
        for g,q in wrap(shells,m,p,s,name).items():
            for k,v in zip('pnci',q):d[f'far_{g}/{k}']=v
    if name.startswith('person'):
        # 멀리 있는 사람. 부위마다 따로 줄여 틈이 생기지 않게 한다
        clear();q=street.PROPS[name]();q=[x for x in q if not x.o.name.startswith(('nose','ear','sole','tie','strap','pocket','peak','fringe','eye','grip','brow','lip'))]
        for x in q:
            n=len(x.o.data.polygons)
            if n>30:k=x.o.modifiers.new('d','DECIMATE');k.ratio=dict(top=.20,leg=.20,head=.12,hand=.06,hair=.16,hair2=.3,shoe=.25).get(x.o.name.split('.')[0],max(.20,24/n));x.o.data=bpy.data.meshes.new_from_object(x.o.evaluated_get(bpy.context.evaluated_depsgraph_get()));x.o.modifiers.clear();x.o.data.shade_smooth()
            folk.follow(x.o)
        for g,v_ in bake(q,rays=16,reach=1.).items():
            for k,v in zip('pnci',v_):d[f'far_{g}/{k}']=v
        folk.encode(d,'far_')
    np.savez_compressed(dst,**TEX,meta=json.dumps({k:v for k,v in meta.items() if isinstance(v,(int,float,str))}),**d);print(name,tris(m),{k:len(v) for k,v in d.items() if k.endswith('/i')})
