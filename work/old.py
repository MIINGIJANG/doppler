from pathlib import Path
src=Path('~/Downloads/index.html').read_text()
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
        globalThis.dopplerGL({g,W,H,dpr,mx,my,t,live,rx,over,tun,ws,target,h,list,truck,VT,psi:live&&G.psi?G.psi(t):0,result:r,sir:!(typeof lv!=='undefined'&&lv.gS===0)&&scenario!=='horn'&&scenario!=='noise'});
        return behind;
      }catch(err){console.error(err);globalThis.useGL=false}
    }
"""
src=src.replace('    // sky and ground',hook+'    // sky and ground',1)
assert hook in src
v=v.replace('FogExp2(0xeff5fc,.026)','Fog(0xeff5fc,38,210)').replace('.15,190)', '.15,320)')
v+=Path('work/link').read_text()
Path('outputs/Doppler-v24-3D.html').write_text(src.replace('</body>','<script type=module>'+v+'</script></body>'))
