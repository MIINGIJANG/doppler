"""npz들을 화면에 넣을 이진 묶음(kit.bin, kit.json)과 Blender·GLB 원본으로 묶는다.
python pack.py <폴더> <npz 폴더> <출력 폴더>"""
import sys,json,zlib,os,glob
sys.path.insert(0,sys.argv[1]);from kit import *
src,dst=sys.argv[2:4]
def srgb(c):c=np.clip(c,0,1);return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
def order(i,n):
    """처음 쓰이는 순서로 꼭짓점을 다시 늘어놓아 색인 차이를 작게 한다"""
    f=i.ravel();u,k=np.unique(f,return_index=True);o=u[np.argsort(k)];r=np.empty(n,int);r[o]=np.arange(len(o));return o,r[f]
raw=bytearray();head={};total=0
names=[os.path.basename(f)[:-4] for f in sorted(glob.glob(src+'/*.npz'))]
for name in names:
    z=np.load(f'{src}/{name}.npz');parts={}
    for g in sorted({k.rsplit('/',1)[0] for k in z.files if '/' in k}):
        p,n,c,i=[z[f'{g}/{k}'] for k in 'pnci'];o,idx=order(i,len(p));p,n,c=p[o],n[o],c[o]
        p=np.stack([p[:,0],p[:,2],-p[:,1]],1);n=np.stack([n[:,0],n[:,2],-n[:,1]],1)
        lo,hi=p.min(0),p.max(0);q=np.round((p-lo)/np.maximum(hi-lo,1e-6)*65535).astype('i4')
        dq=np.diff(q,axis=0,prepend=0).astype('u2')  # 축마다 차이만 저장
        N=np.round(n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)*127).astype('i1');C=np.round(srgb(c)*255).astype('u1')
        assert len(p)<65536
        di=np.diff(idx,prepend=0);zz=((di<<1)^(di>>31)).astype('u4');assert zz.max()<65536;zz=zz.astype('u2')
        parts[g]=dict(at=len(raw),n=len(p),i=len(idx),lo=[round(float(v),4) for v in lo],hi=[round(float(v),4) for v in hi])
        for a in range(3):v=dq[:,a];raw+= (v&255).astype('u1').tobytes()+(v>>8).astype('u1').tobytes()
        for a in range(3):raw+=np.diff(N[:,a].astype('i2'),prepend=0).astype('u1').tobytes()
        for a in range(3):raw+=np.diff(C[:,a].astype('i2'),prepend=0).astype('u1').tobytes()
        raw+=(zz&255).astype('u1').tobytes()+(zz>>8).astype('u1').tobytes();total+=len(idx)//3
    head[name]=dict(parts=parts,**json.loads(str(z['meta'])))
# 먼 차에 입힐 그림을 한 장에 모은다. 왼쪽 반은 색, 오른쪽 반은 (도장, 유리와 등, 빈칸) 표시
from PIL import Image
W_=1024;x=y=row=0;R_={};todo=[]
for name in names:
    z=np.load(f'{src}/{name}.npz')
    if 'texbox' not in z.files:continue
    R_[name]=dict(box=[round(float(v),4) for v in z['texbox']],r=[None]*5);todo+=[(name,k,z[f'tex{k}']) for k in range(5)]
if todo:
    todo.sort(key=lambda q:-q[2].shape[0]);place=[]
    for name,k,t in todo:
        h,w=t.shape[:2]
        if x+w+6>W_:x=0;y+=row+6;row=0
        place.append((name,k,t,x+3,y+3));x+=w+6;row=max(row,h)
    H_=(y+row+6+7)//8*8;im=np.zeros((H_,W_*2,3),'f4')
    for name,k,t,a,b in place:
        h,w=t.shape[:2];t=np.pad(t,((3,3),(3,3),(0,0)),mode='edge')[::-1];col=np.where(t[...,3:4]>.5,srgb(t[...,:3].mean(-1,keepdims=True))*np.ones(3),srgb(t[...,:3]))
        yy=H_-(b-3)-h-6;im[yy:yy+h+6,a-3:a+w+3]=col;im[yy:yy+h+6,W_+a-3:W_+a+w+3]=np.stack([t[...,3],t[...,4],0*t[...,3]],-1);R_[name]['r'][k]=[a,b,w,h]
    Image.fromarray((np.clip(im,0,1)*255).astype('u1')).save(dst+'/far.webp',quality=80,method=6);json.dump(dict(w=W_*2,h=H_,cars=R_),open(dst+'/far.json','w'),separators=(',',':'));print('far skin',W_*2,H_,os.path.getsize(dst+'/far.webp'))
co=zlib.compressobj(9,zlib.DEFLATED,-15);b=co.compress(bytes(raw))+co.flush()
open(dst+'/kit.bin','wb').write(b);json.dump(dict(size=len(raw),models=head),open(dst+'/kit.json','w'),separators=(',',':'))
print('models',len(names),'tris',total,'raw',len(raw),'deflated',len(b))
# 원본 보관
clear();LOOK=dict(paint=(.86,.89,.93),glass=(.02,.03,.04),ruby=(.6,.01,.03),head=(.9,.95,1),beacon=(.7,.0,.03),blue=(.02,.1,.8),pane=(.08,.13,.18),wall=(.78,.72,.64),rail=(.5,.65,.7),led=(1,.1,.1))
mats={};x=0;W={}
for name in names:
    z=np.load(f'{src}/{name}.npz');col=bpy.data.collections.new(name);bpy.context.scene.collection.children.link(col);em=bpy.data.objects.new(name,None);col.objects.link(em);w=[]
    for g in sorted({k.rsplit('/',1)[0] for k in z.files if '/' in k}):
        if g.startswith('far_'):continue
        p,n,c,i=[z[f'{g}/{k}'] for k in 'pnci'];me=bpy.data.meshes.new(f'{name}_{g}');i=np.array([t for t in i.tolist() if len(set(t))==3]);me.from_pydata([tuple(v) for v in p.tolist()],[],[tuple(t) for t in i.tolist()]);me.update();me.shade_smooth()
        if len(me.loops)==i.size:me.normals_split_custom_set([tuple(n[v]) for t in i for v in t])
        a=me.color_attributes.new('Color','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1),'f4')],1).ravel())
        if g not in mats:
            m=mats[g]=bpy.data.materials.new(g);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];at=nt.nodes.new('ShaderNodeVertexColor');at.layer_name='Color';mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;mx.inputs[7].default_value=(*LOOK.get(g,(1,1,1)),1);nt.links.new(at.outputs[0],mx.inputs[6]);nt.links.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.08 if g in('glass','pane') else .3 if g=='paint' else .55
        me.materials.append(mats[g]);o=bpy.data.objects.new(f'{name}_{g}',me);o.parent=em;col.objects.link(o);w.append(p[:,0])
    r=max(abs(np.concatenate(w)).max(),1);em.location=(x+r,0,0);x+=2*r+1.5
os.makedirs(dst+'/source',exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(dst+'/source/Road-75.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath(dst+'/source/Road-75.glb'),export_format='GLB',export_vertex_color='ACTIVE',export_all_vertex_colors=True)
