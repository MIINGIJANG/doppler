import bpy as b, math as m, os,struct
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
S=b.context.scene
S.render.engine='CYCLES';S.cycles.samples=14;S.cycles.use_denoising=True
S.render.resolution_x=820;S.render.resolution_y=520;S.render.resolution_percentage=100
S.render.image_settings.file_format='PNG'
S.world=b.data.worlds.new('Soft sky');S.world.color=(.52,.57,.65)
S.view_settings.view_transform='AgX'
S.render.film_transparent=False
S.render.filepath=os.path.abspath('outputs/Pearl.png')
def material(name,rgb,rough=.32,metal=.2,emit=0):
 a=b.data.materials.new(name);a.diffuse_color=(*rgb,1);a.use_nodes=True
 p=a.node_tree.nodes.get('Principled BSDF').inputs;p['Base Color'].default_value=a.diffuse_color;p['Metallic'].default_value=metal;p['Roughness'].default_value=rough
 if emit:p['Emission Color'].default_value=a.diffuse_color;p['Emission Strength'].default_value=emit
 return a
white=material('Pearl',(.88,.91,.96),.21,.29);glass=material('Smoke',(.028,.047,.081),.16,.55);black=material('Graphite',(.012,.016,.024));tire=material('Rubber',(.013,.015,.02),.62,0);rim=material('Satin',(.46,.52,.6),.24,.74);led=material('Ruby',(.95,.006,.018),.24,.12,2);light=material('Ice',(.75,.92,1),.22,.1,2)
def finish(o,c):
 o.name=c.name;o.data.materials.append(c);return o
def box(c,pos,d,r=.015):
 b.ops.mesh.primitive_cube_add(size=1,location=pos);o=finish(b.context.object,c);o.dimensions=d;b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 q=o.modifiers.new('Radius','BEVEL');q.width=r;q.segments=3;o.modifiers.new('Normals','WEIGHTED_NORMAL');return o
def line(c,pts,r):
 a=b.data.curves.new('Sweep','CURVE');a.dimensions='3D';a.resolution_u=5;a.bevel_depth=r;a.bevel_resolution=2;a.use_fill_caps=True
 s=a.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
 for p,v in zip(s.bezier_points,pts):p.co=v;p.handle_left_type=p.handle_right_type='AUTO'
 o=b.data.objects.new('Trim',a);S.collection.objects.link(o);finish(o,c)
def loft(c,rows,base):
 vs=[];faces=[];n=32
 for j,(y,w,z) in enumerate(rows):
  for i in range(n):
   a=i*2*m.pi/n;f=lambda v:m.copysign(abs(v)**.43,v)
   vs.append((w*f(m.cos(a)),y,base+(z-base)*(.5+.5*f(m.sin(a)))))
   if j:
    k=j*n+i;l=j*n+(i+1)%n;faces.append((k-n,k,l,l-n))
 faces.extend([tuple(range(n)),tuple(reversed(range(len(vs)-n,len(vs))))])
 a=b.data.meshes.new('Coachwork');a.from_pydata(vs,[],faces);o=b.data.objects.new('Body',a);S.collection.objects.link(o);finish(o,c)
 for p in a.polygons:p.use_smooth=True
 q=o.modifiers.new('Surface','SUBSURF');q.levels=2;q.render_levels=2
