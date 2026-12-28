// 개발판 96: 그림 준비를 뒤에서 하고, 그동안 화면은 멈추지 않는다. 준비 전에 출발하면 바로 이어 그린다
{const draw=globalThis.dopplerGL,note=document.getElementById('load96'),box=note?.parentNode,bar=note?.querySelector?.('s')
 if(!bar)warm96.step=3
 const done=()=>{if(warm96.step===3)return;warm96.step=3;box?.classList.remove('warm96');note.remove();clearInterval(warm96.timer)}
 globalThis.dopplerGL=a=>{
  if(warm96.step===3)return draw(a)
  if(a.live){if(globalThis.late104)return;done();return draw(a)}
  if(warm96.step===2)return
  warm96.step=1;try{draw(a)}catch(e){done();throw e}
  if(!warm96.job){done();return draw(a)}
  warm96.step=2;box?.classList.add('warm96');
  warm96.timer=setInterval(()=>{const l=r.info.programs,n=l.filter(p=>p.isReady()).length/Math.max(1,l.length);bar.style.transform=`scaleX(${Math.max(.04,globalThis.data104?.bar(n)??n)})`},120)
  const go=()=>{if(warm96.step===3)return;done();globalThis.refreshDrive?.()}
  warm96.job.then(go,go);setTimeout(go,20000)
 }
}
