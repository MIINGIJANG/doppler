def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub("end(){complete=true;if(!document.querySelector('dialog[open]')&&!$('driveView').hidden)summarize()},","end(){complete=true;V3.depart()},")
 sub("get frozen(){return active||complete}","get frozen(){return active}")
 sub('function reset(){\n   leave(false)','function reset(){\n   V3.cancelDeparture();leave(false)')
 sub("if(complete)driveStatus('완료',1)","if(complete){driveStatus('완료',1);V3.resumeRoad()}")
 sub('function driveFrame(tv){','''let exit58=null,home58=false
 function cancelDeparture(){exit58=null;home58=false}
 function resumeRoad(){last={r:null,tv:null};idleT=null;kick()}
 function depart(){
  const f=frame,g=f?.G
  if(!g){resumeRoad();return}
  idleX=f.mx;idleS=0
  exit58={g,start:f.mx,v:f.speed/3.6,time:0,d:0,
   cars:f.list.map(q=>({...q,offset:q.x-f.mx})),
   length:Math.max(52,g.cross?f.rx+76:0,g.tunnel||g.wall?112:0)}
  home58=true
  show(null);resumeRoad()
 }
 function leaveFrame58(){
  const e=exit58,g=e.g,rx=g.cross?g.XI-idleX:null
  const list=VM==='quiet'?[]:e.cars.map(q=>({...q,x:q.offset+(q.s-1)*e.d,travel:(q.travel??0)+e.d}))
  return {G:null,t:e.time,mx:idleX,rx,list,speed:e.v*3.6,remaining:Infinity,emergency:null,exit:e}
 }
 function driveFrame(tv){
    if(tv==null&&exit58)return leaveFrame58()''')
 sub('return { draw(r, tv) { last','return { depart,cancelDeparture,resumeRoad,draw(r, tv) { last')
 sub('idleX += dt * (opt.my || 0) / 3.6; idleS += dt;', '''if(exit58){
      const e=exit58;e.time+=dt
      const v=(opt.my||60)/3.6
      const prev=e.v
      if(e.time>.45||e.v>.1)e.v+=Math.max(-3*dt,Math.min(2.7*dt,v-e.v))
      e.d+=dt*(e.v+prev)*.5;idleX=e.start+e.d
      $('driveSpeed').textContent=Math.round(e.v*3.6)+' km/h'
      if(e.d>=e.length){exit58=null;idleS=0}
    }else{idleX+=dt*(opt.my||(home58?60:0))/3.6;idleS+=dt}''')
 sub('if (!still && typeof document','if ((!still||exit58) && typeof document')
 sub('const cr=G&&G.cross,over=cr&&G.over,rx=frame.rx;', '''const e=frame.exit,roadG=G||e?.g
    const cr=roadG&&roadG.cross,over=cr&&roadG.over,rx=frame.rx;''')
 sub('const tun = live ? G.tunnel : opt.tunnel && !/^cross|^over/.test(scenario), wall = live ? G.wall : opt.wall;', '''const tun=roadG?roadG.tunnel:!home58&&opt.tunnel&&!/^cross|^over/.test(scenario),wall=roadG?roadG.wall:!home58&&opt.wall;''')
 sub('const ws=(live&&G.scene)||','const ws=roadG?.scene||')
 sub('truck:opt.truck?','truck:!home58&&opt.truck?')
 sub('g,W,H,dpr,behind,mx,my,t,live,rx,over,tun,ws,target','g,W,H,dpr,exit:e,behind,mx,my,t,live,rx,over,tun,ws,target')
 sub('g,W,H,dpr,behind=false','g,W,H,dpr,exit=null,behind=false')
 sub('navMap(g,w,h,G,mx,r);','navMap(g,w,h,G||frame.exit?.g,mx,r);')
 sub('const nav=beneath?',"""const nav=frame.exit&&G==null&&frame.exit.g.cross&&!frame.exit.g.over&&rx>0?['직진','교차로 통과']:beneath?""")
 sub("g.fillStyle = '#f04452'; g.beginPath(); g.arc(p[0]", "g.fillStyle=frame.exit?'#1ec878':'#f04452'; g.beginPath(); g.arc(p[0]")
 sub('if(G&&dur>0&&!(cr','if(G&&!frame.exit&&dur>0&&!(cr')
 sub('G?G.tunnel:opt.tunnel&&!','G?G.tunnel&&(!frame.exit||frame.exit.d<79):!home58&&opt.tunnel&&!')
 sub('const signalHeads56=', '''const lenses58=junction.children.filter(o=>o.position.y===5.4&&o.geometry.type==='SphereGeometry')
 const green58=new T.MeshStandardMaterial({color:0x16ef83,emissive:0x00b946,emissiveIntensity:1.2})
 let greenOn58=false
 function changeLight58(go){
  if(go===greenOn58)return
  greenOn58=go
  for(const [i,o] of lenses58.entries()){
   const base=i%3===2?mats.get(0xff272c):mats.get(0x33404b)
   o.material=o.userData.signalMat=go?(i%3===1?green58:mats.get(0x33404b)):base
  }
 }
const signalHeads56=''')
 sub('if(junction.visible)clearSight56()','if(junction.visible){changeLight58(!!exit);clearSight56()}')
 sub('tunnel.position.z=mx%8','tunnel.position.z=tun&&exit?176+exit.start%8+exit.d:mx%8')
 sub('city.visible=!tun;tunnel.visible=!!tun;', 'city.visible=!tun||!!exit;tunnel.visible=!!tun;')
 sub('for(const posts of wallPosts)posts.position.z=mx%4','''if(exit&&wallPosts.length)blocks.position.z=164+exit.start%4+exit.d
 for(const posts of wallPosts)posts.position.z=exit?0:mx%4''')
 sub("speed=G?Math.max(0,simObj.mySpd(t)*3.6):opt.my","speed=G?Math.max(0,simObj.mySpd(t)*3.6):opt.my||(home58?60:0)")
 sub('cr && G.scene, sdx = SCg ? mx - (G.XI','cr && roadG.scene, sdx = SCg ? mx - (roadG.XI')
 sub('cr&&!over?G.XI:null','cr&&!over?roadG.XI:null')
 sub('[255, 52, 64], true','[255, 52, 64], !frame.exit')
 sub('[40, 210, 120], false','[40, 210, 120], !!frame.exit')
 sub('signal:review?.turn||0','signal:live?review?.turn||0:0')
 sub('const cameraHeight=tun?5.15+Math.min(.38,compact*.22):7.8+compact*.31+bridgeFrame*(3.4+compact*.70);','''const lift58=tun&&exit?Math.min(1,Math.max(0,(exit.d-96)/16)):0
 const low58=5.15+Math.min(.38,compact*.22),high58=7.8+compact*.31+bridgeFrame*(3.4+compact*.70)
 const cameraHeight=tun?low58+(high58-low58)*lift58*lift58*(3-2*lift58):high58;''')
 sub("show(null);resumeRoad()","show(null);$('sub').textContent='주행 완료';resumeRoad()")
 sub("if(complete){driveStatus('완료',1);V3.resumeRoad()}","if(complete){show(null);driveStatus('완료',1);V3.resumeRoad()}")
 sub("const vm = (opt.my || 0) / 3.6;\n    return IDLE_CARS","const vm=(opt.my||(home58?60:0))/3.6;\n    return IDLE_CARS")
 sub('upcoming?(G.over?', 'upcoming?((G||frame.exit.g).over?')
 sub('const beneath=G?.over','const beneath=(G||frame.exit?.g)?.over')
 return s
