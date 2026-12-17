// Ease only deliberate view changes. Follow moving road geometry directly.
const cameraMotion=matchMedia('(prefers-reduced-motion: reduce)')
const shownEye=new T.Vector3(),shownAim=new T.Vector3(),eyeDelta=new T.Vector3(),aimDelta=new T.Vector3()
let shownMode=null,wasTunnel=false,moveStart=-Infinity,redraw=0
function moveCamera(mode,tunnel,eye,aim,live){
 const now=performance.now()
 if(cameraMotion.matches||!!tunnel!==wasTunnel||!shownMode)moveStart=-Infinity
 else if(shownMode!==mode){
  eyeDelta.subVectors(shownEye,eye);aimDelta.subVectors(shownAim,aim);moveStart=now
 }
 const u=Math.min(1,(now-moveStart)/480)
 const rest=(1-u)**3*(1+3*u)
 shownEye.copy(eye).addScaledVector(eyeDelta,rest)
 shownAim.copy(aim).addScaledVector(aimDelta,rest)
 if(tunnel)shownEye.y=Math.min(5.42,shownEye.y)
 cam.position.copy(shownEye);cam.lookAt(shownAim)
 shownMode=mode;wasTunnel=!!tunnel
 if(u<1&&live&&!redraw)redraw=requestAnimationFrame(()=>{
  redraw=0
  if(document.querySelector('.lvbar.paused,.lvbar.idle'))globalThis.refreshDrive?.()
 })
}
