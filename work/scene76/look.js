// 개발판 76 · 차체와 유리에 비치는 거리, 노면 결, 빛 번짐.
const street76={meters:{value:0},night:{value:0},tun:{value:0},day:{value:1},wet:{value:0}}
// 반사 방향으로 길 양쪽 건물 면(터널이면 벽과 천장 등)을 찾아 그 자리의 색을 돌려준다. a는 비치는 정도다.
const mirror76=`
 varying vec3 at76;uniform float meters76,night76,tun76,day76;
 float h76(vec2 p){p=fract(p*vec2(.1031,.1130));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.y*31.);}
 vec4 street76(vec3 p,vec3 d){
  float s=d.x<0.?-1.:1.,x=-5.25+s*mix(18.6,10.9,tun76),k=(x-p.x)/(abs(d.x)<.02?.02*s:d.x);vec3 q=p+d*k;q.z-=meters76;
  if(tun76>.5){
   // 천장 아래 두 줄 등이 8m마다 흐른다
   float up=max(d.y,.03),kt=(7.1-p.y)/up;vec3 c=p+d*kt;c.z-=meters76;
   float row=exp(-pow((abs(c.x+5.25)-8.3)*.75,2.)),dash=smoothstep(.62,.30,abs(fract(c.z/8.)-.5)*2.-.12);
   float wall=step(q.y,3.7)*step(0.,q.y);
   vec3 col=vec3(.17,.155,.15)+vec3(.30,.27,.24)*wall+vec3(1.5,1.22,.86)*row*dash*step(.03,d.y);
   return vec4(col,.85);
  }
  float lot=floor(q.z/14.45),hgt=9.+22.*h76(vec2(lot,s*3.+9.)),in76=step(q.y,hgt)*step(0.,q.y);
  vec2 w=vec2(fract(q.z/2.4),fract(q.y/3.3)),id=vec2(floor(q.z/2.4),floor(q.y/3.3));
  float pane=step(.20,w.x)*step(w.x,.82)*step(.26,w.y)*step(w.y,.80),on=step(.52,h76(id+s*7.));
  vec3 wall=mix(vec3(.52,.44,.37),vec3(.60,.63,.66),h76(vec2(lot,s+4.)))*mix(.05,.62,day76);
  vec3 col=mix(wall,mix(vec3(.02,.03,.05),vec3(.15,.20,.26),day76)+vec3(1.25,.86,.46)*on*night76,pane);
  col=mix(col,vec3(.95,.70,.42)*night76+vec3(.24,.26,.28)*day76,step(q.y,3.4)*step(.12,fract(q.z/7.2)));
  float tree=smoothstep(2.4,1.2,length(vec2(fract(q.z/16.)*16.-8.,(q.y-4.2)*1.15)));
  col=mix(col,vec3(.10,.17,.06)*(.12+day76),tree);
  float lamp=smoothstep(1.1,.2,length(vec2(fract(q.z/16.+.5)*16.-8.,q.y-6.3)));
  return vec4(col+vec3(1.9,1.45,.9)*lamp*night76,max(in76*exp(-k*.011),max(tree*.8,lamp*night76)));
 }`
function reflect76(mat,f0,gain,key){
 mat.onBeforeCompile=function(p,q){
  T.Material.prototype.onBeforeCompile.call(this,p,q)
  Object.assign(p.uniforms,{meters76:street76.meters,night76:street76.night,tun76:street76.tun,day76:street76.day})
  p.vertexShader='varying vec3 at76;\n'+p.vertexShader.replace('world61=modelMatrix*world61;','world61=modelMatrix*world61;at76=world61.xyz;')
  p.fragmentShader=mirror76+'\n'+p.fragmentShader.replace('#include <opaque_fragment>',`
   {vec3 v76=normalize(cameraPosition-at76),n76=inverseTransformDirection(normalize(vNormal),viewMatrix),r76=reflect(-v76,n76);
    float f76=${f0}+(1.-${f0})*pow(1.-clamp(dot(v76,n76),0.,1.),5.);
    vec4 c76=street76(at76,r76);
    outgoingLight=mix(outgoingLight,c76.rgb*${gain},f76*c76.a*step(-.25,r76.y));}
   #include <opaque_fragment>`)
 }
 mat.customProgramCacheKey=()=>'reflect76'+key
 return mat
}
// 가까운 차는 어두운 틴팅 유리 너머로 실내가 보인다
const clear76=reflect76(new T.MeshStandardMaterial({color:0x0c1319,roughness:.05,envMapIntensity:1.25,vertexColors:true,transparent:true,opacity:.52}),'.10','.95','c')
reflect76(visualMats.glass,'.16','.95','g')
const cabin76=new T.MeshStandardMaterial({color:0xffffff,roughness:.75,vertexColors:true,envMapIntensity:1.1})
const led76=new T.MeshStandardMaterial({color:0x5a0a10,roughness:.3,emissive:0xff1a2c,emissiveIntensity:1.6})
// 빛 번짐: 장면을 아주 작게 줄여 밝은 곳만 남긴 뒤 다시 크게 겹친다. 큰 효과 버퍼가 없어 휴대폰에서도 가볍다.
const blooms76=typeof document.createElement('canvas').getContext('2d')?.filter==='string'||r.isWebGLRenderer?[8,20].map(k=>({k,c:document.createElement('canvas')})):[]
function bloom76(g,W,H,power){
 if(power<=.01||!r.domElement.getContext)return
 for(const b of blooms76){
  const w=Math.max(8,Math.round(W/b.k)),h=Math.max(8,Math.round(H/b.k)),x=b.x??=b.c.getContext('2d')
  if(b.c.width!==w||b.c.height!==h){b.c.width=w;b.c.height=h}
  x.globalCompositeOperation='copy';x.imageSmoothingQuality='high'
  x.drawImage(b===blooms76[0]?r.domElement:blooms76[0].c,0,0,w,h)
  // 같은 그림을 곱해 어두운 곳을 지운다
  if(b===blooms76[0]){x.globalCompositeOperation='multiply';x.drawImage(b.c,0,0);x.drawImage(b.c,0,0)}
 }
 g.save();g.globalCompositeOperation='lighter';g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high'
 g.globalAlpha=Math.min(1,power*.55);g.drawImage(blooms76[0].c,0,0,W,H)
 g.globalAlpha=Math.min(1,power*.75);g.drawImage(blooms76[1].c,0,0,W,H)
 g.restore()
}
