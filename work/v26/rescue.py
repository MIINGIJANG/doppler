import bpy as b,math as m,os,json
from mathutils import Vector
import numpy as np
b.ops.wm.read_factory_settings(use_empty=True)
b.ops.import_scene.gltf(filepath=os.path.abspath("work/v25/Tripo.glb"))
source=max((o for o in b.context.scene.objects if o.type=='MESH'),key=lambda o:len(o.data.vertices))
p=np.empty(len(source.data.vertices)*3,np.float32);source.data.vertices.foreach_get("co",p)
M=np.array(source.matrix_world);q=p.reshape(-1,3)@M[:3,:3].T+M[:3,3]
q=(q-q.min(0))/np.ptp(q,axis=0)*[5.91,2.24,2.8]-[2.79,1.12,0.]
b.ops.wm.read_factory_settings(use_empty=True)
S=b.context.scene;S.render.engine='CYCLES';S.cycles.samples=7;S.cycles.use_denoising=True
S.render.resolution_x=980;S.render.resolution_y=740;S.render.resolution_percentage=100
S.world=b.data.worlds.new('sky');S.world.color=(.54,.61,.72)
S.view_settings.view_transform='AgX'
S.view_settings.look='AgX - Medium High Contrast'
def finish(o,n,c):
 o.name=n
 mat=b.data.materials.get(c)
 if not mat:
  mat=b.data.materials.new(c);mat.diffuse_color=(*[(x/255)**2.2 for x in bytes.fromhex(c)],1);mat.use_nodes=True
  node=mat.node_tree.nodes.get('Principled BSDF');node.inputs['Base Color'].default_value=mat.diffuse_color;node.inputs['Roughness'].default_value=.66
 o.data.materials.append(mat)
 for p in o.data.polygons:p.use_smooth=True
 return o
def mod(o,k,**kw):
 b.context.view_layer.objects.active=o
 a=o.modifiers.new(k,k)
 for key,v in kw.items():setattr(a,key,v)
 b.ops.object.modifier_apply(modifier=k)
def rect(n,c,xyz,d,r):
 b.ops.mesh.primitive_cube_add(size=1,location=xyz);o=b.context.object;o.dimensions=d;b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 mod(o,'BEVEL',width=r,segments=5);finish(o,n,c);mod(o,'WEIGHTED_NORMAL',keep_sharp=True)
 return o
def cyl(x,y,z,r,w):
 b.ops.mesh.primitive_cylinder_add(vertices=56,radius=r,depth=w,location=(x,y,z),rotation=(0,m.pi/2,0))
 return b.context.object
white='e9ecec';red='ed392d'
# Horizontal contour loft, nose at +Y
rings=[(.22,.9,2.88,-2.63),(.23,1,3.02,-2.72),(.38,1.055,3.12,-2.78),(.7,1.083,3.12,-2.79),(.99,1.075,3.07,-2.79),(1.15,1.064,2.92,-2.79),(1.27,1.059,2.6,-2.79),(1.32,1.05,2.52,-2.79),(1.93,1.034,2.14,-2.78),(2.29,1.02,1.88,-2.76),(2.51,.997,1.67,-2.73),(2.6,.94,1.51,-2.67),(2.66,.81,1.17,-2.5),(2.68,.47,.96,-2.32)]
v=[];f=[];N=48
for j,(h,w,n,a) in enumerate(rings):
 # Reconstruct the broad cabin profile, discarding wheel intersections and texture embossing.
 section=q[np.abs(q[:,2]-h)<.048]
 if h>1.26 and len(section)>12:
  front=np.percentile(section[:,0],99.4)
  width=np.percentile(abs(section[:,1]),98.8)
  n+=.54*np.clip(front-n,-.27,.27)
  w+=.33*np.clip(width-w,-.08,.08)
  print('section',h,w,n)
 for i in range(N):
  th=(i+.5)*m.tau/N
  p=lambda q:m.copysign(abs(q)**.31,q)
  v.append((w*p(m.cos(th)),(a+n)/2+(n-a)*.5*p(m.sin(th)),h))
  if j:
   k=j*N+i;l=j*N+(i+1)%N;f.append((k-N,l-N,l,k))
