// 먼 차: 매끈한 겉면 하나에 다섯 방향에서 찍어 둔 그림을 입힌다. 창, 등, 띠의 경계가 멀리서도 반듯하다
const far81=__FAR__,shells81=new Map()
function shell81(name,color,plain){
 const key=name+color+(plain||'');if(shells81.has(key))return shells81.get(key)
 const q=far81.cars[name],m=plain?new T.MeshLambertMaterial({color}):new T.MeshStandardMaterial({color,roughness:.55,envMapIntensity:1})
 m.onBeforeCompile=function(p,rr){
  T.Material.prototype.onBeforeCompile.call(this,p,rr);if(!plain){share77(p);AT77(p)}
  Object.assign(p.uniforms,{skin81:{value:maps77.far81},night75,box81:{value:new T.Vector4(...q.box)},rect81:{value:q.r.map(a=>new T.Vector4(a[0]/far81.w,a[1]/far81.h,a[2]/far81.w,a[3]/far81.h))}})
  p.vertexShader='varying vec3 raw81,dir81;\n'+p.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nraw81=position;dir81=normal;')
  p.fragmentShader='uniform sampler2D skin81;uniform float night75;uniform vec4 box81,rect81[5];varying vec3 raw81,dir81;vec3 mask81;\n'+(plain?'':world77+'\n')+p.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
   {vec3 a=abs(dir81);float along=(-raw81.z-box81.x)/(box81.y-box81.x),across=(raw81.x+box81.z)/(2.*box81.z),up=raw81.y/box81.w;vec2 uv;vec4 r;
    if(a.x>a.y*1.05&&a.x>=a.z){r=dir81.x>0.?rect81[0]:rect81[1];uv=vec2(along,up);}
    else if(a.y*1.05>=a.z*.80&&dir81.y>0.){r=rect81[2];uv=vec2(along,across);}
    else{r=dir81.z<0.?rect81[3]:rect81[4];uv=vec2(across,up);}
    uv=clamp(r.xy+clamp(uv,0.,1.)*r.zw,vec2(0.),vec2(1.));
    vec3 c=texture2D(skin81,uv).rgb;mask81=texture2D(skin81,uv+vec2(.5,0.)).rgb;c*=c*(.305306*c+.682171)+.012523;
    float glass=smoothstep(.22,.40,mask81.g)*(1.-smoothstep(.62,.80,mask81.g)),lamp=smoothstep(.62,.85,mask81.g);mask81=vec3(mask81.r,glass,lamp);
    diffuseColor.rgb=mix(c,c*diffuseColor.rgb,smoothstep(.3,.7,mask81.r));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.012,.015,.018),glass);}`)
  .replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\ntotalEmissiveRadiance+=diffuseColor.rgb*mask81.b*(.55+1.5*night75);')
  if(!plain)p.fragmentShader=p.fragmentShader.replace('#include <opaque_fragment>',`
   {vec3 v=normalize(cameraPosition-at77),n=inverseTransformDirection(normalize(vNormal),viewMatrix);float f0=mix(mix(.02,.085,smoothstep(.3,.7,mask81.r)),.10,mask81.g),f=f0+(1.-f0)*pow(1.-clamp(dot(v,n),0.,1.),5.)*max(mask81.r,mask81.g);
    outgoingLight=outgoingLight*(1.-f)+world77(at77,reflect(-v,n),1.8)*f;}
   #include <opaque_fragment>`)
 }
 m.customProgramCacheKey=()=>'shell81'+(plain||'');shells81.set(key,m);return m
}
