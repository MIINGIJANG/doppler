from pathlib import Path
import sys,hashlib,subprocess
p=Path(sys.argv[1]);out=Path(sys.argv[2])
raw=p.read_bytes()
H=lambda b:hashlib.sha256(b).hexdigest()
assert H(raw)=="aa9bfe94f7915449396948b80053c4e34dc42851c116c5c60fba0237fe6e2e1c"
orig=raw.decode()
a="const ground=group(scene),city=group(ground),marks=group(ground),blocks=group(ground),junction=group(ground),tunnel=group(ground)"
b=a+"""
// Clearing the overpass lots exposes ground outside the narrow street slabs.
const bridgeGround=mesh(ground,new T.PlaneGeometry(1,1),0xd3c8b8,-5.25,-.055,-15)
bridgeGround.rotation.x=-Math.PI/2
bridgeGround.scale.set(640,700,1)
bridgeGround.receiveShadow=true
bridgeGround.visible=false"""
c="city.visible=!tun;tunnel.visible=!!tun;streetOpening(junction.visible,rx,ws,over)"
d="bridgeGround.visible=!!(over&&rx!=null&&!tun)\n"+c
edits=[(a,b),(c,d)]
s=orig
for old,new in edits:
 assert s.count(old)==1
 s=s.replace(old,new,1)
r=s
for old,new in edits[::-1]:r=r.replace(new,old,1)
assert r==orig and orig.split('<script type=module>',1)[0]==s.split('<script type=module>',1)[0]
subprocess.run(['node','--input-type=module','--check'],input=s.split('<script type=module>',1)[1].split('</script>',1)[0].encode(),capture_output=True,check=True)
content=s.encode()
assert not out.exists() or out.read_bytes()==content
out.write_bytes(content)
print(H(content),len(content)-len(raw))
