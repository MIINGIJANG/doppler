import bpy as b,os
from mathutils import Vector
s=b.context.scene
for o in s.objects:
 if o.type=='MESH' and o.dimensions.x>50:o.hide_render=True
s.camera.location=(0,-11.5,6.6)
s.camera.rotation_euler=(Vector((0,0,.7))-s.camera.location).to_track_quat('-Z','Y').to_euler()
s.camera.data.lens=86
s.render.resolution_x=s.render.resolution_y=480
s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
s.render.filepath=os.path.abspath('work/rear.png')
b.ops.render.render(write_still=True)
