/* 개발판 75 · Blender에서 만든 모델 묶음을 풀어 쓰는 부분 (work/model75) */
const kit75=(()=>{
 const head=__HEAD__,src=Uint8Array.from(atob('__DATA__'),c=>c.charCodeAt(0)),raw=new Uint8Array(head.size)
 // RFC 1951. 오래된 Safari에도 있는 기능만 쓴다.
 {let p=0,bit=0,hold=0,o=0
  const bits=n=>{while(bit<n){hold|=src[p++]<<bit;bit+=8}const v=hold&(1<<n)-1;hold>>>=n;bit-=n;return v}
  const table=L=>{const c=new Uint16Array(16),f=new Uint16Array(16),s=new Uint16Array(L.length);for(const l of L)c[l]++;c[0]=0;for(let i=1;i<16;i++)f[i]=f[i-1]+c[i-1];L.forEach((l,i)=>{if(l)s[f[l]++]=i});return {c,s}}
  const next=t=>{let code=0,first=0,at=0;for(let l=1;l<16;l++){code|=bits(1);const n=t.c[l];if(code-n<first)return t.s[at+code-first];at+=n;first=first+n<<1;code<<=1}throw Error('kit75')}
  const LB=[3,4,5,6,7,8,9,10,11,13,15,17,19,23,27,31,35,43,51,59,67,83,99,115,131,163,195,227,258],LX=[0,0,0,0,0,0,0,0,1,1,1,1,2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,0]
  const DB=[1,2,3,4,5,7,9,13,17,25,33,49,65,97,129,193,257,385,513,769,1025,1537,2049,3073,4097,6145,8193,12289,16385,24577],DX=[0,0,0,0,1,1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,11,12,12,13,13]
  for(let end=0;!end;){end=bits(1);const kind=bits(2)
   if(!kind){bit=hold=0;const n=src[p]|src[p+1]<<8;p+=4;raw.set(src.subarray(p,p+n),o);p+=n;o+=n;continue}
   let a,b
   if(kind===1){const L=[];for(let i=0;i<288;i++)L.push(i<144?8:i<256?9:i<280?7:8);a=table(L);b=table(Array(30).fill(5))}
   else{const nl=bits(5)+257,nd=bits(5)+1,nc=bits(4)+4,O=[16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15],C=Array(19).fill(0);for(let i=0;i<nc;i++)C[O[i]]=bits(3);const t=table(C),L=[]
    while(L.length<nl+nd){const s=next(t);if(s<16)L.push(s);else{const v=s===16?L.at(-1):0;let n=s===16?3+bits(2):s===17?3+bits(3):11+bits(7);while(n--)L.push(v)}}
    a=table(L.slice(0,nl));b=table(L.slice(nl))}
   for(let s;(s=next(a))!==256;){if(s<256){raw[o++]=s;continue}s-=257;let n=LB[s]+bits(LX[s]);const d=next(b);let q=o-DB[d]-bits(DX[d]);while(n--)raw[o++]=raw[q++]}
  }}
 const lin=new Float32Array(256);for(let i=0;i<256;i++){const v=i/255;lin[i]=v<=.04045?v/12.92:((v+.055)/1.055)**2.4}
 function geometry(d){
  const {n,i:m,lo,hi}=d,P=new Float32Array(n*3),N=new Int8Array(n*4),C=new Uint16Array(n*4),I=new Uint16Array(m);let k=d.at
  for(let a=0;a<3;a++){let v=0;const s=(hi[a]-lo[a])/65535;for(let i=0;i<n;i++){v=v+raw[k+i]+(raw[k+n+i]<<8)&65535;P[i*3+a]=lo[a]+v*s}k+=2*n}
  for(let a=0;a<3;a++){let v=0;for(let i=0;i<n;i++){v=v+raw[k+i]&255;N[i*4+a]=v<<24>>24}k+=n}
  for(let a=0;a<3;a++){let v=0;for(let i=0;i<n;i++){v=v+raw[k+i]&255;C[i*4+a]=lin[v]*65535}k+=n}
  let v=0;for(let i=0;i<m;i++){const z=raw[k+i]|raw[k+m+i]<<8;v+=z>>1^-(z&1);I[i]=v}
  for(let i=0;i<n;i++)C[i*4+3]=65535
  const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(N,4,true));g.setAttribute('color',new T.BufferAttribute(C,4,true));g.setIndex(new T.BufferAttribute(I,1));return g
 }
 const made=new Map()
 return name=>{if(made.has(name))return made.get(name);const h=head.models[name],near={},far={};for(const [k,d] of Object.entries(h.parts))(k.startsWith('far_')?far:near)[k.replace('far_','')]=geometry(d);const q={...h,near,far};made.set(name,q);return q}
})()
// 그림자만 드리우는 재질. 화면에는 아무것도 쓰지 않는다.
const ghost75=new T.MeshBasicMaterial({colorWrite:false,depthWrite:false})
const visualMats={
 glass:new T.MeshStandardMaterial({color:0x10171f,roughness:.07,metalness:.0,envMapIntensity:1.75,vertexColors:true}),
 detail:new T.MeshStandardMaterial({color:0xffffff,roughness:.52,metalness:.05,vertexColors:true}),
 ruby:new T.MeshStandardMaterial({color:0x8d0b1c,roughness:.2,emissive:0x9a0412,emissiveIntensity:.92,vertexColors:true}),
 head:new T.MeshStandardMaterial({color:0xf2f7fb,roughness:.18,emissive:0xdfefff,emissiveIntensity:.35}),
 ambulanceBeacon:new T.MeshStandardMaterial({color:0xb5101f,roughness:.22,emissive:0xb00310,emissiveIntensity:.38}),
 beaconBlue:new T.MeshStandardMaterial({color:0x1546c4,roughness:.22,emissive:0x0530c0,emissiveIntensity:.09})
}
const finishes=new Map()
function paint75(color){
 if(!finishes.has(color))finishes.set(color,new T.MeshPhysicalMaterial({color,roughness:.36,metalness:.12,clearcoat:1,clearcoatRoughness:.05,envMapIntensity:1.05,vertexColors:true}))
 return finishes.get(color)
}
const shadows75=new Map()
function shadowShape75(name){
 // 멀리서 쓰는 형상을 하나로 합쳐 그림자에 쓴다.
 if(!shadows75.has(name)){const P=[],I=[];for(const g of Object.values(kit75(name).far)){const o=P.length/3;P.push(...g.attributes.position.array);for(const i of g.index.array)I.push(i+o)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);shadows75.set(name,g)}
 return shadows75.get(name)
}
function vehicle75(name,color){
 const p=group(scene),k=kit75(name),near=[],far=[]
 p.userData.brakeLamp=visualMats.ruby.clone()
 const skin=g=>g==='paint'?paint75(color):g==='ruby'?p.userData.brakeLamp:g==='beacon'?visualMats.ambulanceBeacon:g==='blue'?visualMats.beaconBlue:visualMats[g]
 for(const [set,list,on] of [[k.near,near,true],[k.far,far,false]])for(const [g,geo] of Object.entries(set)){
  const m=new T.Mesh(geo,skin(g));m.name=(on?'visual-':'far-')+g;m.visible=on;m.userData.cosmeticShell=true;m.receiveShadow=g==='paint';p.add(m);list.push(m)
 }
 const s=new T.Mesh(shadowShape75(name),ghost75);s.name='shadow';p.add(s)
 const len={truck:9,bus:8.2,fire:7.8,amb:6}[name]??4.75,wide=k.W*2
 shade(p,wide*1.85,len*1.28);shade(p,wide*1.36,len*1.12)
 Object.assign(p.userData,{near75:near,far75:far,kind75:name,lamp75:k.beacon?[k.beacon,-k.by]:null,tyre75:name==='truck'||name==='bus'||name==='fire'?heavyWheel75:wheelGeo})
 const axles=name==='truck'?[-3,2,3]:[-k.front,-k.rear]
 return rig(p,axles,k.R,k.W-.125)
}
const pearl=()=>vehicle75('sedan',0xe9eef4),car=c=>vehicle75('sedan',c),crossover=c=>vehicle75('suv',c),hatch=c=>vehicle75('hatch',c)
const emergency=kind=>vehicle75(kind,kind==='fire'?0xc3121f:0xf1f4f7)
const wheelGeo=kit75('wheel').near.wheel,heavyWheel75=kit75('wheel_hd').near.wheel,farWheel45=kit75('wheel_far').near.wheel
const wheelMat=new T.MeshStandardMaterial({vertexColors:true,roughness:.42,metalness:.28,envMapIntensity:1.1})
