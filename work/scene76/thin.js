const thinned76=new Map()
function thin76(geo){
 if(thinned76.has(geo))return thinned76.get(geo)
 const g=geo.clone(),p=g.attributes.position.array,n=p.length/12|0,I=[]
 for(let q=0;q<n;q+=2){const c=[0,1,2].map(a=>(p[q*12+a]+p[q*12+3+a]+p[q*12+6+a]+p[q*12+9+a])/4)
  for(let v=0;v<4;v++)for(let a=0;a<3;a++){const k=q*12+v*3+a;p[k]=c[a]+(p[k]-c[a])*1.42}
  I.push(q*4,q*4+1,q*4+2,q*4,q*4+2,q*4+3)}
 g.setIndex(I);thinned76.set(geo,g);return g
}
function prop75(name,x,y,z,o={}){for(const [g,geo] of Object.entries(kit75(name).near)){
 if(g==='leaf'){put75(geo,skins75[g],x,y,z,{...o,color:null,lod:'near'});put75(thin76(geo),skins75[g],x,y,z,{...o,color:null,lod:'far'});continue}
 put75(geo,skins75[g],x,y,z,g==='wall'?o:{...o,color:null})}}