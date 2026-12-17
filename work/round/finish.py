from pathlib import Path as P
p=P('work/link');s=p.read_text()
a=s.index('for(let j=0;j<48');b=s.index('for(let s of [-1,1]){\nlet x=-5.25',a)
s=s[:a]+'''// Continuous tapered lane preview, limited to the stop bar.
const ribbonGeo=new T.PlaneGeometry(1,1,1,24)
const tint=[]
for(let i=0;i<=24;i++)for(let edge of [-1,1]){
 const v=i/24
 ribbonGeo.attributes.position.setXYZ(i*2+(edge>0?1:0),edge*(1.04-.19*v),0,-v)
 tint.push(.019,.254,.96,.87*(1-v)**1.55)
}
ribbonGeo.setAttribute('color',new T.Float32BufferAttribute(tint,4))
ribbonGeo.computeVertexNormals()
const ribbon=new T.Mesh(ribbonGeo,new T.MeshBasicMaterial({vertexColors:true,transparent:true,depthWrite:false,side:T.DoubleSide}))
ribbon.position.y=.042;route.add(ribbon)
''' +s[b:]
s=s.replace('junction.position.z=-rx','''junction.position.z=-rx
route.scale.z=junction.visible&&rx>0?Math.max(.01,Math.min(68,rx-11.08)):68''')
s=s.replace('const wedges=[]','''// Paint lane arrows on both approaches, with curb islands and tactile paving.
for(let s of [-1,1]){
 for(let x of [0,3.5,-3.5]){
  const u=s===1?x:-10.5+x
  box(junction,white,u,.025,19.55*s,.145,.007,2.38)
  for(let d of [-1,1])box(junction,white,u+d*.272,.025,18.72*s,.19,.008,1.195).rotation.y=s*d*.503
 }
 for(let k of [-1,1]){
  const corner=-5.25+11.08*k
  box(junction,0xd5dce1,corner+k*2.19,.04,11.48*s,4.42,.13,7.72)
  box(junction,0xe1c482,corner+k*.37,.113,8.97*s,.56,.024,2.2)
  box(junction,0xe1c482,corner+k*1.55,.113,8.02*s,2.32,.024,.47)
  for(let m of [-1,1]){
   const x=corner+2.34*k+m*.64,z=12.11*s
   box(junction,0x899599,x,.29,z,1.24,.58,1.23)
   mesh(junction,foliage,0x91aca7,x,.701,z).scale.set(.79,.53,.7)
  }
 }
}
const wedges=[]''')
s=s.replace('if(prev!==ws){blocks.clear();prev=ws','if(prev!==ws){for(const old of blocks.children)if(old.isInstancedMesh)old.dispose();blocks.clear();prev=ws')
a=s.index('}}\nfor(let o of blocks.children)');b=s.index('function place(',a)
s=s[:a]+'''}
if(ws?.boxes?.some(b=>b.kind==='bld')){
 const pools=new Map()
 for(const piece of blocks.children){
  const id=piece.material.uuid
  if(!pools.has(id))pools.set(id,[])
  piece.updateMatrix();pools.get(id).push(piece)
 }
 blocks.clear()
 for(const pieces of pools.values()){
  const set=new T.InstancedMesh(cube,pieces[0].material,pieces.length)
  pieces.forEach((piece,i)=>set.setMatrixAt(i,piece.matrix))
  set.receiveShadow=true;blocks.add(set)
 }
}
}
blocks.position.z=rx!=null?ws.XI-rx:0
''' +s[b:]
s=s.replace('rx!=null?ws.XI-rx:0','rx!=null&&ws?ws.XI-rx:0')
s=s.replace('let o=box(blocks,b.kind',"""if(b.kind==='bld'&&Math.abs(x)>85)continue
let o=box(blocks,b.kind""")
s=s.replace('if(b.kind===\'deck\'){',"""if(b.kind==='pier'){
box(blocks,0x8797a7,x,y-.425,z,w+1.3,.84,l+3.82)
box(blocks,0x748796,x,.31,z,w+.51,.62,l+.46)}
if(b.kind==='para'){
box(blocks,0x748896,x,b.z2+.077,z,w,.145,l+.06)}
if(b.kind==='deck'){""")
s=s.replace('const foliage=new','const foliage=new')
p.write_text(s)
p=P('work/reality_upgrade.py');s=p.read_text();s='\n'.join(l for l in s.splitlines() if "once('o.position.z<20" not in l)+'\n';p.write_text(s)
