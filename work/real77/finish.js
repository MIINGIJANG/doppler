// 마무리: 렌즈 가장자리의 옅은 어둠
// 잎 가장자리의 반투명 값이 화면 뒤 흰 바탕을 비추지 않게 알파를 채운다
function solid77(){const gl=r.getContext();if(!gl.colorMask)return;gl.colorMask(false,false,false,true);gl.clearColor(0,0,0,1);gl.clear(gl.COLOR_BUFFER_BIT);gl.colorMask(true,true,true,true);r.state?.buffers?.color?.setClear?.(0,0,0,0)}
const lens77=document.createElement('canvas');let lensKey77=''
function finish77(g,W,H){
 if(!r.domElement.getContext)return
 const k=W+'x'+H;if(k!==lensKey77){lensKey77=k;lens77.width=Math.max(8,W>>2);lens77.height=Math.max(8,H>>2);const x=lens77.getContext('2d'),w=lens77.width,h=lens77.height,a=x.createRadialGradient(w/2,h*.52,Math.min(w,h)*.42,w/2,h*.52,Math.hypot(w,h)*.60);a.addColorStop(0,'rgba(6,10,18,0)');a.addColorStop(1,'rgba(6,10,18,.20)');x.fillStyle=a;x.fillRect(0,0,w,h)}
 g.drawImage(lens77,0,0,W,H)
}
// PC에서는 내비게이션 창이 덮는 폭의 일부만큼 장면을 왼쪽으로 옮긴다
globalThis.sceneShift77=()=>{
 const v=document.getElementById('driveView')?.getBoundingClientRect?.(),n=document.getElementById('navLive')?.getBoundingClientRect?.()
 if(!v?.width||!n?.width||n.left<=v.left+v.width*.5||n.right>v.right+2||n.bottom<=v.top||n.top>=v.bottom||document.body?.classList.contains('focusDrive'))return 0
 return Math.round((v.right-n.left)*.40)
}
