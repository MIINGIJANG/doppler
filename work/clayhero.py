import bpy as b,os,json,sys
from mathutils import Vector,Matrix
D=json.load(open('work/round/clay30.json'))
b.ops.wm.read_factory_settings(use_empty=True)
S=b.context.scene;S.render.engine='CYCLES';S.cycles.samples=10;S.cycles.use_denoising=True
S.render.resolution_x=920;S.render.resolution_y=540;S.render.resolution_percentage=100
S.world=b.data.worlds.new('sky');S.world.color=(.58,.64,.75)
def mat(c):
 m=b.data.materials.new('Clay');m.diffuse_color=(*c,1);m.use_nodes=True;node=m.node_tree.nodes.get('Principled BSDF');node.inputs['Base Color'].default_value=(*c,1);node.inputs['Roughness'].default_value=.72;return m
for key,M,col,alpha in D['objects']:
 if abs(M[12])>1.2 or abs(M[14])>2 or alpha<1 or M[13]<0:continue
 geo=D['meshes'][key];idx=geo['idx']
 if len(idx)<150:continue
 me=b.data.meshes.new('Clay');me.from_pydata(geo['points'],[],[idx[i:i+3] for i in range(0,len(idx),3)])
 ob=b.data.objects.new('Clay',me);S.collection.objects.link(ob)
 ob.matrix_world=Matrix([M[i:i+4] for i in range(0,16,4)]).transposed()
 for f in me.polygons:f.use_smooth=True
 me.materials.append(mat(col))
b.ops.object.select_all(action='SELECT');b.ops.export_scene.gltf(filepath=os.path.abspath('outputs/Clay.glb'),export_format='GLB',export_yup=False)
b.ops.mesh.primitive_plane_add(size=200,rotation=(-1.5708,0,0));b.context.object.data.materials.append(mat((.38,.424,.49)))
def aim(o):
 z=(o.location-Vector((0,.69,0))).normalized();x=Vector((0,1,0)).cross(z).normalized();o.rotation_euler=Matrix([x,z.cross(x),z]).transposed().to_euler()
for pos,power in [((-4,6,3),850),((3,4,-3),460)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=power;o.data.size=4;aim(o)
b.ops.object.camera_add(location=(5.88,3.54,6.82));S.camera=b.context.object;aim(S.camera);S.camera.data.lens=53
S.render.filepath=os.path.abspath('outputs/Clay.png')
b.context.preferences.filepaths.save_version=0;b.ops.wm.save_as_mainfile(filepath=os.path.abspath('outputs/Clay.blend'))
b.ops.render.render(write_still=True)

for ob in S.objects:
 if ob.name.startswith('Plane'):ob.hide_render=True
S.render.film_transparent=True;S.camera.location=(0,6.6,11.5);aim(S.camera);S.camera.data.lens=86;S.render.resolution_x=S.render.resolution_y=480
S.render.filepath=os.path.abspath('work/rear.png');b.ops.render.render(write_still=True)
