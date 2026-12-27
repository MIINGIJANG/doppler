from pathlib import Path
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 # ----- 주행 종료부터 일반 주행까지 같은 차량을 이어서 그린다 -----
 sub('let exit58=null,home58=false\n function cancelDeparture(){exit58=null;home58=false}','''let exit58=null,home58=false,after74=null
 function cancelDeparture(){exit58=null;home58=false;after74=null}
 // Vehicles still on screen when the exit ends keep driving until they leave the view.
 function settle74(e,vm){
  const now=leaveFrame58(),at=e.time
  e.time=at-.05;const d=e.d;e.d=d-e.v*.05
  const mx=idleX;idleX=mx-e.v*.05
  const before=leaveFrame58()
  e.time=at;e.d=d;idleX=mx
  const cars=now.list.map((q,i)=>({...q,at74:q.x,v0:Math.max(0,q.s*(q.x+mx-before.list[i].x-before.mx)*20),v1:q.c?.cruise??vm}))
  // Nobody in a lane ends up faster than the car in front.
  const front=new Map()
  for(const q of [...cars].sort((a,b)=>b.s*b.x-a.s*a.x)){
   const lane=q.c?.laneCenter??q.y
   q.v1=Math.min(q.v1,front.get(lane)??Infinity);front.set(lane,q.v1);q.lane74=lane
  }
  const p=now.emergency
  after74={vm,cars,free:[],ev:p&&{x:p[0]-mx,y:p[1],v:e.ev74.v}}
 }
 function carried74(){
  const a=after74,S=idleS
  a.cars=a.cars.map(q=>{
   const u=Math.min(1,S/2),d=q.v0*S+(q.v1-q.v0)*(2*(u*u*u-.5*u*u*u*u)+Math.max(0,S-2))
   return {...q,x:q.at74+q.s*d-a.vm*S,travel:(q.start74??=q.travel??0)+d,brake64:0}
  }).filter(q=>{const rate=q.s*q.v1-a.vm;return !(q.x<-14&&rate<=0||q.x>230&&rate>=0)})
  return a.cars
 }''')
 sub('''  idleX=f.mx;idleS=0
  exit58={g,start:f.mx,v:f.speed/3.6,time:0,d:0,''','''  idleX=f.mx;idleS=0;after74=null
  const p74=!g.cross&&g.pos?.(f.t),p75=p74&&g.pos(f.t-.1)
  exit58={g,start:f.mx,v:f.speed/3.6,time:0,d:0,
   ev74:p74?{x:p74[0],y:p74[1],v:(p74[0]-p75[0])*10}:null,''')
 sub('return {...q,offset:q.x-f.mx,v0,','return {...q,previewKey:Math.max(0,g.cars?.indexOf(q.c)??0),offset:q.x-f.mx,v0,')
 sub('remaining:Infinity,emergency:null,exit:e}','remaining:Infinity,emergency:e.ev74?[e.ev74.x+e.ev74.v*e.time,e.ev74.y,0]:null,exit:e}')
 sub('const emergency=G?.pos?G.pos(t):null','''const ev=!G&&after74?.ev,far=ev?ev.x+(ev.v-after74.vm)*idleS:0
    const emergency=G?.pos?G.pos(t):ev&&far>-14&&far<230?[mx+far,ev.y,0]:null''')
 sub('h=p?(head(G.pos,t)','h=p?(!G?[(exit58?.ev74??after74.ev).v<0?-1:1,0]:head(G.pos,t)')
 sub('if(e.d>=e.length){exit58=null;idleS=0}','if(e.d>=e.length){settle74(e,v);exit58=null;idleS=0}')
 sub('tv==null?idleCars():[]','tv==null?(after74?settled74():idleCars()):[]')
 sub('  function idleCars(){','''  // After a drive each lane first empties, then new traffic comes in from outside the view.
  function settled74(){
    const kept=carried74(),{vm,free}=after74
    const fresh=IDLE_CARS.flatMap(([y,s,,kph],i)=>{
      if(free[i]==null&&kept.some(q=>Math.abs(q.lane74-y)<1))return []
      free[i]??=idleS
      const S=idleS-free[i],phase=i*2.17,period=6+i*.73
      const wave=(i===1||i===2?6.5:5)*(Math.sin(phase+S/period)-Math.sin(phase))
      const travel=kph/3.6*S+wave
      const raw=[-24,232,300,232,262,300][i]+s*travel-vm*S
      const x=i&&raw>200?raw:((raw+60)%260+260)%260-60
      return [{x,y,h:[s,0],s,travel,previewKey:60+i}]
    })
    return [...kept,...fresh]
  }
  function idleCars(){''')
 # ----- 터널과 방음벽의 끝이 주행 막바지부터 다가온다 -----
 # The exit scene starts with the portal 79 m ahead. Subtracting the distance left keeps the 8 m tiles in phase.
 sub('const portal66=tun&&exit?79-exit.start%8-exit.d:Infinity','''const end74=exit?exit.start:mx+remaining,left74=exit?-exit.d:remaining
const portal66=tun&&left74<176?79-end74%8+left74:Infinity''')
 sub('tunnel.position.z=tun&&exit?176+exit.start%8+exit.d:mx%8','''const stop74=exit?exit.start:mx+remaining,rest74=exit?-exit.d:remaining
 tunnel.position.z=tun&&rest74<176?176+stop74%8-rest74:mx%8''')
 sub('city.visible=!isRiver61&&(!tun||!!exit);','city.visible=!isRiver61&&(!tun||rest74<176);')
 sub('''if(exit&&wallPosts.length)blocks.position.z=164+exit.start%4+exit.d
 for(const posts of wallPosts)posts.position.z=exit?0:mx%4''','''const wallEnd74=wallPosts.length&&(exit||rx==null)&&rest74<164
 if(wallEnd74)blocks.position.z=164+stop74%4-rest74
 for(const posts of wallPosts)posts.position.z=wallEnd74?0:mx%4''')
 # ----- 고가 상판, 난간이 내 차를 가리기 전에 투명해진다 -----
 i=s.index(' // Intersect the original camera-to-roof ray with the 7 m deck.')
 j=s.index(' const alpha=1-.92*fade',i)
 s=s[:i]+''' // Sight lines from the camera to the whole car body, between the beam soffit and the top rail.
 const sight74=(y,z)=>z+(cam.position.z-z)*Math.min(1,Math.max(0,(y-1.2)/Math.max(.01,cam.position.y-1.2)))
 const clear74=Math.max(sight74(5.8,-2.5)-(6.2-rx),-rx-6.2-sight74(9.2,2.5))
 const fade=cam.position.y>5.85?Math.min(1,Math.max(0,(4-clear74)/3.5)):0
'''+s[j:]
 # ----- 앱 전환이나 전화로 끊긴 소리를 돌아왔을 때 다시 켠다 -----
 # iOS Safari can leave the context 'interrupted'. The drive clock follows it and would stand still.
 sub("let stereoNow = true, chans = null",'''function wake74(){
  if(!document.hidden&&liveRun&&actx&&actx.state!=='running')Promise.resolve(actx.resume?.()).catch(()=>{})
}
document.addEventListener('visibilitychange',wake74)
addEventListener('pageshow',wake74)

let stereoNow = true, chans = null''')
 return s
if __name__=='__main__':
 d=Path(__file__).parent
 (d/'after.html').write_text(apply((d/'before.html').read_text()))