f.extend([tuple(reversed(range(N))),tuple(range(len(v)-N,len(v)))])
geo=b.data.meshes.new('Shell');geo.from_pydata(v,[],f);geo.update();body=b.data.objects.new('Shell',geo);S.collection.objects.link(body)
finish(body,'Shell',white);mod(body,'SUBSURF',levels=1)
for y in (2.14,-1.48):
 for u in [-1,1]:
  cutter=cyl(u,y,.43,.476,.58);mod(body,'BOOLEAN',operation='DIFFERENCE',object=cutter,solver='EXACT');b.data.objects.remove(cutter,do_unlink=True)
mod(body,'BEVEL',width=.018,segments=3,limit_method='ANGLE',angle_limit=.65)
# One continuous inset visor. Trace it over the curved surface from the front.
from mathutils.bvhtree import BVHTree
tree=BVHTree.FromPolygons([v.co for v in body.data.vertices],[p.vertices[:] for p in body.data.polygons])
pts=[];quads=[];nx=36;nz=14
for j in range(nz+1):
 for i in range(nx+1):
  u=i*2/nx-1;t=j/nz
  x=u*(.887-.064*t-.06*abs(t*2-1)**6)
  z=1.344+.892*t+.09*abs(u)**6*(1-2*t)+.055*(1-u*u)
  hit,no,_,_=tree.ray_cast(Vector((x,4,z)),Vector((0,-1,0)))
  if hit is None:raise ValueError('visor')
  pts.append(hit+no*.008)
  if i and j:
   k=j*(nx+1)+i;quads.append((k-nx-2,k-1,k,k-nx-1))
g=b.data.meshes.new('Visor');g.from_pydata(pts,[],quads);g.update();o=b.data.objects.new('Visor',g);S.collection.objects.link(o);finish(o,'Visor','97a7b1')
body["Attribution"]="Silhouette reference generated with Tripo H2.5. Rebuilt in Blender."
for u in [-1,1]:
 for w,h in [(.64,.175),(.175,.64)]:
  rect('SideSignal',red,(u*(1.063+.005*(h>w)),-.58,1.58),(.078,w,h),.023)
for w,h in [(.64,.175),(.175,.64)]:rect('RearSignal',red,(0,-2.78-.005*(h>w),1.58),(w,.052,h),.022)
rect('Beacon','fc2638',(0,-.38,2.716),(1.36,.337,.162),.079)
for u in [-1,1]:
 rect('RearLight',red,(u*.77,-2.725,.827),(.12,.117,.464),.055)
 rect('Light',red,(u*.6,3.067,.85),(.395,.135,.083),.04)
b.context.view_layer.update()
data=[]
for o in list(S.objects):
 g=o.data;g.calc_loop_triangles()
 pts=[]
 for vv in g.vertices:
  x,y,z=o.matrix_world@vv.co;pts+=[round(x,5),round(z,5),round(-y,5)]
 data.append([o.name,int(o.data.materials[0].name,16),pts,[i for tri in g.loop_triangles for i in tri.vertices]])
json.dump(data,open('work/v26/shell.json','w'),separators=(',',':'))
for u in [-1,1]:
 for y in (2.14,-1.48):
  o=finish(cyl(u*.99,y,.43,.43,.255),'Wheel','393a40');mod(o,'BEVEL',width=.061,segments=5);mod(o,'WEIGHTED_NORMAL')
  h=finish(cyl(u*1.112,y,.43,.287,.047),'Hub','beb4a6');mod(h,'BEVEL',width=.021,segments=4);mod(h,'WEIGHTED_NORMAL')
  h.parent=o;h.matrix_parent_inverse=o.matrix_world.inverted()
out=os.path.abspath('outputs/Rescue-26/')
b.ops.export_scene.gltf(filepath=out+'/Rescue.glb',export_format='GLB')
def aim(o):
 o.rotation_euler=(Vector((0,.1,1.24))-o.location).to_track_quat('-Z','Y').to_euler()
for pos,power in [((-4,4,6),690),((3,-3,5),450),((4,4,3),165)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=power;o.data.size=5;aim(o)
b.ops.object.camera_add(location=(7,9,4.8));S.camera=b.context.object;aim(S.camera);S.camera.data.type='ORTHO';S.camera.data.ortho_scale=7.45
S.render.film_transparent=True
S.render.filepath=out+'/Front.png'
b.context.preferences.filepaths.save_version=0;b.ops.wm.save_as_mainfile(filepath=out+'/Rescue.blend')
b.ops.render.render(write_still=True)
S.camera.location=(8,-8,4.8);aim(S.camera);S.render.filepath=out+'/Rear.png';b.ops.render.render(write_still=True)
