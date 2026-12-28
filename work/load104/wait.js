// 개발판 104: 그림이 아직 안 왔으면 그리지 않고, 오는 대로 다시 그린다. 첫 그림이 화면에 나간 뒤에 거리 그림을 굽고 남은 셰이더를 준비한다
// 그림이 먼저 와 있었어도 거쳐야 거리 그림과 남은 준비를 빠뜨리지 않는다
if(!pics104.shown){globalThis.late104=!pics104.ready;const draw=globalThis.dopplerGL;let first=true
 pics104.wait.then(()=>{globalThis.late104=false;globalThis.refreshDrive?.()},e=>{console.error(e);globalThis.pearlFallback?.(e)})
 globalThis.dopplerGL=a=>{if(!pics104.ready&&warm96.step!==1)return;draw(a);if(!first||warm96.step===1)return
  first=false;requestAnimationFrame(()=>requestAnimationFrame(()=>{pics104.shown=true;globalThis.refreshDrive?.();if(post84)later104()}))}
}
