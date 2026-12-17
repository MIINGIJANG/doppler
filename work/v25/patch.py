from pathlib import Path
base=Path('work/v25')
def patch(s):
 def edit(a,b,count=1):
  nonlocal s
  assert s.count(a)==count,(a,s.count(a));s=s.replace(a,b)
 edit('  if (o.traffic || o.live) {',(base/'traffic.js').read_text()+'  if (o.traffic || o.live) {')
 edit('    for (let c = 0; c < 4; c++) {','    for (let c = 0; c < 4; c++) {')
 edit('      src.push({ pos: (te) => [vm * te + x0 + vr * te, y, 0.3], amp: db(L) * 7.5 * 1.6, sig });\n      trafCars.push({ pos: (te) => [vm * te + x0 + vr * te, y, 0], horn: c === 0 });','''      const plan=trafficPlan(y,vm+vr,x0);
      if(!plan)continue;
      src.push({pos:plan.pos,amp:db(L)*7.5*1.6,sig,tyres:true,cruise:v});
      trafCars.push({...plan,horn:c===0});''')
 edit('const trafCars = [];','const trafCars = [];')
 edit('  // ---- outside -> each window','''  if(kind==='horn')trafCars.push({pos:src[0].pos,sign:1,horn:true});
  // ---- outside -> each window''')
 edit('    const geo = xr ?', '    const geo = xr ?')
 edit('const geo = xr ?', 'const geo = xr ?',2)
 edit('geo.cars = trafCars; geo.wall = o.wall;', 'geo.cars = trafCars; geo.wall = o.wall;geo.sharedTracks=true;',2)
 edit('seed: o.seed | 0, ref, geo, err, dur,','''seed: o.seed | 0, ref, geo, driveScene:geo||{myX,yMe,psi:psiAt,cars:trafCars,sharedTracks:true,scene:SC,wall:o.wall,tunnel:!!o.tunnel,truck:TR?{y:TR.y,rel:te=>TR.x0+TR.v*te,l:TR.l}:null}, mySpd, err, dur,''')
 edit("const G0 = mode === 'sim' && simObj && simObj.geo,", "const G0 = mode === 'sim' && simObj && (simObj.driveScene||simObj.geo),")
 edit('  function carsAt(G, t, wait) {','''  function carsAt(G, t, wait) {
    if(G.sharedTracks)return G.cars.map(c=>{const p=c.pos(t);return {c,x:p[0],y:p[1],x0:c.pos(0)[0],s:c.sign,h:[c.sign,0]}});
''')
 edit('const nC = cabinDb(my, 0), n1 = cabinDb(my, 1), n2 = cabinDb(my, 2), hcf', 'const hcf')
 edit('        const nDb = 10 * Math.log10','''        const speed=L.mySpd?3.6*L.mySpd(i0/sr):my
        const nC=cabinDb(speed,0),n1=cabinDb(speed,1),n2=cabinDb(speed,2)
        const nDb = 10 * Math.log10''')
 edit('      const nz = nLow * bb[k]', '      const nz = nLow * bb[k]',2)
 edit('      let rv = 0; for (const cb of combs[k])', '      let rv = 0; for (const cb of combs[k])',2)
 edit('  const tap = (a, x) => { if (x < 0) return 0; const i = x | 0, f = x - i; return i + 1 < n', '  let roadGain=1;\n  const tap = (a, x) => { if (x < 0) return 0; const i = x | 0, f = x - i; return i + 1 < n')
 edit('    let mono = 0;\n    for (let k = 0; k < K;', '''    if(cross&&!cross.z&&!free&&(i&31)===0)roadGain=Math.pow(10,(cabinDb(3.6*mySpd(i/sr),closed?0:o.win==='openB'?2:1)-noiseDb)/20)
    let mono = 0;
    for (let k = 0; k < K;''')
 edit('CH[k][i] = micG[k] * (dry[k] + rvMix * rv * 0.25 + nz);','CH[k][i] = micG[k] * (dry[k] + rvMix * rv * 0.25 + roadGain*(nz-nMic*0) );')
 edit('      const nz = nLow * bb[k] + nMid * mm[k] + nRoar * rl2[k] + nHiss * (0.7 * w1 + 0.3 * rnd()) + nMic * rnd();\n      let rv','      const nz = roadGain*(nLow * bb[k] + nMid * mm[k] + nRoar * rl2[k] + nHiss * (0.7 * w1 + 0.3 * rnd())) + nMic * rnd();\n      let rv')
 edit('roadGain*(nz-nMic*0) ', 'nz')
 edit("v: cross ? 0 : -(1.5 + 1.5 * (rnd() + 1) / 2)", "v: cross ? 0 : -Math.min(vm,1.5 + 1.5 * (rnd() + 1) / 2)")
 edit('    if (TR && q < nSir && !Cn) dif *= truckLoss(P, X, te);',"""    if (TR && q < nSir && !Cn) dif *= truckLoss(P, X, te);
    if(S.tyres){
      const actual=Math.abs(S.pos(te+.025)[0]-S.pos(te-.025)[0])*20
      dif*=Math.pow(Math.max(.22,Math.min(1,actual/S.cruise)),1.25)
    }""")
 return s
if __name__=='__main__':
 (base/'physical.html').write_text(patch(Path('work/original/index.html').read_text()))
