def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('const span=14.8,half=span*.5;', 'const span=14.45,half=span*.5;')
 sub('const trim=variety===1?0xdbcebc:0xeadfcf;', 'const trim=variety===1?0xd7cdbf:0xdce0df;')
 sub('0x6595ae:variety===3?0x47798d:0x65869b','0x65869b:variety===3?0x47798d:0x6595ae')
 sub('city.children[i].userData.streetZ=z;', '''const data=city.children[i].userData;
 if(j%2!==0&&!data.paving)data.wallTree={side:s,inner:s*x+1.16};
 data.streetZ=z;''')
 sub('color:0x8ebccc,roughness:.2,metalness:.015,transparent:true,opacity:.31','color:0x92cfe0,roughness:.31,metalness:.04,transparent:true,opacity:.16')
 sub('new T.Vector3(.16,3.26,.16)','new T.Vector3(.098,3.26,.105)')
 sub('const hidden=batch.userData.hidden','const lengths=batch.userData.lengths??=new Float32Array(records.length);\n  const hidden=batch.userData.hidden')
 sub('const omit=+(Math.abs(center-z)<halfGap+half && !(deck&&half===3.99));','''const paving=half===3.99;
   const length=paving&&cross&&!deck?Math.max(0,Math.min(m.elements[10],Math.abs(center-z)+m.elements[10]/2-7.6)):0;
   const omit=+(paving?(cross&&!deck&&length<.02):Math.abs(center-z)<(cross&&!deck?15.5:halfGap)+half);''')
 sub('if(omit===hidden[i]&&Math.abs(dx-shift[i])<1e-6)return;', '''if(omit===hidden[i]&&Math.abs(dx-shift[i])<1e-6&&Math.abs(length-lengths[i])<1e-5)return;
   lengths[i]=length;''')
 sub('streetMatrix.elements[12]+=dx;', '''streetMatrix.elements[12]+=dx;
   if(length){
    streetMatrix.elements[14]+=Math.sign(center-z)*(m.elements[10]-length)*.5;
    streetMatrix.elements[10]=length;
   }''')
 sub('corner+k*2.19,.04,11.48*s,4.42,.13','corner+k*2.19,.061,11.48*s,4.42,.13')
 sub(',.113,8.97*s',',.134,8.97*s')
 sub(',.113,8.02*s',',.134,8.02*s')
 sub('const wedges=[]','''const signalHeads56=junction.children.filter(o=>o.position.y>5&&Math.abs(o.position.z)>8);
 const signalFades56=new Map();
 function clearSight56(){
  for(const o of signalHeads56){
   const base=o.userData.signalMat??=o.material;
   const u=Math.max(0,Math.min(1,(cam.position.z-junction.position.z-o.position.z-6.8)/4));
   o.visible=u>0;
   if(!u||u===1){o.material=base;continue}
   const key=base.uuid+Math.sign(o.position.z);
   if(!signalFades56.has(key)){
    const m=base.clone();m.transparent=true;m.depthWrite=false;signalFades56.set(key,m)
   }
   o.material=signalFades56.get(key);o.material.opacity=u*u*(3-2*u)
  }
 }
const wedges=[]''')
 sub('junction.position.z=-rx','junction.position.z=-rx;if(junction.visible)clearSight56()')
 sub('tunnelSeams.push([x-side*.226,2.85,z,.016,4.08,.029]);','''tunnelSeams.push([x-side*.226,2.85,z,.016,4.08,.052],
 [x-side*.228,3.58,z,.025,.14,8],[x-side*.228,1.03,z,.025,.075,8],
 [x-side*.224,2.28,z+4,.016,2.5,.033]);''')
 sub('x-side*.238,.88,z+.48,.029,.082,.32','x-side*.259,.91,z+.48,.036,.124,.58')
 sub('0xc1c6c6,x-s*.193','0xcad4d7,x-s*.193')
 return s
