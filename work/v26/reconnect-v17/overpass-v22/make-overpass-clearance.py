from pathlib import Path
import hashlib,sys,subprocess
p=Path(sys.argv[1]);out=Path(sys.argv[2])
raw=p.read_bytes()
h=lambda x:hashlib.sha256(x).hexdigest()
assert h(raw)=='42b575746c383d70744b9853302ca8c27e24412d75d8cb1edeff30660695f869'
s=raw.decode()
a="""let lastStreetGap=Infinity, lastWallRight=null,lastWallLeft=null;
function streetOpening(cross,rx,scene){
 // Camera-relative crossing plus the recycled scenery origin leaves a fixed
 // local gap during a drive. Re-upload only changed instances, not the city.
 const gap=cross?Math.round((-rx-city.position.z)*20)/20:Infinity;"""
b="""let lastStreetGap=Infinity,lastStreetHalf=8.35,lastWallRight=null,lastWallLeft=null;
function streetOpening(cross,rx,scene,over){
 // Keep visual lots outside the actual bridge footprint, including their facades.
 // Camera-relative crossing plus the recycled scenery origin leaves a fixed local gap.
 const deck=over&&rx!=null?scene?.boxes?.find(b=>b.kind==='deck'):null;
 const offset=deck?scene.XI-(deck.x1+deck.x2)*.5:0;
 const halfGap=deck?(deck.x2-deck.x1)*.5+1.0:8.35;
 const gap=cross||deck?Math.round((offset-rx-city.position.z)*20)/20:Infinity;"""
edits=[
 (a,b),
 ("if(gap===lastStreetGap&&rEdge===lastWallRight&&lEdge===lastWallLeft)return;\n lastStreetGap=gap;lastWallRight=rEdge;lastWallLeft=lEdge;","if(gap===lastStreetGap&&halfGap===lastStreetHalf&&rEdge===lastWallRight&&lEdge===lastWallLeft)return;\n lastStreetGap=gap;lastStreetHalf=halfGap;lastWallRight=rEdge;lastWallLeft=lEdge;"),
 ("const omit=+(Math.abs(center-z)<8.35+half);","const omit=+(Math.abs(center-z)<halfGap+half);"),
 ("streetOpening(junction.visible,rx,ws)","streetOpening(junction.visible,rx,ws,over)")
]
for old,new in edits:
 assert s.count(old)==1
 s=s.replace(old,new,1)
orig=raw.decode()
assert orig.split('<script type=module>',1)[0]==s.split('<script type=module>',1)[0]
reverse=s
for old,new in edits[::-1]:reverse=reverse.replace(new,old,1)
assert reverse==orig
subprocess.run(['node','--input-type=module','--check'],input=s.split('<script type=module>',1)[1].split('</script>',1)[0].encode(),capture_output=True,check=True)
b=s.encode()
assert not out.exists() or out.read_bytes()==b
out.write_bytes(b)
print(h(b),len(b)-len(raw))
