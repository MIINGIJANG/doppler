from pathlib import Path
s=Path('candidate.html').read_text()
s=s.replace('r.render(scene,cam);g.drawImage',"""globalThis.stats48={geometry:r.info.memory.geometries,tex:r.info.memory.textures,dir:senseMarker.visible?result.displayDir:null}
r.render(scene,cam);g.drawImage""").replace('    phone(r,tv);',"""    phone(r,tv);
if(frame.G&&tv!=null&&stats48&&PH.cv.clientWidth){
 const now=performance.now(),q=window.q48??={n:0,start:now,bad:0,slow:0,last:now,alert:0}
 q.n++;q.alert+=+PH.ban.classList.contains('on')
 if(PH.ban.classList.contains('on')!==!!r?.detected||(PH.ban.classList.contains('on')&&PH.ban.querySelector('.ph-appi').dataset.sector!==String(stats48.dir??'hold')))q.bad++
 if(now-q.last>50)q.slow++
 q.last=now
 if(q.n%5===1)document.title=JSON.stringify({...stats48,n:q.n,alert:q.alert,bad:q.bad,slow:q.slow,fps:Math.round(1000*(q.n-1)/(now-q.start||1))})
}""")
Path('ready.html').write_text(s)
