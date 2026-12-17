  // Plan the tyre source and visible car together, in road metres, before acoustic rendering.
  // A smooth stop envelope limits deceleration at a crossing. No virtual lane swaps at playback.
  const trafficPlan = (laneY, speed, origin) => {
    const side = laneY < 5 ? 1 : -1, mag=Math.abs(speed);
    const choices=side>0?[3.5,-3.5]:[7,10.5,14];
    const lanes=choices.sort((a,b)=>Math.abs(a-laneY)-Math.abs(b-laneY));
    const occupied=(y)=> (TR && y===TR.y) || (lane && y===lane.y) || (kind==='horn'&&y===3.5);
    const available=lanes.filter(y=>!occupied(y));
    if(!available.length&&TR&&side>0)available.push(TR.y);
    if(!available.length)return null;
    const y=available.find(y=>!trafCars.some(q=>q.pos(0)[1]===y))??available[0];
    const front=trafCars.filter(q=>q.pos(0)[1]===y).at(-1) || (TR&&TR.y===y ? {pos:t=>[truckX(t)-4.5,y,.3]} : null);
    const limit=side*XI-14.4;
    const braking=cross&&!cross.z;
    // A new arrival always joins from behind an existing queue.
    let start=side*origin;
    if(front)start=Math.min(start,side*front.pos(0)[0]-Math.max(12,1.4*mag));
    if(braking)start=Math.min(start,limit-mag*mag/6-1);
    const zone=mag*mag/6,stopStart=(limit-zone-start)/mag;
    const position=t=>{
      const u=Math.max(0,Math.min(mag/3,t-stopStart))
      let x=braking&&t>stopStart?limit-zone+mag*u-1.5*u*u:start+mag*t
      if(front){
        const ahead=side*front.pos(t)[0]-7.3
        x=.5*(x+ahead-Math.hypot(x-ahead,1.6))
      }
      return [side*x,y,.3]
    }
    return {pos:position,sign:side};
  };
