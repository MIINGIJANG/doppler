def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('const trafficPlan = (laneY, speed, origin) => {','const trafficPlan = (laneY, speed, meeting) => {')
 sub('const side = laneY < 5 ? 1 : -1, mag=Math.abs(speed);','const side = laneY < 5 ? 1 : -1;')
 sub('    const front=trafCars.filter', '''    // Pick once per vehicle. Tyre synthesis, wheel rotation and replay use this same path.
    const id=trafCars.length,bus=side<0&&y>8&&(id%5===0||id===4)
    const target=bus?48:y===3.5?71:y===-3.5?53:y===7?73:y===10.5?64:56
    const preferred=target+Math.round(Math.max(-3,Math.min(3,(Math.abs(speed)*3.6-60)*.18)))
    const candidates=Array.from({length:39},(_,i)=>i+40)
    const free=candidates.filter(k=>Math.abs(k-o.my)>=4&&trafCars.every(c=>Math.abs(c.cruise*3.6-k)>=4))
    const mag=free.sort((a,b)=>Math.abs(a-preferred)-Math.abs(b-preferred))[0]/3.6
    const origin=(vm-side*mag)*meeting
    const front=trafCars.filter''')
 sub('const limit=side*XI-14.4;', 'const limit=side*XI-(bus?16.1:14.4);')
 sub('const ahead=side*front.pos(t)[0]-7.3','const ahead=side*front.pos(t)[0]-(bus||front.bus?9.4:7.3)')
 sub('return {pos:position,sign:side,laneCenter:y};','return {pos:position,sign:side,laneCenter:y,cruise:mag,bus};')
 sub(' / 2, x0 = -vr * tp;', ' / 2;')
 sub('const L = 70 + 30 * Math.log10(Math.max(v * 3.6, 20) / 50),','const plan=trafficPlan(y,vm+vr,tp);\n      const L = 70 + 30 * Math.log10(Math.max((plan?.cruise??v) * 3.6, 20) / 50),')
 sub('      const plan=trafficPlan(y,vm+vr,x0);','')
 sub('sig,tyres:true,cruise:v','sig,tyres:true,cruise:plan.cruise')
 sub('v: cross ? 0 : -Math.min(vm,1.5','v: cross ? (cross.z?-Math.min(vm,2.5):0) : -Math.min(vm,1.5')
 i=s.index('  const IDLE_CARS =');j=s.index('  const still =',i)
 s=s[:i]+'''  const IDLE_CARS = [[3.5,1,25,72],[-3.5,1,18,52],[-3.5,1,-50,52],[7,-1,60,69],[10.5,-1,0,47],[14,-1,-50,56]]
  function idleCars(){
    const vm=(opt.my||(home58?60:0))/3.6
    return IDLE_CARS.map(([y,s,x0,kph],i)=>{
      // Bounded offsets prevent the two cars in the right lane from catching each other.
      const wave=i===1||i===2?(i===1?1:-1)*12*Math.sin(idleS/9):0
      const travel=kph/3.6*idleS+wave
      const x=((x0+s*travel-vm*idleS+60)%260+260)%260-60
      return {x,y,h:[s,0],s,travel,previewKey:i}
    }).filter(q=>home58||!opt.truck||q.y!==-3.5)
  }
''' +s[j:]
 sub('const transit=q.s===-1&&q.y>8&&(key%5===0||key===4)','const transit=q.c?.bus??(q.s===-1&&q.y>8&&(key%5===0||key===4))')
 sub('opt.truck?{y:-3.5,rel:()=>6}:null','opt.truck?{y:-3.5,rel:()=>((30-idleS*2.5+60)%260+260)%260-60}:null')
 sub("const list=VM==='quiet'?[]:e.cars.map(q=>({...q,x:q.offset+(q.s-1)*e.d,travel:(q.travel??0)+e.d}))", """const list=VM==='quiet'?[]:e.cars.map(q=>{
    const meters=e.d*(q.c?.cruise??(60/3.6))/(60/3.6)
    return {...q,x:q.offset+q.s*meters-e.d}
  })
  const fronts=new Map()
  for(const q of [...list].sort((a,b)=>b.s*b.offset-a.s*a.offset)){
    const lane=q.c?.laneCenter??q.y,ahead=fronts.get(lane)
    if(ahead)q.x=q.s*Math.min(q.s*q.x,q.s*ahead.x-(q.c?.bus||ahead.c?.bus?9.4:7.3))
    fronts.set(lane,q)
    q.travel=q.s*(e.start+q.x+e.d-(q.x0??0))
  }""")
 sub('traffic.indexOf(q.c):i,key=id<0?i:id','traffic.indexOf(q.c):(q.previewKey??i),key=id<0?i:id')
 return s
