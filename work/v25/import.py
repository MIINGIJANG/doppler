import bpy as b,sys,os,numpy as np
from mathutils import Vector,Matrix
from pathlib import Path
path=Path(sys.argv[sys.argv.index('--')+1]).resolve()
b.ops.wm.read_factory_settings(use_empty=True)
if path.suffix.lower()=='.glb': b.ops.import_scene.gltf(filepath=str(path))
elif path.suffix.lower()=='.obj': b.ops.wm.obj_import(filepath=str(path))
else:raise ValueError('unrecognized format')
obs=[o for o in b.context.scene.objects if o.type=='MESH']
for ob in obs:print('mesh',ob.name,tuple(ob.dimensions),len(ob.data.vertices))
def points(o):
 p=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',p)
 M=np.array(o.matrix_world)
 return p.reshape((-1,3))@M[:3,:3].T+M[:3,3]
p=np.concatenate([points(o) for o in obs])
print('bbox',p.min(0),p.max(0))
A=np.linalg.eigh(np.cov(p.T))[1]
print('axes',A)
ob=max(obs,key=lambda o:len(o.data.vertices))
p=points(ob)
for axis in [0,1]:
 print('height by axis',axis)
 a,bx=p[:,axis].min(),p[:,axis].max()
 for t in range(10):
  r=p[(p[:,axis]>=a+t*(bx-a)/10)&(p[:,axis]<a+(t+1)*(bx-a)/10)]
  if len(r)>0:print(t,np.percentile(r[:,2],[.3,99.7]).round(3))
if '--save' not in sys.argv:sys.exit(0)
