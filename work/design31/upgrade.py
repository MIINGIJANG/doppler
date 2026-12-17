from pathlib import Path
D=Path(__file__).resolve().parent
def render(s):
 def sub(a,b,count=1):
  nonlocal s
  assert s.count(a)==count,(a[:100],s.count(a))
  s=s.replace(a,b)
 def read(k):return (D/k).read_text()
 sub('</style>\n</head>',read('view.css')+'\n</style>\n</head>')
 sub('<div id="driveView">','<div id="driveView" data-camera="drive">'+read('controls.html'))
 sub(' setScores();syncConfig();mirrorPlay();driveStatus(\'대기\')\n})()', ' setScores();syncConfig();mirrorPlay();driveStatus(\'대기\')\n})()\n'+read('view.js'))
 sub("prepID++;$('play').disabled=false;$('play').textContent='시작'", "prepID++;$('play').disabled=false;$('play').textContent='주행 시작'")
 # Audio input lifetime and playback labels belong to the visible controls.
 sub('let prepID=0','let inputRequest=null\nlet prepID=0')
 sub('function stopAll() {',"""function stopAll() {
  if(inputRequest){inputRequest.stream?.getTracks().forEach(t=>t.stop());inputRequest=null}
  $('mic').classList.remove('activeInput');$('mic').textContent='마이크 켜기'""")
 sub("  stopAll(); spkMode = null;\n  try {","""  if(inputRequest){stopAll();return}
  stopAll(); spkMode = null;
  const request=inputRequest={stream:null}
  $('mic').textContent='요청 취소'
  try {""")
 start=s.index('// 마이크 켜기: listens')
 a,b=s[:start],s[start:]
 b=b.replace("    const a = ctx(); await a.resume(); const inp =", """    if(inputRequest!==request){stream.getTracks().forEach(t=>t.stop());return}
    request.stream=stream
    const a = ctx(); await a.resume();
    if(inputRequest!==request)return
    const inp =""",1)
 b=b.replace('    live = { stream, node };',"""    inputRequest=null;$('mic').classList.add('activeInput')
    live = { stream, node };""",1)
 b=b.replace("  } catch (err) {\n    $('msg').textContent", """  } catch (err) {
    if(inputRequest!==request)return
    stopAll()
    $('msg').textContent""",1)
 s=a+b
 sub("pl.disabled?'preparing':(typeof liveRun","pl.disabled?'preparing':(live||mode==='file'&&raf)?'analyzing':(typeof liveRun")
 sub("const play=now()==='running'?st.onclick():go(e)","const play=['running','analyzing'].includes(now())?st.onclick():go(e)")
 sub("'paused','preparing'); bar.classList.add(s); pl.textContent = s==='preparing'", """'paused','preparing','analyzing'); bar.classList.add(s); pl.textContent = s==='analyzing'?'분석 종료':s==='preparing'""")
 sub("if($('play').dataset.speedError==='true'&&!raf&&!liveRun)","if($('play').dataset.speedError==='true'&&!raf&&!liveRun&&!live)")
 sub("src.buffer = buf; src.connect(a.destination);", """src.buffer = buf;
    const fileOutput=a.createGain()
    fileOutput.gain.value=$('quietRun').getAttribute('aria-pressed')==='true'?0:1
    fileOutput.connect(a.destination);globalThis.driveOutput=fileOutput
    src.connect(fileOutput);""")
 sub('ms.connect(mGain); mGain.connect(a.destination);','ms.connect(mGain); mGain.connect(fileOutput);')
 sub('musG.connect(mGain); mGain.connect(a.destination);','musG.connect(mGain); mGain.connect(speaker);')
 sub("  try { src && src.stop(); } catch (e) {} src = null;", """  try { src && src.stop(); } catch (e) {} src = null;
  if(globalThis.driveOutput){globalThis.driveOutput.disconnect();globalThis.driveOutput=null}""")
 # Keep the same physical coordinates and estimator in every camera.
 sub('cam.position.copy(eyeOffset);cam.lookAt(cameraAhead);',"""const viewMode=document.getElementById('driveView')?.dataset.camera
const portrait=Math.min(1,Math.max(0,(1.28-a)*1.65))
if(viewMode==='clay'){
 const arm=1+portrait*.32+Math.max(0,.62-a)*1.38
 eyeOffset.set(3.04*arm,3.36*arm,4.89*arm)
 cameraAhead.set(-.66,.68,-.84)
}else if(viewMode==='wide'){
 eyeOffset.set(0,tun?5.42:21.6+bridgeFrame*4,15.9+portrait*3+bridgeFrame*5)
 cameraAhead.set(0,.35,tun?-9:-10.7-bridgeFrame*3)
}
cam.position.copy(eyeOffset);cam.lookAt(cameraAhead);""")
 # More resolution on a retina screen without unnecessary supersampling on large windows.
 sub('Math.min(1.5,dpr)','Math.min(dpr,Math.max(1,Math.min(2,Math.sqrt(2150000/(W*H)))))')
 # Match the finish to the muted clay model. Soft shadow with dark tyre contact.
 sub("grad.addColorStop(0,'#132233de');grad.addColorStop(.6,'#18243588');grad.addColorStop(1,'#14243500')","grad.addColorStop(0,'#08090dff');grad.addColorStop(.52,'#090a10d4');grad.addColorStop(1,'#080a1000')")
 sub("map:new T.CanvasTexture(cv),transparent:true,depthWrite:false","map:new T.CanvasTexture(cv),color:0x2a2630,opacity:.62,transparent:true,depthWrite:false")
 sub('shade(p,4.2,size*1.5);shade(p,3.17,size*1.22)', 'shade(p,3.66,size*1.29);shade(p,2.83,size*1.18)')
 sub('fire.scale.set(1.12,1.19,1.28)',"""for(const w of ego.children.filter(o=>o.name==='wheel')){
 const pad=new T.Mesh(new T.PlaneGeometry(.59,.97),sm)
 pad.position.set(w.position.x,.052,w.position.z);pad.rotation.x=-Math.PI/2
 pad.userData.contactPatch=true;ego.add(pad)
}
const tailBlade=ego.getObjectByName('visual-ruby')
tailBlade.material=tailBlade.material.clone()
fire.scale.set(1.12,1.19,1.28)""")
 sub("const useDusk=true;", """tailBlade.material.emissiveIntensity=live&&speed<1?4.3:1.42
const useDusk=true;""")
 sub('color:0x142638,roughness:.23,metalness:.19,clearcoat:.55,clearcoatRoughness:.16','color:0x223443,roughness:.18,metalness:.32,clearcoat:.83,clearcoatRoughness:.13,envMapIntensity:1.16')
 sub('color:0xb51532,roughness:.38,metalness:.08,emissive:0x850014,emissiveIntensity:.75','color:0xce1231,roughness:.25,metalness:.08,emissive:0xee0019,emissiveIntensity:.92')
 sub('color:col,metalness:.09,roughness:.52','color:col,metalness:.13,roughness:.39')
 sub('const floor=.79+.21*soften((y-.13)/.7);tones.push(floor,floor,floor)',"""const low=.56+.44*soften((y-.13)/.68)
   const wheel=(type==='sedan'||type==='suv')?soften((x-.68)/.21)*(1-soften((Math.hypot(Math.abs(z)-1.45,y-.38)-.35)/.12)):0
   const floor=low*(1-.88*wheel);tones.push(floor,floor,floor)""")
 sub('0xf4f4f2,[-1.45','0xe6edf4,[-1.45')
 sub("pane(-1.12,-.52,-8.8,-4.6,8.8,4.6);\n   pane(.57,1.575,-4.45,-10.1,4.45,10.1);","""// One curved canopy fitted to the same B-spline body stations as the paint.
   patch('glass',44,18,(u,v)=>{
    const edge=2*v-1,k=edge*edge
    const z=vMix(-1.18+.143*k,1.68-.119*k,u)
    const span=6.12+.92*Math.pow(2*u-1,2)+1.75*Math.pow(u,4)
    return atRing(z,edge*span,.015)
   });""")
 sub("quarter(sedan?-.91:-.86,.074,9.9,5.6,12.4,11.4);\n   quarter(.145,sedan?1.25:1.47,5.6,sedan?9.4:5.9,11.4,11.4);","""if(sedan){
    patch('glass',28,6,(u,v)=>{
     const z=vMix(-1.016,1.367,u),corner=Math.pow(2*u-1,4)
     return atRing(z,side*vMix(7.18+3.66*corner,12.46-1.05*corner,v),.015)
    })
   }else{
    quarter(-.86,.074,9.9,5.6,12.4,11.4)
    quarter(.145,1.47,5.6,5.9,11.4,11.4)
   }""")
 sub("""   badge('trim','z',1,side*.405,side*.842,rearLow,rearLow+.13,8,3,.012);
   patch('ruby',9,2,(u,v)=>strike('z',1,side*vMix(.449,.839,u),rearLow+.065+u*.018+v*.031,.023));""","""   // Continuous tail lamp that follows the deck curvature and rounds the shoulders.
   for(const lamp of [false,true])patch(lamp?'ruby':'trim',32,3,(u,v)=>{
    const z=.049*u**3, h=rearLow+.082+z
    const width=lamp?.023+.036*u*u:.085+.039*u*u
    return strike('z',1,side*u*(lamp?.823:.85),h+(v-.5)*width,lamp?.023:.011)
   })""")
 sub('const plate=sedan?.408:.5;', 'const plate=sedan?.403:.5;')
 sub("badge('trim','z',1,-.302,.302,plate-.042,plate+.105,8,2,.017);","badge('lip','z',1,-.259,.259,plate-.025,plate+.085,8,2,.017);")
 sub('indices.push(q[0],q[1],q[2],q[0],q[2],q[3],q[0],q[2],q[1],q[0],q[3],q[2]);','indices.push(q[0],q[1],q[2],q[0],q[2],q[3]);')
 sub('const steps=36;','const steps=52;')
 sub('foliage.computeVertexNormals()',"""// Blend the faceted crowns into a soft, continuously shaded canopy.
const foliageNormals=foliage.attributes.normal
for(let i=0;i<leaves.count;i++){
 const n=new T.Vector3().fromBufferAttribute(leaves,i).normalize()
 n.x+=.088*Math.sin(6*n.z+4*n.y);n.y+=.07*Math.sin(6*n.x);n.normalize()
 foliageNormals.setXYZ(i,n.x,n.y,n.z)
}""")
 # A broad swept blade and a recessed graphite face read at small projected sizes.
 i=s.index(" function face(spoke,offset,")
 j=s.index(" rings([[.145,.078",i)
 s=s[:i]+"""
 function blade(a,offset,material){
   const start=positions.length/3
   for(let j=0;j<=6;j++){
    const t=j/6,r=.052+.199*t, angle=a+.32*t*t+.025*t
    const w=.37-.17*t+.033*Math.sin(t*Math.PI)
    for(const [s,x,c] of [[-1,.125,.62],[-.77,.146,.84],[.28,.152,1],[1,.134,.66]]){
     const q=angle+s*w+offset
     vertex(x+.012*(1-t),Math.cos(q)*r,Math.sin(q)*r,new T.Color(material).multiplyScalar(c))
    }
    if(j===0)continue
    for(let l=0;l<3;l++){
     const k=start+j*4+l
     indices.push(k-4,k,k+1,k-4,k+1,k-3)
    }
   }
 }
 for(let i=0;i<5;i++){
  const a=i*Math.PI*2/5
  blade(a,0,0xd1d8dd)
  blade(a,.56,0x56636e)
 }
"""+s[j:]
 sub(" rings([[.145,.078,0x666e75],[.171,.066,0x9ea6a8],[.174,.052,0xaeb6b6],[.174,.004,0x858e92]]);", " rings([[.145,.078,0x495863],[.171,.066,0xbcc7cc],[.174,.058,0x76828d],[.174,.001,0x44505b]]);")
 i=s.index("   for(const z of [sedan?-.81")
 j=s.index("  }\n  const plate=",i)
 s=s[:i]+"""   // The clay study has uninterrupted sides. One subtle inset above the rocker.
   patch('lip',16,1,(u,v)=>strike('x',side,vMix(-1,1,u),.237+.038*(2*u-1)**2+.018*v,.008))
"""+s[j:]
 sub("patch('lip',14,1","patch('lip',26,1")
 sub("r=tire+.048+v*.024","r=tire+.039+v*.014")
 sub('const span=6.12+.92','const span=5.89+.88')
 sub("dy>3?(seed>0?0x7da840:0x509555):(seed>0?0x4f812e:0x286b45)", "seed>0?0x6f9b55:0x508561")
 sub("[[0,0,3.23,1.44],[-.55,.52,2.86,.9],[.66,-.59,3.06,1.02],[.14,.17,3.93,.85]]","[[0,0,3.3,1.51],[-.69,.42,3.06,.92],[.58,-.53,3.15,1.01]]")
 sub("new T.MeshStandardMaterial({color:c,roughness:.43})","new T.MeshStandardMaterial({color:c,roughness:(c===0x6f9b55||c===0x508561)?.91:.47})")
 return s
if __name__=='__main__':
 (D.parent/'design30'/'Doppler-v24-3D.html').write_text(render((D/'before.html').read_text()))
