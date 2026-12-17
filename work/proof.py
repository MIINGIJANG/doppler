import bpy as b,os,json,sys,math
from mathutils import Matrix,Vector
for index in range(3):
 path='work/round/'+sys.argv[-1]+str(index)
 D=json.load(open(path+'.json'))
 b.ops.wm.read_factory_settings(use_empty=True)
 S=b.context.scene;S.render.engine='CYCLES';S.cycles.samples=5;S.cycles.use_denoising=True
 S.render.resolution_x=912;S.render.resolution_y=540 if index!=2 else 220;S.render.resolution_percentage=100
 S.world=b.data.worlds.new('sky');S.world.color=(.84,.9,1)
 S.view_settings.exposure=.48;S.view_settings.view_transform='AgX'
 def matrix(v):return Matrix([v[k:k+4] for k in range(0,16,4)]).transposed()
 b.ops.object.camera_add();S.camera=b.context.object;S.camera.matrix_world=matrix(D['cam']);S.camera.data.sensor_fit='VERTICAL';S.camera.data.lens=12/math.tan(math.radians(D['fov']/2))
 b.ops.mesh.primitive_plane_add(size=2800,location=(0,0,260 if index==2 else -260))
 horizon=b.context.object;horizon.visible_shadow=False;horizon.visible_diffuse=False;horizon.visible_glossy=False;sky=b.data.materials.new('Horizon');sky.use_nodes=True
 shader=sky.node_tree.nodes.get('Principled BSDF').inputs;shader['Emission Color'].default_value=(.9,.95,1,1);shader['Emission Strength'].default_value=1.4;horizon.data.materials.append(sky)
 b.ops.object.light_add(type='SUN');o=b.context.object;o.rotation_euler=Vector((.55,-1,-.48)).to_track_quat('-Z','Y').to_euler();o.data.energy=2.35;o.data.angle=.24
 pts=[];faces=[];cols=[]
 for key,transform,color,alpha in D['objects']:
  geo=D['meshes'][key];mat=matrix(transform);verts=geo['points'];idx=geo['idx'];start=len(pts)
  pts.extend(mat@Vector(p) for p in verts)
  if len(verts)==50 and geo['colors']:
   geo['colors']=[[v*.87*(1-n//2/24)**1.55+.46*(1-.87*(1-n//2/24)**1.55) for v in row] for n,row in enumerate(geo['colors'])]
  cols.extend(geo['colors'] or [[a*alpha+.46*(1-alpha) for a in color]]*len(verts))
  for i in range(0,len(idx),3):faces.append((start+idx[i],start+idx[i+1],start+idx[i+2]))
 me=b.data.meshes.new('Road');me.from_pydata(pts,[],faces);o=b.data.objects.new('Road',me);S.collection.objects.link(o)
 attr=me.color_attributes.new(name='Color',type='FLOAT_COLOR',domain='POINT')
 attr.data.foreach_set('color',[x for c in cols for x in (*c,1)])
 ma=b.data.materials.new('Finish');ma.use_nodes=True;tree=ma.node_tree;node=tree.nodes.new('ShaderNodeVertexColor');node.layer_name='Color'
 tree.links.new(node.outputs[0],tree.nodes.get('Principled BSDF').inputs['Base Color']);me.materials.append(ma)
 S.render.filepath=os.path.abspath(path+'.png');b.ops.render.render(write_still=True)
