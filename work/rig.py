from pathlib import Path
s=Path('work/car.py').read_text()
s=s.replace('for s in (-1,1):','parts={}\nfor s in (-1,1):').replace('  for rad,x,dep,col','  old=set(S.objects)\n  for rad,x,dep,col').replace('  rail(white,[(.986','''  pivot=b.data.objects.new(('Front' if y>0 else 'Rear')+('_R' if s>0 else '_L'),None)
  wheels=set(S.objects)-old
  S.collection.objects.link(pivot);pivot.location=(s*.89,y,.376)
  for w in wheels:
   w.parent=pivot;w.location-=pivot.location
   parts[w.name]=pivot
  rail(white,[(.986''')
s=s.replace('range(10)','range(5)').replace('a=k*m.pi/5','a=k*2*m.pi/5').replace('(.024,.04,.208)','(.024,.067,.208)').replace('  pivot=b.',"""  o=box(black,(1.057*s,y+.146,.376),(.015,.186,.039));o.rotation_euler.x=-.17
  pivot=b.""")
s=s.replace(' for ob in S.objects:',""" for ob in S.objects:
  if ob.type=='EMPTY':continue
  wh=parts.get(ob.name)
  if wh and wh.name!='Front_R':continue""").replace('  ev=ob.',"""  out=open('work/wheel.bin','ab') if wh else f
  ev=ob.""").replace('x,y,z=M@a.vertices[a.loops[i].vertex_index].co;', 'x,y,z=(M@a.vertices[a.loops[i].vertex_index].co)-(wh.location if wh else Vector());').replace('f.write(struct','out.write(struct').replace('  ev.to_mesh_clear()', '  ev.to_mesh_clear()\n  if wh:out.close()')
s=s.replace('with open(\'work/model.bin','open("work/wheel.bin","wb").close()\nwith open(\'work/model.bin')
Path('work/rigged.py').write_text(s)
