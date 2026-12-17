from pathlib import Path as P
def get(n):return P('work/preclay/'+n).read_text()
def save(n,s):P('work/'+n).write_text(s)
s=get('pearl')
s="""const wheelGeo=new T.LatheGeometry([[0,-.123],[.30,-.122],[.348,-.109],[.374,-.077],[.376,.061],[.37,.089],[.345,.113],[.288,.12],[.267,.107],[.245,.117],[.169,.125],[0,.13]].map(([r,h])=>new T.Vector2(r,h)),56)
wheelGeo.rotateZ(-Math.PI/2)
const wheelMat=new T.MeshStandardMaterial({color:0x444447,roughness:.84})
"""+s[s.index('function rig'):s.index('const pearlBody')]+s[s.index('// Diffuse horizon'):]
s=s.replace("wheel.name='wheel';","""const hub=new T.Mesh(new T.SphereGeometry(1,28,16),new T.MeshStandardMaterial({color:0xa7a098,roughness:.77}))
 hub.scale.set(.034,.255,.255);hub.position.x=.115;wheel.add(hub)
 const notch=mesh(wheel,new T.SphereGeometry(1,12,8),0x77726e,.143,.162,0);notch.scale.set(.006,.04,.015)
 wheel.name='wheel';""")
save('pearl',s)
s=get('link')
s="""const ego=car(white),fleet=[],amb=emergency('amb'),fire=emergency('fire'),police=emergency('police'),truck=clay('truck',0xc1bab1,[-3,2,3],.47,1.142)
fire.scale.set(1.12,1.19,1.28)
for(const obj of [ego,truck,amb,fire,police])casts(obj)
"""+s[s.index('const beacons=[]'):]
s=s.replace('car===police?1.7:2.86,car===police?0:2.25','car===police?1.56:2.73,car===police?.09:.38').replace('0x28496d,0xc8cfd5,0x354143,0xe7e4db','0x778897,0xb5b2aa,0x657477,0xd4c7b5')
save('link',s)
s=get('reality_upgrade.py')
s='\n'.join(l for l in s.splitlines() if not l.startswith("    once('new T.MeshStandardMaterial({vertexColors"))+'\n'
s=s[:s.index(" const dc=document")]+s[s.index("}''')",s.index(" const dc=document")):]
save('reality_upgrade.py',s)
