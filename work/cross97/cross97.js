// 교차로 모서리도 앞 거리와 같은 보도블록을 쓴다. 무늬가 늘어나지 않게 크기대로 되풀이한다
function pave97(x,y,z,w,h,l){
 const g=cube.clone(),p=g.attributes.position,n=g.attributes.normal,u=g.attributes.uv
 for(let i=0;i<p.count;i++)if(n.getY(i)>.5)u.setXY(i,(x+p.getX(i)*w)/7.52,(z+p.getZ(i)*l)/8);else u.setXY(i,.03,.03)
 const m=new T.Mesh(g,walk97);m.position.set(x,y,z);m.scale.set(w,h,l);m.receiveShadow=true;junction.add(m);return m
}
const walk97=paving75.clone();walk97.onBeforeCompile=paving75.onBeforeCompile;walk97.customProgramCacheKey=paving75.customProgramCacheKey
// 점자블록: 30cm 판마다 볼록한 점 여섯 줄
const dots97=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');g.fillStyle='#b98a22';g.fillRect(0,0,64,64);g.fillStyle='#8a6414';g.fillRect(0,0,64,2);g.fillRect(0,0,2,64);for(let i=0;i<5;i++)for(let j=0;j<5;j++){const x=9+i*12,y=9+j*12;g.fillStyle='#94701c';g.fillRect(x-3,y-3,8,8);g.fillStyle='#d3a43a';g.fillRect(x-3,y-4,6,8);g.fillRect(x-4,y-3,8,6)}
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=4;return new T.MeshStandardMaterial({map:t,roughness:.8})})()
function tactile97(x,y,z,w,l){
 const g=cube.clone(),p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,(p.getX(i)+.5)*w/.3,(p.getZ(i)+.5)*l/.3)
 const m=new T.Mesh(g,dots97);m.position.set(x,y,z);m.scale.set(w,.02,l);m.receiveShadow=true;junction.add(m)
}
const cast97=m=>!m.transparent&&m!==pane75&&m!==rail75
