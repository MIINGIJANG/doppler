const tunnelWallTop=3.72,amber60=new T.Color(0xffbc71),bounce60=new T.Color(0xc58658),haze60=new T.Color(0xb19273),deep60=new T.Color(0x392b28)
{
 // Elliptical crown, cast joints and baked pools of sodium light, all on one indexed shell.
 const v=[],colors=[],idx=[],n=64,zs=[-255]
 for(let z=-252;z<235;z+=8)zs.push(z-.07,z-.035,z+.035,z+.07,z+1,z+2,z+3,z+3.55,z+4,z+4.45,z+5,z+6,z+7)
 while(zs.at(-1)>=235)zs.pop()
 zs.push(235)
 const dark=new T.Color(0x45382e),glow=new T.Color(0xff9b32),tmp=new T.Color(),c=new T.Color()
 for(let j=0;j<zs.length;j++){
  const z=zs[j],dz=z-8*Math.round(z/8),joint=Math.abs(dz)>3.96
  for(let i=0;i<=n;i++){
   const a=Math.PI*(i/n-.5),sa=Math.sin(a),ca=Math.cos(a)
   const x=10.81*sa,y=3.69+5.89*ca
   v.push(-5.25+x,y,z)
   const u=(Math.abs(a)-.897)*8
   const pool=Math.exp(-u*u*.24-dz*dz*.38)
   c.copy(dark).multiplyScalar(.63+.75*Math.abs(sa)).add(tmp.copy(glow).multiplyScalar(.043+.38*pool+1.42*pool**7))
   if(joint)c.multiplyScalar(.44)
   colors.push(c.r,c.g,c.b)
   if(j&&i){const b=j*(n+1)+i;idx.push(b-n-2,b-1,b,b-n-2,b,b-n-1)}
  }
 }
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(v,3))
 geo.setAttribute('color',new T.Float32BufferAttribute(colors,3))
 geo.setIndex(idx)
 tunnel.add(new T.Mesh(geo,new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide})))
}
