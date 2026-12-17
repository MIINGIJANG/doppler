#!/usr/bin/env python3
"""Reconstruct exact approved-for-QA tunnel isolated candidate, without updating native or site."""
from hashlib import sha256
from pathlib import Path
import subprocess, sys
source, output=map(Path,sys.argv[1:3])
expected='4cafb50e560cb25e7c341d291627ed61928c7d5bcb9cd9b7c367957b2aa053fb'
candidate='38017910fafb39ad266193018f32928d96cb15665a14e9e173fe2409fa813e8e'
def H(b):return sha256(b).hexdigest()
raw=source.read_bytes();assert H(raw)==expected,H(raw)
s=raw.decode()
edits=[
('''const tunnelUnderside=7.06,tunnelWallTop=tunnelUnderside+.06;
box(tunnel,0x778798,-5.25,tunnelUnderside+.26,-10,22,.52,490)
for(let j=-28;j<30;j++){
 for(let side of [-1,1]){
 box(tunnel,0xeef4fc,-5.25+side*6,7,-8*j,.24,.09,6.7)
 }
}''',
'''const tunnelUnderside=7.06,tunnelWallTop=tunnelUnderside+.06;
box(tunnel,0x71747b,-5.25,tunnelUnderside+.26,-10,22,.52,490)
// Batches are local to the sealed tunnel. Equal eight-metre pitch matches its existing scrolling phase.
function tunnelBoxes(material,items){
 const batch=new T.InstancedMesh(cube,material,items.length)
 const transform=new T.Object3D();
 items.forEach(([x,y,z,w,h,l],i)=>{
  transform.position.set(x,y,z);transform.scale.set(w,h,l);transform.updateMatrix();batch.setMatrixAt(i,transform.matrix);
 });
 batch.instanceMatrix.needsUpdate=true;batch.computeBoundingSphere();tunnel.add(batch);
}
const tunnelFixtures=[],tunnelDiffusers=[],tunnelSeams=[],tunnelMarkers=[];
for(let j=-29;j<=31;j++)for(const side of [-1,1]){
 const z=-8*j,x=-5.25+side*11,rail=-5.25+side*6;
 tunnelFixtures.push([rail,6.98,z,.39,.17,4.70]);
 tunnelDiffusers.push([rail,6.876,z,.272,.043,4.37]);
 tunnelSeams.push([x-side*.226,2.85,z,.016,4.08,.029]);
 tunnelMarkers.push([x-side*.238,.88,z+.48,.029,.082,.32]);
}
tunnelBoxes(new T.MeshStandardMaterial({color:0x454f5a,roughness:.79}),tunnelFixtures);
tunnelBoxes(new T.MeshStandardMaterial({color:0xcac8ba,emissive:0xfff2d7,emissiveIntensity:1.34,roughness:.42}),tunnelDiffusers);
tunnelBoxes(new T.MeshStandardMaterial({color:0x737d89,roughness:.91}),tunnelSeams);
tunnelBoxes(new T.MeshStandardMaterial({color:0xdab87b,emissive:0xc88435,emissiveIntensity:.33,roughness:.8}),tunnelMarkers);
for(const end of [-255,235]){
 const face=end+Math.sign(-10-end)*.3;
 box(tunnel,0x626c76,-5.25,7.01,face,22,.40,.44);
 for(const side of [-1,1]){
  box(tunnel,0x626c76,-5.25+side*10.63,3.45,face,.61,6.93,.44);
 }
}'''),
('box(tunnel,0x8697ab,x,tunnelWallTop/2,-10,.35,tunnelWallTop,490)',
'''box(tunnel,0x9ba7b4,x,tunnelWallTop/2,-10,.35,tunnelWallTop,490)
box(tunnel,0xc1c6c6,x-s*.193,2.24,-10,.047,2.85,490)
box(tunnel,0x5b6570,x-s*.206,.43,-10,.085,.86,490)
box(tunnel,0x727982,x-s*.306,.112,-10,.282,.224,490)
box(tunnel,0x9fa5a7,x-s*.306,.229,-10,.304,.018,490)'''),
('box(tunnel,0xffe7a1,x-s*.23,5,z,.21,.17,4)\n',''),
]
for a,b in edits:
 assert s.count(a)==1,a
 s=s.replace(a,b,1)
buf=s.encode()
assert H(buf)==candidate,H(buf)
js=s.split('<script type=module>',1)[1].split('</script>',1)[0]
subprocess.run(['node','--input-type=module','--check'],input=js.encode(),check=True,capture_output=True)
assert not output.exists() or output.read_bytes()==buf, "candidate path already contains different code"
output.write_bytes(buf)
print("exact v19",H(raw),"exact candidate",H(buf))
