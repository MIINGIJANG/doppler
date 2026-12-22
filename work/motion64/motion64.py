def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 def span(a,b,v):
  nonlocal s
  i=s.index(a);j=s.index(b,i);s=s[:i]+v+s[j:]
 span('    if(front)start=Math.min(start,side*front.pos','      // Keep the emergency lane clear', '''    // Integrate a small cruise variation. Smoothstep speed ramps give zero
    // acceleration at brake onset and at rest, including during backward seeks.
    const gap=bus||front?.bus?9.4:7.3,lag=bus?1.55:1.25
    const zone=mag*mag*(bus?.32:.284),omega=.32+.04*id,phase=1.7*id+.3*y
    const sway=bus?.38:.67
    if(front)start=Math.min(start,side*front.pos(0)[0]-gap-lag*mag)
    if(braking)start=Math.min(start,limit-zone-1)
    const position=t=>{
      const free=start+mag*t+sway*(Math.sin(phase+omega*t)-Math.sin(phase))/omega
      let x=free
      if(braking&&free>limit-zone){
        const u=Math.min(1,(free-limit+zone)/(2*zone))
        x=limit-zone+2*zone*(u-u*u*u+.5*u*u*u*u)
      }
      if(front){
        // Following the leader's earlier path opens the gap at speed and
        // lets it contract naturally as the queue comes to rest.
        const at=t-lag
        const ahead=side*front.pos(at)[0]-gap+(at<0&&!front.cruise?vm*at:0)
        x=Math.min(x,ahead)-4*Math.log1p(Math.exp(-Math.abs(x-ahead)/4))
      }
''')
 sub('cars:f.list.map(q=>({...q,offset:q.x-f.mx})),','''cars:f.list.map(q=>{
    const v0=q.c?.pos?Math.max(0,q.s*(q.x-q.c.pos(f.t-.1)[0])*10):f.speed/3.6
    const rank=f.list.filter(a=>a.s===q.s&&a.c?.laneCenter===q.c?.laneCenter&&q.s*(a.x-q.x)>0).length
    return {...q,offset:q.x-f.mx,v0,lag64:v0<.5?.38+rank*.94:0}
   }),''')
 span("  const list=VM==='quiet'?[]:e.cars.map","  return {G:null,t:e.time", """  const list=VM==='quiet'?[]:e.cars.map(q=>{
    const v=q.c?.cruise??(60/3.6),u=Math.max(0,e.time-q.lag64)
    const duration=Math.max(.8,1.5*Math.abs(v-q.v0)/(q.c?.bus?1.9:2.8))
    const a=Math.min(1,u/duration)
    const meters=q.v0*e.time+(v-q.v0)*(duration*(a*a*a-.5*a*a*a*a)+Math.max(0,u-duration))
    return {...q,x:q.offset+q.s*meters-e.d,brake64:e.time<q.lag64?1:0}
  })
  const fronts=new Map()
  for(const q of [...list].sort((a,b)=>b.s*b.offset-a.s*a.offset)){
    const lane=q.c?.laneCenter??q.y,ahead=fronts.get(lane)
    if(ahead){
      const gap=q.c?.bus||ahead.c?.bus?9.4:7.3
      // Smooth gap cap with zero displacement for a stationary follower.
      const moved=Math.max(0,q.s*(q.x+e.d-q.offset))
      const clearance=q.s*(ahead.x-q.x)-gap
      q.x-=q.s*4*Math.log1p(-Math.expm1(-moved/4)*Math.exp(-clearance/4))
    }
    fronts.set(lane,q)
    q.travel=q.s*(e.start+q.x+e.d-(q.x0??0))
  }
""")
 sub('  box(bus,0xef4345,side*.96,.93,3.973,.17,.46,.04)', '''  const rear64=box(bus,0xef4345,side*.96,.93,3.973,.17,.46,.04)
  bus.userData.brakeLamp??=new T.MeshStandardMaterial({color:0xba2330,emissive:0xd31118})
  rear64.material=bus.userData.brakeLamp''')
 span(' let brake=0\n if(live&&q.c?.pos',' lamp.emissiveIntensity=', ''' let brake=q.brake64??0
 if(live&&q.c?.pos&&t>=.04){
  const dt=Math.min(.18,t/2)
  const x1=q.c.pos(t-dt)[0],x2=q.c.pos(t-2*dt)[0]
  const speed=(q.x-x1)*q.s/dt, decel=(2*x1-x2-q.x)*q.s/(dt*dt)
  const a=Math.max(0,Math.min(1,(decel-.35)/1.25))
  brake=Math.max(a*a*(3-2*a),Math.min(1,Math.max(0,1-speed/.8)))
 }
''')
 return s
