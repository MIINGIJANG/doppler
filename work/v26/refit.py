from pathlib import Path as P
s=P('work/v25/rescue.py').read_text()
s=s.replace("b.ops.wm.read_factory_settings(use_empty=True)",'''import numpy as np
b.ops.wm.read_factory_settings(use_empty=True)
b.ops.import_scene.gltf(filepath=os.path.abspath("work/v25/Tripo.glb"))
source=max((o for o in b.context.scene.objects if o.type=='MESH'),key=lambda o:len(o.data.vertices))
p=np.empty(len(source.data.vertices)*3,np.float32);source.data.vertices.foreach_get("co",p)
M=np.array(source.matrix_world);q=p.reshape(-1,3)@M[:3,:3].T+M[:3,3]
q=(q-q.min(0))/np.ptp(q,axis=0)*[5.91,2.24,2.8]-[2.79,1.12,0.]
b.ops.wm.read_factory_settings(use_empty=True)''')
s=s.replace("white='f6ebdc'","white='e9ecec'")
s=s.replace(' for i in range(N):',''' # Reconstruct the broad cabin profile, discarding wheel intersections and texture embossing.
 section=q[np.abs(q[:,2]-h)<.048]
 if h>1.26 and len(section)>12:
  front=np.percentile(section[:,0],99.4)
  width=np.percentile(abs(section[:,1]),98.8)
  n+=.54*np.clip(front-n,-.27,.27)
  w+=.33*np.clip(width-w,-.08,.08)
  print('section',h,w,n)
 for i in range(N):''')
s=s.replace("for u in [-1,1]:\n for w,h",'''# One continuous inset visor. Trace it over the curved surface from the front.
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
 for w,h''')
s=s.replace('u*(1.052+.005','u*(1.063+.005').replace('(.055,w,h)','(.078,w,h)').replace('work/v25/shell.json','work/v26/shell.json').replace('outputs/Rescue/','outputs/Rescue-26/').replace("S.cycles.samples=10","S.cycles.samples=7")
P('work/v26/rescue.py').write_text(s)
