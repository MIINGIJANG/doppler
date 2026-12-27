import sys;sys.path.insert(0,sys.argv[1]);from kit import *
def show(meshes,out,eye,aim,lens=50,res=(900,560),colors=None,samples=24,mats=None):
    """구운 결과를 Cycles로 빠르게 확인"""
    clear();sc=bpy.context.scene
    M={'paint':((.86,.89,.93),.25,.0,1),'glass':((.012,.018,.026),.06,0,0),'detail':((1,1,1),.55,0,0),'ruby':((.5,.0,.02),.25,0,0),'head':((.9,.95,1),.2,0,0)}
    for off,mesh in meshes:
        for g,(p,n,c,i) in mesh.items():
            me=bpy.data.meshes.new(g);i=np.array([q for q in i.tolist() if len(set(q))==3]);me.from_pydata([tuple(q) for q in p.tolist()],[],[tuple(q) for q in i.tolist()]);me.update();me.shade_smooth();me.normals_split_custom_set([tuple(n[v]) for q in i for v in q]) if len(me.loops)==i.size else print('!',g)
            a=me.color_attributes.new('c','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1),'f4')],1).ravel())
            o=bpy.data.objects.new(g,me);sc.collection.objects.link(o);o.location=off
            base,rough,met,coat=(mats or M).get(g,M['detail']);m=bpy.data.materials.new(g);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];at=m.node_tree.nodes.new('ShaderNodeVertexColor');at.layer_name='c'
            mx=m.node_tree.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;mx.inputs[7].default_value=(*base,1);m.node_tree.links.new(at.outputs[0],mx.inputs[6]);m.node_tree.links.new(mx.outputs[2],b.inputs['Base Color'])
            b.inputs['Roughness'].default_value=rough;b.inputs['Coat Weight'].default_value=coat
            if g=='ruby':b.inputs['Emission Color'].default_value=(1,.0,.01,1);b.inputs['Emission Strength'].default_value=.55
            me.materials.append(m)
    bpy.ops.mesh.primitive_plane_add(size=80);m=bpy.data.materials.new('g');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.10,.115,.13,1);bpy.context.object.data.materials.append(m)
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];bg.inputs[0].default_value=(.75,.86,1,1);bg.inputs[1].default_value=.8
    l=bpy.data.lights.new('s','SUN');l.energy=3.2;l.angle=.03;o=bpy.data.objects.new('s',l);o.rotation_euler=(.65,-.45,.3);sc.collection.objects.link(o)
    c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);o.location=eye;o.rotation_euler=(Vector(aim)-Vector(eye)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);sc.camera=o
    sc.render.engine='CYCLES';sc.cycles.samples=samples;sc.cycles.use_denoising=True;sc.render.resolution_x,sc.render.resolution_y=res;sc.view_settings.view_transform='AgX';sc.render.filepath=out;bpy.ops.render.render(write_still=True)
