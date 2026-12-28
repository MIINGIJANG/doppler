 // 개발판 104: 첫 그림에 보이는 것의 셰이더만 한꺼번에 준비하고, 터널이나 비처럼 아직 안 보이는 것은 첫 그림이 나온 뒤 조금씩 준비한다
 const bag104=L=>({traverseVisible(){},traverse:f=>L.forEach(f)})
 const kin104=o=>[o.material.uuid,!!o.isInstancedMesh,!!o.instanceColor,!!o.geometry?.attributes.color,o.type].join(),done104=new Set()
 // 그림자는 three가 처음 그릴 때 제 재질을 만든다. 같은 조건의 재질로 미리 준비해 두면 그때 기다리지 않는다
 const veils104=L=>{const out=new Map(),back={[T.FrontSide]:T.BackSide,[T.BackSide]:T.FrontSide,[T.DoubleSide]:T.DoubleSide}
  for(const o of L){if(!o.castShadow||!o.isMesh||Array.isArray(o.material))continue
   const m=o.material,side=m.shadowSide??back[m.side],cut=m.alphaToCoverage?.5:m.alphaTest,own=o.customDepthMaterial,k=[own?.uuid,side,cut>0,m.map?.uuid,m.alphaMap?.uuid,!!o.isInstancedMesh,!!o.instanceColor].join();if(out.has(k))continue
   const v=own||new T.MeshDepthMaterial();Object.assign(v,{side,alphaTest:cut,map:m.map,alphaMap:m.alphaMap});out.set(k,Object.assign(Object.create(o),{material:v}))}
  return [...out.values()]}
 // 그림자를 그릴 때는 안개가 없다. 안개를 켠 채로 준비하면 다른 프로그램이 되어 헛일이 된다
 dark104=(L,cam)=>{const fog=scene.fog;scene.fog=null;try{return r.compileAsync(bag104(veils104(L)),cam,scene)}finally{scene.fog=fog}}
 const first104=(cam)=>{
  const L=[];scene.traverseVisible(o=>{if(o.material&&o.layers.test(cam.layers)&&o.material.visible!==false){L.push(o);done104.add(kin104(o))}})
  const jobs=[r.compileAsync(bag104(L),cam,scene),dark104(L,cam)]
  for(const [m,to] of [[ao,shade],[end,null]]){quad.material=m;r.setRenderTarget(to);jobs.push(r.compileAsync(stage,flat))}
  return Promise.all([...jobs,pics104.wait])}
 // 한 번에 하나씩, 화면이 멈추지 않게 쉬어 가며 준비한다. 먼저 필요해지면 three가 그 자리에서 준비하므로 순서는 상관없다
 later104=()=>{
  const L=[],seen=new Set(done104);scene.traverse(o=>{if(!o.material||Array.isArray(o.material))return;const k=kin104(o);if(!seen.has(k)){seen.add(k);L.push(o)}})
  const turn=()=>{const n=r.info.programs.length,to=r.getRenderTarget();r.setRenderTarget(main);try{while(L.length&&r.info.programs.length===n)r.compile(bag104([L.shift()]),cam,scene)}finally{r.setRenderTarget(to)}if(L.length)setTimeout(turn,60);else globalThis.LATER104=true}
  setTimeout(turn,60)}
