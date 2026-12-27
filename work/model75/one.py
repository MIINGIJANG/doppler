"""모델 하나를 만들고 구워 npz로 저장한다. python one.py <폴더> <이름> <출력>"""
import sys,json,os
sys.path.insert(0,sys.argv[1])
from kit import *
import cars,heavy,street
def lod(mesh,ratio):
    """먼 거리용. 묶음마다 줄이고 법선과 색은 원래 면에서 가져온다"""
    out={}
    for g,(p,n,c,i) in mesh.items():
        me=bpy.data.meshes.new('l');me.from_pydata([tuple(v) for v in p.tolist()],[],[tuple(t) for t in i.tolist() if len(set(t))==3]);me.update()
        bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.012);bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=.004);bm.to_mesh(me);bm.free()
        o=bpy.data.objects.new('l',me);bpy.context.scene.collection.objects.link(o);m=o.modifiers.new('d','DECIMATE');m.ratio=ratio
        e=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));e.calc_loop_triangles()
        if not len(e.loop_triangles):continue
        lo,hi=p.min(0),p.max(0)   # 줄이면서 원래 크기 밖으로 튀어나간 점을 되돌린다
        for v in e.vertices:v.co=np.clip(v.co,lo,hi).tolist()
        T=BVHTree.FromPolygons([tuple(v) for v in p.tolist()],[tuple(t) for t in i.tolist()]);P=[];N=[];C=[];I=[];M={}
        for t in e.loop_triangles:
            f=e.polygons[t.polygon_index].normal
            for v in t.vertices:
                q=e.vertices[v].co;_,_,k,_=T.find_nearest(q+f*.003);a=i[k];w=np.argmin([(Vector(p[x].tolist())-q).length for x in a]);nn=Vector(n[a[w]].tolist())
                if nn.dot(f)<.35:nn=f
                key=(v,round(nn.x,1),round(nn.y,1),round(nn.z,1))
                if key not in M:M[key]=len(P);P.append(tuple(q));N.append(tuple(nn));C.append(tuple(c[a[w]].tolist()))
                I.append(M[key])
        out[g]=(np.array(P,'f4'),np.array(N,'f4'),np.array(C,'f4'),np.array(I,'u4').reshape(-1,3))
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
    if name in cars.SPEC or name in heavy.MAKE:
        # 멀리서는 틈과 속면이 보이지 않으니 겉면만 줄인다
        for g,q in lod({k:v for k,v in m.items() if k not in('cabin','led')},.13).items():
            for k,v in zip('pnci',q):d[f'far_{g}/{k}']=v
    np.savez(dst,meta=json.dumps({k:v for k,v in meta.items() if isinstance(v,(int,float,str))}),**d);print(name,tris(m),{k:len(v) for k,v in d.items() if k.endswith('/i')})
