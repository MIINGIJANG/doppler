"""잔가지와 잎 다발 그림 네 장(2x2)을 Cycles로 굽는다. python leaves.py <출력.webp>"""
import bpy,math,sys,random
import numpy as np
from mathutils import Vector,Matrix,Euler
from PIL import Image
random.seed(77);R=random.random
def mat(name,build):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();build(nt);return m
def leafmat(nt):
    n=nt.nodes;L=nt.links;out=n.new('ShaderNodeOutputMaterial');at=n.new('ShaderNodeVertexColor');at.layer_name='c'
    d=n.new('ShaderNodeBsdfPrincipled');d.inputs['Roughness'].default_value=.5;d.inputs['Specular IOR Level'].default_value=.35;t=n.new('ShaderNodeBsdfTranslucent');mx=n.new('ShaderNodeMixShader');mx.inputs[0].default_value=.34
    g=n.new('ShaderNodeHueSaturation');g.inputs['Value'].default_value=1.7;g.inputs['Hue'].default_value=.485;g.inputs['Saturation'].default_value=1.05
    L.new(at.outputs[0],d.inputs['Base Color']);L.new(at.outputs[0],g.inputs['Color']);L.new(g.outputs[0],t.inputs[0]);L.new(d.outputs[0],mx.inputs[1]);L.new(t.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],out.inputs[0])
def barkmat(nt):
    n=nt.nodes;out=n.new('ShaderNodeOutputMaterial');d=n.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(.11,.08,.055,1);nt.links.new(d.outputs[0],out.inputs[0])
def scene(seed,kind):
    random.seed(seed);bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
    V=[];F=[];C=[];BV=[];BF=[]
    prof=[(0,.0),(.10,.55),(.28,.95),(.48,1.0),(.70,.74),(.88,.32),(1,0)]
    def leaf(p,d,l,w):
        d=d.normalized();up=Vector((R()-.5,R()-.5,1.1)).normalized();s=d.cross(up).normalized();u=s.cross(d);b=len(V);h=.86+.28*R();y=R()
        base=(.052+.035*y,.115+.040*y,.018+.010*R());c=tuple(x*h for x in base)
        if R()<.05:c=(.17*h,.16*h,.03)
        curl=.10+.25*R();fold=.10+.18*R()
        for t,q in prof:
            m=p+d*l*t-u*(curl*l*t*t)
            for k in(-1,0,1):V.append(m+s*(k*w*.5*q)+u*(abs(k)*fold*w*q));C.append(tuple(x*(1.0 if k else .80) for x in c))
        for i in range(len(prof)-1):
            for k in(0,1):a=b+i*3+k;F.append((a,a+1,a+4,a+3))
    def stick(a,b,r0,r1,n=5):
        d=(b-a).normalized();x=d.orthogonal().normalized();y=d.cross(x);o=len(BV)
        for p,r in((a,r0),(b,r1)):
            for i in range(n):q=2*math.pi*i/n;BV.append(p+(x*math.cos(q)+y*math.sin(q))*r)
        for i in range(n):BF.append((o+i,o+(i+1)%n,o+n+(i+1)%n,o+n+i))
    def twig(p,d,l,r,depth):
        n=6 if depth else 9
        for i in range(n):
            q=p+d*(l/n)
            stick(p,q,r*(1-.8*i/n),r*(1-.8*(i+1)/n));p=q;d=(d+Vector((R()-.5,R()-.5,(R()-.5)*.6-.05))*.34).normalized()
            if depth<2 and i>0:
                for s in(-1,1):
                    if R()<.86:
                        e=(d*.62+Vector((d.y*s,-d.x*s,(R()-.5)*.9))*.9).normalized();twig(q,e,l*(.50-.028*i)*(.8+.4*R()),r*.5,depth+1)
            if depth:
                for _ in range(2 if kind<2 else 3):
                    s=1 if _%2 else -1;e=(d*.55+Vector((d.y*s,-d.x*s,(R()-.5)*1.2))).normalized();ln=(.062 if kind<2 else .050)*(.75+.5*R());leaf(q,e,ln,ln*(.50 if kind<2 else .62))
    twig(Vector((-.02+.04*R(),-.50,0)),Vector((0,1,0)),.80,.0085,0)
    if kind in(1,3):twig(Vector((-.02,-.34,.03)),Vector((-.75,.8,0)).normalized(),.58,.006,1);twig(Vector((.02,-.36,-.03)),Vector((.75,.8,0)).normalized(),.58,.006,1)
    me=bpy.data.meshes.new('l');me.from_pydata([tuple(v) for v in V],[],F);a=me.color_attributes.new('c','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.array([(*c,1) for c in C],'f4').ravel());me.shade_smooth();me.materials.append(mat('leaf',leafmat));sc.collection.objects.link(bpy.data.objects.new('l',me))
    mb=bpy.data.meshes.new('b');mb.from_pydata([tuple(v) for v in BV],[],BF);mb.materials.append(mat('bark',barkmat));sc.collection.objects.link(bpy.data.objects.new('b',mb))
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=1.9
    l=bpy.data.lights.new('s','SUN');l.energy=2.2;l.angle=.5;o=bpy.data.objects.new('s',l);o.rotation_euler=(-.7,.25,0);sc.collection.objects.link(o)
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=1.06;o=bpy.data.objects.new('c',c);o.location=(0,0,3);sc.collection.objects.link(o);sc.camera=o
    sc.render.engine='CYCLES';sc.cycles.samples=48;sc.cycles.use_denoising=True;sc.render.film_transparent=True;sc.render.resolution_x=sc.render.resolution_y=512;sc.view_settings.view_transform='Standard';sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.render.filepath=f'/tmp/leaf{kind}.png';bpy.ops.render.render(write_still=True);print('LEAF',len(F)//12)
for k in range(4):scene(77+k,k)
o=np.zeros((1024,1024,4),'u1')
for k in range(4):o[k//2*512:k//2*512+512,k%2*512:k%2*512+512]=np.array(Image.open(f'/tmp/leaf{k}.png').convert('RGBA'))
# 빈 자리의 색을 이웃 잎 색으로 채워 축소할 때 검은 테두리가 생기지 않게 한다
f=o.astype('f4');a=f[...,3:]/255;c=f[...,:3]*a;w=a.copy()
for s in(1,2,4,8,16,32,64):
    for ax in(0,1):c=c+.5*(np.roll(c,s,ax)+np.roll(c,-s,ax));w=w+.5*(np.roll(w,s,ax)+np.roll(w,-s,ax))
fill=c/np.maximum(w,1e-6);f[...,:3]=np.where(a>.6,f[...,:3],fill);o=np.concatenate([np.clip(f[...,:3],0,255),f[...,3:]],-1).astype('u1')
Image.fromarray(o).save(sys.argv[1],quality=78,alpha_quality=70,method=6,exact=True);print('cover',[(o[k//2*512:k//2*512+512,k%2*512:k%2*512+512,3]>90).mean().round(2) for k in range(4)])
