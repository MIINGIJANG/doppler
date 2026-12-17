from pathlib import Path

def upgrade(html):
    def once(old,new):
        nonlocal html
        if html.count(old)!=1:
            raise ValueError('Expected one patch anchor: '+old[:130]+' found '+str(html.count(old)))
        html=html.replace(old,new,1)

    # Render-only adapter. The audio and classifier script are not replaced.
    once('const list=quiet?[]:live?(G.cars?carsAt(G,t,cr&&!over):[]):tv==null?idleCars():[];', '''const list=quiet?[]:live?(G.cars?carsAt(G,t,cr&&!over):[]):tv==null?idleCars():[];
        const paths=live?{key:G,ego:(u)=>[G.myX(u),G.yMe?G.yMe(u):0],emergency:G.pos}:null;''')
    once('target,h,list,truck,VT,traffic:live?G.cars:null,','target,h,list,truck,VT,paths,traffic:live?G.cars:null,')
    once('const p=live&&G.pos?G.pos(t):null, h=p?(head(G.pos,t)||[G.dir<0?-1:1,0]):null;','const p=live&&G.pos?G.pos(t):null, h=p?(head(G.pos,t)||head(G.pos,Math.max(0,t-.30))||head(G.pos,Math.max(0,t-.65))||[G.dir<0?-1:1,0]):null;')
    once('scene.add(new T.HemisphereLight(0xffffff,0xbac1ca,2.26))','const ambient=new T.HemisphereLight(0xffffff,0xbac1ca,2.26);scene.add(ambient)')
    once('wheel.name=\'wheel\';wheel.position.set(s*track,radius,z)\n wheel.scale.set(s*radius/.376,radius/.376,radius/.376)\n wheel.userData.radius=radius;o.add(wheel)', '''const mount=new T.Group(), spin=new T.Group()
 mount.name='wheel';mount.position.set(s*track,radius,z)
 wheel.scale.set(s*radius/.376,radius/.376,radius/.376)
 spin.add(wheel);mount.add(spin)
 mount.userData.radius=radius;mount.userData.spin=spin;o.add(mount)''')
    once('for(const w of o.children)if(w.name===\'wheel\')w.rotation.x=-(meters/w.userData.radius)%(2*Math.PI)', '''// Forward is local -Z: tread at ground travels along +Z to cancel the car's travel.
 const signed=Number.isFinite(meters)?meters:0;
 for(const w of o.children)if(w.name==='wheel'){
   w.userData.spin.rotation.x=-(signed/(w.userData.radius*Math.abs(o.scale.z||1)))%(2*Math.PI)
 }''')
    once('new T.MeshStandardMaterial({vertexColors:true,roughness:.22,metalness:.26})','new T.MeshPhysicalMaterial({vertexColors:true,roughness:.25,metalness:.28,clearcoat:.78,clearcoatRoughness:.24})')
    once('asphalt.receiveShadow=true','''asphalt.receiveShadow=true
const oldRoad=asphalt.material;
let duskRoad=oldRoad, duskSky=new T.Color(0xb49cad);
let dayEnv=null;const getDayEnv=()=>{if(dayEnv===null)dayEnv=scene.environment||false;return dayEnv||null};
if(r.isWebGLRenderer){
 const c=document.createElement('canvas');c.width=256;c.height=256;const x=c.getContext('2d');
 const pixels=x.createImageData(256,256);let seed=123085;
 for(let i=0;i<pixels.data.length;i+=4){seed=(1664525*seed+1013904223)>>>0;let v=134+(seed>>>28);
 pixels.data[i]=v;pixels.data[i+1]=v+2;pixels.data[i+2]=v+8;pixels.data[i+3]=255}
 x.putImageData(pixels,0,0);const tex=new T.CanvasTexture(c);tex.colorSpace=T.SRGBColorSpace;
 tex.wrapS=tex.wrapT=T.RepeatWrapping;tex.repeat.set(6,82);tex.anisotropy=Math.min(8,r.capabilities.getMaxAnisotropy());
 duskRoad=new T.MeshStandardMaterial({color:0x929cb3,map:tex,bumpMap:tex,bumpScale:.011,roughness:.78,metalness:.05});
 const sky=document.createElement('canvas');sky.width=768;sky.height=384;const g=sky.getContext('2d');
 const grad=g.createLinearGradient(0,0,0,384);
 for(const [p,col] of [[0,'#273954'],[.32,'#666987'],[.44,'#ab8b9c'],[.51,'#efad86'],[.56,'#8a778b'],[.74,'#42495b'],[1,'#252d42']])grad.addColorStop(p,col);
 g.fillStyle=grad;g.fillRect(0,0,768,384);
 let n=2931;const rng=()=>((n=(n*1664525+1013904223)>>>0)/4294967296);
 for(let i=0;i<43;i++){
  const x=rng()*768,y=85+rng()*99,rx=46+rng()*126,ry=4+rng()*14;
  g.save();g.translate(x,y);g.scale(rx,ry);const a=g.createRadialGradient(0,0,.03,0,0,1);
  a.addColorStop(0,i%3?'rgba(66,67,99,.17)':'rgba(255,176,160,.21)');a.addColorStop(1,'rgba(136,117,139,0)');
  g.fillStyle=a;g.fillRect(-1,-1,2,2);g.restore();
 }
 const a=g.createRadialGradient(181,186,0,181,186,65);a.addColorStop(0,'#ffdfa5');a.addColorStop(.1,'rgba(255,188,118,.52)');a.addColorStop(1,'rgba(255,166,100,0)');g.fillStyle=a;g.fillRect(116,121,130,130);
 duskSky=new T.CanvasTexture(sky);duskSky.colorSpace=T.SRGBColorSpace;duskSky.mapping=T.EquirectangularReflectionMapping;
 const dc=document.createElement('canvas');dc.width=256;dc.height=80;const dt=dc.getContext('2d');
 dt.font='bold 52px system-ui';dt.textAlign='center';dt.textBaseline='middle';dt.fillStyle='#a52331';dt.fillText('119  구급대',128,41);
 const label=new T.CanvasTexture(dc);label.colorSpace=T.SRGBColorSpace;
 for(const side of [-1,1]){
   const m=new T.Mesh(new T.PlaneGeometry(1.05,.30),new T.MeshBasicMaterial({map:label,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2}));
   m.position.set(side*1.070,2.25,1.46);m.rotation.y=side*Math.PI/2;amb.add(m);
 }
}''')
    once("let inspect=false\nconst btn=",'''let inspect=false, dusk=true, lastDuskMode=null;
// Cache deterministic traveled arc length in absolute simulation space, independent of camera, frame rate and seek direction.
const odoCache=new WeakMap();
function odometer(owner,id,t,path){
 if(!owner||!path||!Number.isFinite(t)||t<=0)return 0;
 let maps=odoCache.get(owner);if(!maps){maps=new Map();odoCache.set(owner,maps)}
 let s=maps.get(id);
 if(!s){s={p:path(0),met:[0]};maps.set(id,s)}
 const hz=48,q=Math.min(3600,t)*hz,i=Math.floor(q);
 while(s.met.length<=i+1){
  const p=path(s.met.length/hz);
  const dx=p[0]-s.p[0],dy=p[1]-s.p[1],dz=(p[2]??0)-(s.p[2]??0);
  s.met.push(s.met[s.met.length-1]+Math.hypot(dx,dy,dz));s.p=p;
 }
 return s.met[i]+(q-i)*(s.met[i+1]-s.met[i]);
}
const worldCenter=new T.Vector3(), eyeOffset=new T.Vector3(), cameraAhead=new T.Vector3();
const sceneMode=document.getElementById?.('driveLight');
if(sceneMode){sceneMode.onclick=()=>{dusk=!dusk;sceneMode.textContent=dusk?'조명: 노을':'조명: 주간';sceneMode.setAttribute('aria-pressed',String(dusk));globalThis.refreshDrive?.()}}
const btn=''')
    once('speed=60,traffic=null})=>','speed=60,traffic=null,paths=null})=>')
    once('''cam.fov=39+Math.max(0,1.1-a)*16;cam.updateProjectionMatrix()}
let back=10.35+Math.max(0,1/a-1)*3.8
cam.position.set(0,over?5.05:5.75,back);cam.lookAt(0,.18,-3.55)
if(inspect){let f=Math.max(1, .69/(a*Math.tan(cam.fov*Math.PI/360))/1.75);cam.position.set(4.38*f,3.08*f+.54,5.76*f);cam.lookAt(0,.72,0)}
roll(ego,mx)
sun.intensity=tun?.48:1.52;scene.fog.color.setHex(tun?0x8697ab:0xf7f8fa)''','''cam.fov=Math.min(57,44+Math.max(0,1-a)*15);cam.updateProjectionMatrix()}
const compact=Math.max(0,1/Math.max(a,.38)-1), yaw=0;
// Fixed lane reference for display only. Physical paths still drive audio and wheel travel.
const rootX=0;
ego.position.x=rootX;ego.rotation.y=yaw;route.position.x=rootX;
const back=over?8.9+compact*2.1:10.4+compact*2.55;
worldCenter.set(rootX,0,0);
eyeOffset.set(Math.sin(yaw)*back,(over?5.0:7.8)+compact*.31,Math.cos(yaw)*back).add(worldCenter);
cameraAhead.set(-Math.sin(yaw)*6.18,(over?.30:.53),-Math.cos(yaw)*6.18).add(worldCenter);
const driveZoom=inspect?1:.91;if(cam.zoom!==driveZoom){cam.zoom=driveZoom;cam.updateProjectionMatrix()}
cam.position.copy(eyeOffset);cam.lookAt(cameraAhead);
if(inspect){
 const spread=1+compact*.20;
 cam.position.set(rootX,3.9*spread,6.6*spread);cam.lookAt(rootX,.74,-.15)
}
roll(ego,paths?.ego?odometer(paths.key,'ego',t,paths.ego):mx)
const useDusk=dusk&&!tun
if(lastDuskMode!==useDusk){
 const base=getDayEnv();scene.background=useDusk?duskSky:new T.Color(0x79bdf2)
 scene.environment=useDusk&&duskSky.isTexture?duskSky:base
 asphalt.material=useDusk?duskRoad:oldRoad
 if(!crossingPavement.userData.night){
  const night=duskRoad.clone()
  if(night.map){night.map=duskRoad.map.clone();night.map.repeat.set(47,3);night.map.needsUpdate=true;night.bumpMap=night.map}
  crossingPavement.userData.night=night
 }
 crossingPavement.material=useDusk?crossingPavement.userData.night:oldRoad
 for(const key of [0x6595ae,0x47798d,0x6092a8,0x42687b,0x65869b]){
  const pane=mats.get(key);if(!pane)continue
  pane.roughness=.23;pane.metalness=.35
  pane.emissive.setHex(useDusk?(key===0x42687b||key===0x65869b?0xffa049:0x91492c):0x000000)
  pane.emissiveIntensity=useDusk?.32:0
 }
 sun.color.setHex(useDusk?0xffbb76:0xffefcf)
 ambient.color.setHex(useDusk?0xb6ceff:0xdcefff)
 ambient.groundColor.setHex(useDusk?0x997676:0xcdbba4)
 lastDuskMode=useDusk
}
sun.intensity=tun?.48:useDusk?2.32:1.88;ambient.intensity=useDusk?1.89:2.12
scene.fog.color.setHex(tun?0x8697ab:useDusk?0xe3a582:0xc0e2f8)''')
    once('ground.position.x=0;ego.rotation.y=psi*.085;ego.position.x=-.09*my','ground.position.x=0;')
    once('place(obj,x,q.y,q.h);roll(obj,(x+mx)*q.h[0]/obj.scale.z)','''place(obj,x,q.y,q.h)
const trafficSign=q.s===-1||q.s===1?q.s:(q.h[0]<0?-1:1)
roll(obj,(q.x-(Number.isFinite(q.x0)?q.x0:0))*trafficSign)''')
    once('roll(ev,((mx+target[0])*h[0]+(target[1]+my)*h[1])/ev.scale.z)','''roll(ev,paths?.emergency?odometer(paths.key,'emergency',t,paths.emergency):((mx+target[0])*h[0]+(target[1]+my)*h[1]))''')
    once('wedges.forEach((o,i)=>{o.visible','wedges.forEach((o,i)=>{o.position.x=rootX;o.visible')
    once("let w=g.measureText(text).width+34,y=W<435?70:21","let w=Math.min(W-20,g.measureText(text).width+34),y=W<470?73:23")
    once("const label=inspect?'주행 시점':'차량 확대'","const label=inspect?'리얼리티뷰':'차량 확대'")
    once("tools.id='driveTools';tools.append(badge,runBtn,wide);cv.parentNode.appendChild(tools)",'''const light=document.createElement('button');light.id='driveLight';light.textContent='조명: 노을';light.setAttribute('aria-pressed','true')
  tools.id='driveTools';tools.append(badge,runBtn,wide,light);cv.parentNode.appendChild(tools)''')
    once("  function render(r, tv) {", """  let roadPending=true;
  globalThis.refreshDrive=()=>render(last.r,last.tv);
  function render(r, tv) {
    if(roadPending && !globalThis.dopplerGL && globalThis.useGL!==false)return;""")
    once("    card(NOPOP ? null : ADV);","""    if(roadPending){cv.classList.add('road-ready');roadPending=false}
    card(NOPOP ? null : ADV);""")
    once("  globalThis.pearlFallback=(err)=>{","  globalThis.pearlFallback=(err)=>{globalThis.useGL=false;requestAnimationFrame(()=>globalThis.refreshDrive?.());")
    once("#view3d{position:absolute;", "#view3d:not(.road-ready){visibility:hidden}#view3d{position:absolute;")
    once('globalThis.dopplerGL({g,W,H,dpr,mx','globalThis.dopplerGL({g,W,H,dpr,behind,mx')
    once('globalThis.dopplerGL=({g,W,H,dpr,mx','const rear=new T.PerspectiveCamera(12,4,.15,265);\nglobalThis.dopplerGL=({g,W,H,dpr,behind=false,mx')
    once('        return behind;\n      }catch(err)', '        return false;\n      }catch(err)')
    once('function place(o,x,y,dir,z=0){','const rearSet=new Set();function place(o,x,y,dir,z=0){if(behind&&x<=-7)rearSet.add(o);')
    html=html.replace(',-105,',',-10,').replace(',290)',',490)').replace('l=290;z=-105','l=490;z=-10')
    html=html.replace('let j=-3;j<30;j++','let j=-28;j<30;j++')
    once('city.add(batch)','city.add(batch);const backRow=batch.clone();backRow.position.z=512;city.add(backRow)')
    once('if(result?.detected){\n const best=',Path('work/mirror.js').read_text()+'if(result?.detected){\n const best=')
    once('y=W<470?73:23','y=behind?(W<480?66:13)+Math.round(Math.min(356,W*.62,Math.max(125,W-205))*.24)+12:W<470?73:23')
    return html
