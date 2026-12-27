// 개발판 77 · 하늘 사진과 구운 재질을 푼다. 그림이 없는 시험 환경에서는 빈 그림으로 넘어간다.
const maps77={},src77=__MAPS__
for(const [k,o] of Object.entries({day:{c:1,sky:1},dusk:{c:1,sky:1},town:{sky:1},road:{c:1},road_n:{},lane:{},walk:{c:1},walk_n:{},leaf:{c:1,clamp:1}})){
 const t=maps77[k]=new T.Texture();if(o.c)t.colorSpace=T.SRGBColorSpace;t.wrapS=o.clamp?T.ClampToEdgeWrapping:T.RepeatWrapping;t.wrapT=o.sky||o.clamp?T.ClampToEdgeWrapping:T.RepeatWrapping
 if(o.sky){t.generateMipmaps=false;t.minFilter=T.LinearFilter}else t.anisotropy=Math.min(k==='leaf'?2:8,r.capabilities.getMaxAnisotropy())
}
const pics77={}
if(typeof Image==='function')await Promise.all(Object.entries(src77).map(async([k,u])=>{const i=new Image();i.src=u;await i.decode();pics77[k]=i;if(maps77[k]){maps77[k].image=i;maps77[k].needsUpdate=true}}))
function layers77(k,color){
 const n=512,t=new T.DataArrayTexture(new Uint8Array(n*n*16),n,n,4);t.format=T.RGBAFormat;if(color)t.colorSpace=T.SRGBColorSpace
 t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.anisotropy=Math.min(4,r.capabilities.getMaxAnisotropy())
 if(pics77[k]){const c=document.createElement('canvas');c.width=n;c.height=n*4;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(pics77[k],0,0);t.image.data.set(x.getImageData(0,0,n,n*4).data)}
 t.needsUpdate=true;return t
}
const wall77=layers77('wall',true),wallN77=layers77('wall_n',false)
// 필름처럼 밝은 곳은 부드럽게 눌리고 어두운 곳은 깊게 가라앉는 색 보정
T.ShaderChunk.tonemapping_pars_fragment=T.ShaderChunk.tonemapping_pars_fragment.replace('vec3 CustomToneMapping( vec3 color ) { return color; }',`vec3 CustomToneMapping( vec3 color ) {
 color*=toneMappingExposure;
 float l=dot(color,vec3(.2126,.7152,.0722));color=mix(vec3(l),color,.94);
 vec3 a=(color*(2.51*color+.03))/(color*(2.43*color+.59)+.14);
 a=mix(a,a*a*(3.-2.*a),.12);
 return clamp(a*mix(vec3(.985,1.,1.02),vec3(1.012,1.,.982),smoothstep(.05,.75,l)),0.,1.);
}`)
r.toneMapping=T.CustomToneMapping;r.toneMappingExposure=.86
const u77={sky77:{value:maps77.day},strip77:{value:null},turn77:{value:.5},photo77:{value:1},top77:{value:new T.Color(0x3b86d2)},low77:{value:new T.Color(0xd9e9f6)},gain77:{value:1},sun77:{value:new T.Vector4(0,1,0,1)},
 road77:{value:maps77.road},roadN77:{value:maps77.road_n},lane77:{value:maps77.lane},wall77:{value:wall77},wallN77:{value:wallN77},town77:{value:maps77.town}}
const mode77=['day','dusk','night']
