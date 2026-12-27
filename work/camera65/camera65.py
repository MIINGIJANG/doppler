def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('function moveCamera(mode,tunnel,eye,aim,live){','''function moveCamera(mode,tunnel,eye,aim,live,speed){
 mode=mode||'drive'
 // Keep the ego anchor at the same elevation on screen while changing focal length.
 const v=Math.min(1,Math.max(0,(speed-4)/54))
 const cruising=v*v*(3-2*v)
 const baseZoom=mode==='wide'?.84:mode==='clay'?.89:.85
 const zoom=baseZoom+(cameraMotion.matches||mode==='clay'?0:(1-cruising)*(mode==='wide'?.023:.045))
 if(zoom!==baseZoom){
  const pitch=Math.atan2(eye.y-aim.y,eye.z-aim.z)
  const anchor=Math.atan2(eye.y-.73,eye.z)
  const adjusted=anchor-Math.atan(Math.tan(anchor-pitch)*baseZoom/zoom)
  aim.y=eye.y-(eye.z-aim.z)*Math.tan(adjusted)
 }''')
 sub(' const zoom=mode==="wide"?.84:mode==="clay"?.89:.85','')
 sub('moveCamera(viewMode,tun&&!lift59,eyeOffset,cameraAhead,live);','moveCamera(viewMode,tun&&!lift59,eyeOffset,cameraAhead,live,speed);')
 sub('const u=Math.min(1,(now-moveStart)/620)','const u=Math.min(1,(now-moveStart)/460)')
 sub(' if(tunnel)shownEye.y=Math.min(5.42,shownEye.y)', ''' // A short arc keeps the camera outside the body on oblique changes.
 const arc=16*u*u*(1-u)*(1-u)*Math.min(1,eyeDelta.length()/6)
 shownEye.z+=arc*.85
 if(!tunnel)shownEye.y+=arc*.36
 if(tunnel)shownEye.y=Math.min(5.42,shownEye.y)''')
 sub('if(u<1&&live&&!redraw)','if(u<1&&!redraw)')
 sub("if(document.querySelector('.lvbar.paused,.lvbar.idle'))globalThis.refreshDrive?.()", "if(!document.querySelector('.lvbar.running'))globalThis.refreshDrive?.()")
 sub('const rise=over?Math.min(1,Math.max(0,(65-Math.abs(rx??65))/55)):0;', 'const rise=over?Math.min(1,Math.max(0,(79-Math.abs(rx??79))/69)):0;')
 sub('   view.dataset.camera=b.dataset.cam', '''   if(view.dataset.camera===b.dataset.cam)return
   view.dataset.camera=b.dataset.cam''')
 i=s.index(' // The time output remains');j=s.index(' const reveal=el=>',i)
 s=s[:i]+''' // Keep rapidly changing telemetry still. Only user actions and state changes get emphasis.
 const lastAction65=new WeakMap()
 document.addEventListener('click',event=>{
  const b=event.target.closest('button')
  if(!b||reduce.matches||b.disabled)return
  const group=b.closest('.cameraBar,.seg,.lvbar,.indicators,.toggles,nav')||b
  const now=performance.now(),repeat=now-(lastAction65.get(group)??-Infinity)<650
  lastAction65.set(group,now)
  group.classList.toggle('quick65',repeat)
  if(repeat)setTimeout(()=>{if(lastAction65.get(group)===now)group.classList.remove('quick65')},650)
  if(!b.matches('[data-cam],#play,[data-indicate]')||repeat)return
  anim(b.querySelector('svg')||b,[{scale:'.94 1.02'},{scale:'1.04 .96',offset:.39},{scale:'1'}],205)
 },true)
''' +s[j:]
 sub("if(b.matches('[data-s],.seg button'))anim", "if(b.matches('[data-s],.seg button')&&!b.closest('.quick65'))anim")
 sub("rotate(-360deg)'}],400)","rotate(-360deg)'}],280)")
 sub("transform:'none'}],340)","transform:'none'}],250)")
 i=s.index(" const stat43=$('liveScore')");j=s.index(" const view=$('driveView')",i)
 s=s[:i]+s[j:]
 sub('</head>','''<style>
.cameraBar button,.lens,#play,#rewind,#quietRun,.indicators button,.seg button{touch-action:manipulation}
.cameraBar button:focus-visible,.lens:focus-visible{outline:3px solid #64bdff;outline-offset:2px}
@media(pointer:coarse),(max-width:720px){
 .viewer:has(#driveView:not([hidden])) .cameraBar button{min-height:44px;min-width:44px}
 .viewer .lens,.viewer #play,.viewer #rewind,.viewer #quietRun,.indicators button,.seg button{min-height:44px}
 .viewer #rewind,.viewer #quietRun,.viewer .lens{min-width:44px}
}
@media(prefers-reduced-motion:no-preference){
 .quick65 .slideRail.ready{transition-duration:110ms}
 .quick65 button,.quick65 button svg{animation:none!important;transition-duration:95ms!important}
 .cameraBar .slideRail{box-shadow:0 2px 7px #071d383d,inset 0 1px #fff}
 .cameraBar button:active svg{transform:scale(.93,.87)}
 .cameraBar button[aria-pressed=true]{color:#14365e}
 .switch:after,.route.tilt{transition-duration:.24s}
 dialog[open],#quietRun svg,#focusView svg,.toggles button[aria-pressed=true] svg,[aria-pressed=true] .switch:after{animation-duration:.25s}
}
</style></head>''')
 return s