loft(white,[(-2.355,.68,.8),(-2.34,.84,.96),(-2.22,.95,1.03),(-1.89,.998,1.055),(-1.42,1,1.045),(-.74,.95,.989),(.35,.944,.973),(1.36,.998,.955),(1.91,.95,.857),(2.26,.866,.712),(2.35,.65,.625)],.205)
loft(glass,[(-1.945,.66,.96),(-1.62,.766,1.14),(-.91,.789,1.475),(-.43,.788,1.564),(.32,.782,1.55),(.73,.79,1.393),(1.39,.834,.97),(1.56,.67,.89)],.78)
box(black,(0,-2.267,.271),(1.62,.178,.167),.067)
box(black,(0,-2.345,.552),(.52,.035,.173))
box(rim,(0,-2.366,.552),(.47,.012,.126))
box(black,(0,2.282,.34),(1.46,.112,.127),.045)
parts={}
for s in (-1,1):
 def rail(c,pts,r):line(c,[(x*s,y,z) for x,y,z in pts],r)
 rail(white,[(.792,-1.92,.984),(.721,-1.34,1.244),(.655,-.71,1.464),(.655,.26,1.478),(.76,1.36,.92)],.058)
 rail(black,[(.812,-1.68,1.014),(.806,-.49,.985),(.82,.75,.954),(.796,1.3,.92)],.016)
 rail(black,[(.816,-.26,.952),(.807,-.27,1.226),(.707,-.31,1.472)],.039)
 rail(white,[(.785,.84,.994),(.96,.835,1.052)],.036)
 box(white,(1.012*s,.826,1.076),(.242,.21,.115),.055)
 box(black,(1.012*s,.724,1.065),(.205,.027,.083),.013)
 box(black,(s*.947,0,.235),(.073,2.32,.12),.035)
 for y in [-.92,.28]:box(rim,(s*.956,y,.832),(.026,.185,.032))
 for y in [-1.456,1.45]:
  old=set(S.objects)
  for rad,x,dep,col in [(.373,.89,.236,tire),(.267,1.012,.019,rim),(.237,1.026,.017,black),(.069,1.054,.022,rim)]:
   b.ops.mesh.primitive_cylinder_add(vertices=40,radius=rad,depth=dep,location=(s*x,y,.376),rotation=(0,m.pi/2,0));o=finish(b.context.object,col);q=o.modifiers.new('Lip','BEVEL');q.width=.019;q.segments=3
  for k in range(5):
   a=k*2*m.pi/5;o=box(rim,(1.04*s,y+.146*m.sin(a),.376+.146*m.cos(a)),(.024,.067,.208));o.rotation_euler.x=-a+.16
  o=box(black,(1.057*s,y+.146,.376),(.015,.186,.039));o.rotation_euler.x=-.17
  pivot=b.data.objects.new(('Front' if y>0 else 'Rear')+('_R' if s>0 else '_L'),None)
  wheels=set(S.objects)-old
  S.collection.objects.link(pivot);pivot.location=(s*.89,y,.376)
  for w in wheels:
   w.parent=pivot;w.location-=pivot.location
   parts[w.name]=pivot
  rail(white,[(.986,y-.427,.347),(1.001,y-.347,.619),(1.005,y,.793),(1.001,y+.347,.619),(.986,y+.427,.347)],.027)
 path=[(0,-2.353,.81),(.51,-2.348,.824),(.803,-2.297,.847),(.931,-2.179,.866),(.975,-1.934,.89)]
 rail(black,path,.054);rail(led,[(x*1.019,y-.042,z+.008) for x,y,z in path],.019)
 rail(led,[(.493,-2.369,.741),(.774,-2.339,.768),(.921,-2.244,.808)],.016)
 rail(black,[(0,-2.284,.973),(.63,-2.272,.966),(.861,-2.212,.946)],.017)
 rail(light,[(.419,2.334,.607),(.771,2.276,.649),(.913,2.054,.723)],.029)
 rail(led,[(.525,-2.369,.39),(.692,-2.35,.401)],.012)
b.context.view_layer.update()
b.ops.export_scene.gltf(filepath=os.path.abspath('outputs/Pearl.glb'),export_apply=True,export_format='GLB')
dg=b.context.evaluated_depsgraph_get()
open("work/wheel.bin","wb").close()
with open('work/model.bin','wb') as f:
 for ob in S.objects:
  if ob.type=='EMPTY':continue
  wh=parts.get(ob.name)
  if wh and wh.name!='Front_R':continue
  out=open('work/wheel.bin','ab') if wh else f
  ev=ob.evaluated_get(dg);a=ev.to_mesh();a.calc_loop_triangles();M=ev.matrix_world
  rgb=bytes(round(x*255) for x in ob.data.materials[0].diffuse_color[:3])
  for tri in a.loop_triangles:
   for i in tri.loops:
    x,y,z=(M@a.vertices[a.loops[i].vertex_index].co)-(wh.location if wh else Vector());u,v,w=M.to_3x3()@a.corner_normals[i].vector
    out.write(struct.pack('<hhhbbb',*[round(t*10000) for t in (x,z,-y)],*[round(t*127) for t in (u,w,-v)])+rgb)
  ev.to_mesh_clear()
  if wh:out.close()
box(material('Porcelain',(.53,.57,.62)),(0,0,-.061),(100,100,.12))
def aim(o):o.rotation_euler=(Vector((0,0,.75))-o.location).to_track_quat('-Z','Y').to_euler()
for pos,pow in [((-4,2,7),850),((4,-3,6),550)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=pow;o.data.shape='RECTANGLE';o.data.size=5;o.data.size_y=2;aim(o)
b.ops.object.camera_add(location=(4.55,-7.8,4.65));S.camera=b.context.object;S.camera.data.lens=52;aim(S.camera)
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('outputs/Pearl.blend'))
b.ops.render.render(write_still=True)
