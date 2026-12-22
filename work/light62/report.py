from pathlib import Path
from PIL import Image
d=Path(__file__).parent
s=Path('outputs/Doppler-v24-3D.html').read_text()
assert s==Path('work/v26/v26.html').read_text()
assert s.split('<script type=module>')[0]==(d/'before.html').read_text().split('<script type=module>')[0]
# Sagitta bound for the road and the full-width plane over all distance phases:
# d^2/(1+d/150) has second derivative at most 2, incl. the zero extension at the camera.
assert .00039*((700/192)**2+(490/128)**2)/4<.12
pair=Image.new('RGB',(4*320,2*250),'#18253b')
for row,name in enumerate(['before','final']):
 for col,t in enumerate([1,6,12,15]):
  im=Image.open(d/f'{name}{t}.jpg')
  im.thumbnail((316,246))
  pair.paste(im,(col*320+(320-im.width)//2,row*250+(250-im.height)//2))
  if row:
   px=list(im.getdata());assert sum(b>r+35 and b>g+12 for r,g,b in px)>100,t
pair.save('outputs/Overpass-62.jpg',quality=94)
light=Image.new('RGB',(3*726-6,3*371-6),'#18253b')
for i,k in enumerate([0,1,2,3,4,5,12,13,14]):
 light.paste(Image.open(d/f'lights{k}.jpg'),((i%3)*726,(i//3)*371))
light.save('outputs/Light-62.jpg',quality=94)
