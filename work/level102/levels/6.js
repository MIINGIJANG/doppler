// LEVEL 6 · 하늘과 구름
// 부피가 있는 구름을 미리 계산해 구운 하늘(sky/bake.mjs)로 바꾼다. 낮, 노을, 비, 밤이 저마다 다른 하늘이고 구름은 아주 천천히 흐른다.
// 차와 유리, 물웅덩이에도 같은 하늘이 비치고, 구름 그림자가 도시 위를 지나간다. 멀리 보이는 산과 전망 탑은 그대로다.
{
 const sheets={}
 for(const k of ['dusk','rain'])sheets[k]={front:level102.tool.picture(k+'_front'),all:level102.tool.picture(k+'_all',{wrapS:T.RepeatWrapping})}
 const front={value:sheets.dusk.front},drift={value:0},shade={value:new T.Vector4()},disc={value:new T.Vector4()}
 const old=sky62.material,s=old.fragmentShader,a=s.indexOf(' vec3 c=mix(horizon,zenith,'),b=s.indexOf(' // 분지를 두른 산');if(a<0||b<a)throw Error('LEVEL 6: sky')
 let body=s.slice(0,a)+`
 vec3 c;{float az=atan(d.x,-d.z)*57.29578,el=asin(clamp(d.y,-1.,1.))*57.29578;az+=drift7*el*(1.-smoothstep(30.,60.,abs(az)));
  c=skyAt77(vec3(sin(radians(az))*cos(radians(el)),d.y,-cos(radians(az))*cos(radians(el))));
  float in7=smoothstep(56.,48.,abs(az))*smoothstep(42.,36.,el);if(in7>0.)c=mix(c,texture2D(front7,vec2((az+56.)/112.,clamp(el/42.,.002,.998))).rgb,in7);
  // 별: 구름이 없는 어두운 곳에만
  if(night75>1.&&d.y>.10){vec2 q=d.xz/(d.y+.3)*62.;float h=hash75(floor(q)),dark=1.-smoothstep(.012,.035,dot(c,vec3(.33)));c+=vec3(.85,.9,1.)*step(.985,h)*smoothstep(.30,.0,length(fract(q)-.5))*(h-.985)*60.*dark*smoothstep(.10,.3,d.y);}
 }
 `+s.slice(b)
 const cut=' c+=strength*vec3(1.,.68,.3)*(';if(body.split(cut).length!==2)throw Error('LEVEL 6: sun')
 body=body.replace(cut,' c+=disc7.rgb*(.5*pow(a,900.)+.22*pow(a,90.))*step(0.,d.y);c+=0.*strength*(')
 const fresh=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{...old.uniforms,front7:front,drift7:drift,disc7:disc},vertexShader:old.vertexShader,fragmentShader:'uniform sampler2D front7;uniform float drift7;uniform vec4 disc7;\n'+body})
 const dome=new T.Mesh(sky62.geometry,fresh);dome.frustumCulled=false;dome.renderOrder=sky62.renderOrder;dome.visible=false;scene.add(dome)
 // 구름 그림자: 해가 있을 때만, 넓고 부드럽게
 level102.tool.every(p=>{
  const at='return mix(1.,s/12.,power*smoothstep(0.,.05,min(e.x,e.y)));'
  if(!p.fragmentShader.includes(at))return
  p.fragmentShader=`uniform vec4 shade7;float puff7(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);vec4 h=fract(sin(vec4(dot(i,vec2(12.9,78.2)),dot(i+vec2(1,0),vec2(12.9,78.2)),dot(i+vec2(0,1),vec2(12.9,78.2)),dot(i+1.,vec2(12.9,78.2))))*437.5);return mix(mix(h.x,h.y,f.x),mix(h.z,h.w,f.x),f.y);}\n`+p.fragmentShader
  p.fragmentShader=p.fragmentShader.replace(at,()=>`if(shade7.z>0.){vec2 q=(c.xy+shade7.xy)/span103.xy;s*=1.-shade7.z*smoothstep(.56,.74,puff7(q/46.)*.7+puff7(q/17.+5.)*.3);}
   `+at)
 },{shade7:shade})
 const ax=new T.Vector3(),ay=new T.Vector3(),az=new T.Vector3()
 level102.add(6,{
  on(){dome.visible=true},
  off(){dome.visible=false;sky62.visible=true},
  frame(t,at){
   sky62.visible=false
   const kind=at.rain?'rain':'dusk',q=sheets[kind];front.value=q.front;u77.sky77.value=q.all;u77.photo77.value=1;u77.turn77.value=.66;u77.gain77.value=1
   drift.value=.012*Math.sin(at.meters*.0007)+time76.value*.0004
   // 구름 그림자는 도시에 붙어 흐른다: 그림자판에서 도시가 움직인 만큼 무늬를 민다
   const c=sun.shadow.camera;ax.set(0,1,0).cross(az.subVectors(sun.position,sun.target.position).normalize()).normalize();ay.crossVectors(az,ax)
   shade.value.set((ax.dot(sun.target.position)-ax.z*at.meters)/(c.right-c.left),(ay.dot(sun.target.position)-ay.z*at.meters)/(c.top-c.bottom),kind==='dusk'?.38:0,0)
   disc.value.set(...(kind==='dusk'?[1.5,.85,.4]:[0,0,0]),0)
  }
 })
}
