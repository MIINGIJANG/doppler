if(b.kind==='para'){
 // Keep the acoustic parapet unchanged. Thin glass fits the visual curb.
 const side=Math.sign(z+ws.XI),railZ=z+side*.075
 o.scale.z=.058;o.scale.y=1.86
 o.position.set(x,b.z1+1.08,railZ)
 o.userData.deckDetail=true
 const sill=box(blocks,0xadbcc7,x,b.z1+.09,railZ,w,.18,.25)
 sill.userData.deckDetail=true
 const posts=new T.InstancedMesh(cube,glassEdge,80)
 const transform=new T.Matrix4()
 for(let i=0;i<80;i++){
   transform.makeScale(.052,1.89,.072)
   transform.setPosition(x+(i-39.5)*4.8,b.z1+1.08,railZ)
   posts.setMatrixAt(i,transform)
 }
 posts.renderOrder=7;posts.userData.deckDetail=true;blocks.add(posts)
 o.material=bridgeGlass;
