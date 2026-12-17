from pathlib import Path
src=Path('work/original/index.html').read_text()
v=Path('outputs/Doppler.html').read_text().split('<script type=module>')[1]
v=v[:v.index('box(scene,0xb1bdcc')]+v[v.index('function shell'):v.index('car(white);let amb')]
v=v.replace('document.body.append(r.domElement);','')
hook="""
    globalThis.refreshDrive=()=>render(last.r,last.tv);if(!M&&!TOP&&globalThis.dopplerGL&&globalThis.useGL!==false){
      try{
        const list=quiet?[]:live?(G.cars?carsAt(G,t,cr&&!over):[]):tv==null?idleCars():[];
        const p=live&&G.pos?G.pos(t):null, h=p?(head(G.pos,t)||[G.dir<0?-1:1,0]):null;
        const target=p?[p[0]-mx,p[1]-my,over?7:0]:null;
        if(target)globalThis.__SYNC={t,G,dx:target[0],dy:target[1],dz:target[2]};
        const truck=quiet?null:live?G.truck:opt.truck?{y:-3.5,rel:()=>6}:null;
        const ws=(live&&G.scene)||(wall?(sceneIdle.k===String(wall)?sceneIdle.s:(sceneIdle={k:String(wall),s:buildScene({wall})}).s):null);
        ADV=hold(advise(r,G,rx,live),live?t:null);
        globalThis.dopplerGL({g,W,H,dpr,mx,my,t,live,rx,over,tun,ws,target,h,list,truck,VT,traffic:live?G.cars:null,speed:live?Math.max(0,(G.myX(t+.05)-mx)*72):opt.my,psi:live&&G.psi?G.psi(t):0,result:r,sir:!(typeof lv!=='undefined'&&lv.gS===0)&&scenario!=='horn'&&scenario!=='noise'});
        return behind;
      }catch(err){console.error(err);globalThis.useGL=false;globalThis.pearlFallback?.(err)}
    }
"""
src=src.replace('    // sky and ground',hook+'    // sky and ground',1)
assert hook in src
v=v.replace('FogExp2(0xeff5fc,.026)','Fog(0xeff5fc,38,210)').replace('.15,190)', '.15,320)')
v=v[:v.index('function car(')]+Path('work/vehicle').read_text()
v=v.replace('0xeff5fc','0xf7f8fa').replace('0x25394e','0x334051').replace('n=32','n=48').replace('**.32','**.49').replace('0xb2c0d4,1.85','0xbac1ca,2.26').replace('0xfff8ee,2.05','0xfffcfa,1.52')
import base64
v+=Path('work/pearl').read_text().replace('@wheel',base64.b64encode(Path('work/wheel.bin').read_bytes()).decode()).replace('@model',base64.b64encode(Path('work/model.bin').read_bytes()).decode())
v+=Path('work/link').read_text().replace('const ego=car(white)','const ego=pearl()')
rear=base64.b64encode(Path('work/rear.png').read_bytes()).decode()
status="""
  const tailView=new Image(),badge=globalThis.pearlStatus=document.createElement('button')
  const tools=document.createElement('div'),wide=document.createElement('button'),runBtn=document.createElement('button')
  tools.id='driveTools';tools.append(badge,runBtn,wide);cv.parentNode.appendChild(tools)
  badge.textContent='3D 준비 중';wide.textContent='전체 보기';runBtn.textContent='시작'
  const focusDrive=on=>{cv.closest('.stage')?.classList.toggle('focus',on);wide.textContent=on?'돌아가기':'전체 보기';globalThis.refreshDrive?.()}
  wide.onclick=()=>focusDrive(!cv.closest('.stage')?.classList.contains('focus'))
  document.addEventListener('keydown',e=>{if(e.key==='Escape')focusDrive(false)})
  runBtn.onclick=()=>document.getElementById('play')?.click()
  const syncPlay=()=>{let p=document.getElementById('play');if(p){runBtn.textContent=p.textContent.trim()||'시작';runBtn.disabled=p.disabled}}
  if(document.getElementById('play')){new MutationObserver(syncPlay).observe(document.getElementById('play'),{subtree:true,childList:true,characterData:true,attributes:true});syncPlay()}
  globalThis.pearlFallback=(err)=>{badge.textContent='PEARL 2D · 3D 재시도';badge.title=String(err);badge.onclick=()=>location.reload()}
  tailView.onload=()=>globalThis.refreshDrive?.()
  tailView.src='data:image/png;base64,'+REAR
"""
src=src.replace('  const RD = {',status.replace('+REAR',"+'"+rear+"'")+'  const RD = {')
src=src.replace('sedan(0, 0, hx, hy, [238, 240, 244]);',"""if(!TOP&&tailView.naturalWidth){const pt=proj([0,0,.7]),d=foc*5.43/12.93;if(pt)ctx2.drawImage(tailView,pt[0]-d/2,pt[1]-d/2,d,d)}else sedan(0, 0, hx, hy, [238, 240, 244]);""")
src=src.replace('</style>',Path('work/ui').read_text()+'</style>',1)
src=src.replace('<title>사이렌 감지 프로토타입','<title>도플러 · PEARL 3D')
from reality_upgrade import upgrade
Path('outputs/Doppler-v24-3D.html').write_text(upgrade(src.replace('</body>','<script type=module>'+v+'</script></body>')))
