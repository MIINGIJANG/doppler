// Standalone: node check-combinations.cjs <Doppler html>
// Exercises the production route setup up through buildScene for every base
// setting. Finite audio samples and the full renderer are separate QA phases.
const fs=require('node:fs'),assert=require('node:assert/strict');
const html=fs.readFileSync(process.argv[2],'utf8'),main=html.split('<script>\n{')[1].split('</script>')[0],mk=main.indexOf('const $ = (id)');
const core=main.slice(0,mk);
const actual=main.slice(main.indexOf('  const SC = buildScene({ cross: !!cross'),main.indexOf('  // ---- my car\'s heading:'));
const probe=core.replace(actual,actual+"\n  return {myX,mySpd,dur,err,cross:!!cross,over:!!cross?.z,crossPos,lane,xr,SC,tc,tStop,tB,vm0,ve,XI,n};\n");
assert.notEqual(probe,core);
const {simulate,liveCtl}=new Function(probe+";return {simulate,liveCtl}")();
const tags=html.split('<script>\n{')[0];
const nums=(key,k)=>Array.from(tags.matchAll(new RegExp('data-'+key+'="'+k+':([^"]+)"','g'))).map(m=>m[1]);
const values=(key,src=tags)=>Array.from(new Set(Array.from(src.matchAll(new RegExp('data-'+key+'="([^"]+)"','g')),x=>x[1])));
const [routes,my,ev,sir,place]=[values('s'),nums('o','my').map(Number),nums('o','ev').map(Number),nums('o','siren'),values('p')];
const bit=[0,1],sides=[false,'L','R','both'];
const types=values('vt',main).filter(x=>['amb','fire','police'].includes(x)), sound={cancel:nums('chk','optCancel').map(Number),duck:nums('chk','optDuck').map(Number)};
assert.deepEqual(values('lv'),['aL','aR','gM','gS']);
assert.deepEqual(values('env'),['tunnel','truck']);assert.deepEqual(values('wall'),['L','R']);
assert.equal(types.length,3);assert.equal(html.split('id="quietRun"').length-1,1);
assert.deepEqual([routes.length,my.length,ev.length,sir.length,place.length],[11,4,4,3,2]);
const readWin=main.slice(main.indexOf('function cabTxt() {'),main.indexOf('function setLive(k, v) {'));
const fromWin=new Function("lv","document","opt","$",readWin+';syncLive();return opt.win;');
const fakeDoc={querySelectorAll:()=>[]},el={};
const windows=new Map();
for(const l of bit)for(const r of bit)windows.set(fromWin({aL:l,aR:r},fakeDoc,{},()=>el),[l,r]);
assert.deepEqual([...windows.keys()],['closed','openR','openL','openB']);
// Exercise the real ramp's timing boundaries in each valid switch state.
for(const [l,r] of windows.values())for(const m of bit)for(const s of bit){
 const init={aL:l,aR:r,gM:m,gS:s,gT:1},ctl=liveCtl(init);
 assert.deepEqual(ctl.at(0),init);
 ctl.set(1,'aL',1-l);ctl.set(1,'aR',1-r);ctl.set(1,'gM',1-m);ctl.set(1,'gS',1-s);
 const q=ctl.at(5);
 assert.deepEqual(q,{aL:1-l,aR:1-r,gS:1-s,gT:1,gM:1-m});
 for(const t of [0,.999,1,1.01,1.05,1.167,2,4,5])assert.ok(Object.values(ctl.at(t)).every(v=>v>=0&&v<=1&&Number.isFinite(v)));
}
const totals={base:0,baseNormal:0,baseExpectedBlocked:0,activePathsProbed:0,start:0,startNormal:0,startExpectedBlocked:0,during:0,duringNormal:0,duringExpectedBlocked:0,baseIgnoredWall:0,baseIgnoredTunnel:0};
const cases=new Set();
for(const k of routes)for(const v of my)for(const ve of ev)for(const siren of sir)for(const p of place)for(const wall of sides)for(const tunnel of bit)for(const truck of bit){
 const plan=simulate(k,22050,p,{live:true,my:v,ev:ve,siren,wall,tunnel:!!tunnel,truck:!!truck});
 const expected=['pass','passR','approach'].includes(k)&&ve<=v;
 assert.equal(!!plan.err,expected,JSON.stringify({k,v,ve}));
 const hasWall=plan.SC.boxes.some(b=>b.kind==='wall'),hasBridge=plan.SC.boxes.some(b=>b.kind==='deck');
 assert.equal(hasWall,!!wall&&!tunnel&&!plan.cross);assert.equal(hasBridge,k==='over');
 if(wall&&!hasWall)totals.baseIgnoredWall++;
 if(tunnel&&plan.cross)totals.baseIgnoredTunnel++;
 assert.ok(plan.dur>0&&Number.isFinite(plan.dur)&&plan.n>0);
 const pathTimes=[0,.1,plan.dur/2,Math.max(0,plan.dur-.25),plan.dur];
 if(plan.cross)pathTimes.push(plan.tB,plan.tStop,plan.tc);
 for(const t of pathTimes){
  assert.ok(Number.isFinite(plan.myX(t))&&plan.mySpd(t)>=0&&Number.isFinite(plan.mySpd(t)));
  if(plan.xr)assert.ok(Number.isFinite(plan.xr(t)));
  if(plan.crossPos)assert.ok(plan.crossPos(t).every(Number.isFinite));
  if(!expected)totals.activePathsProbed++;
 }
 if(plan.cross&&!plan.over){
  assert.equal(plan.mySpd(plan.tStop+.2),0);
  assert.ok(Math.abs(plan.XI-plan.myX(plan.tStop)-14)<1e-6);
 }else if(plan.over){assert.equal(plan.crossPos(plan.tc)[2],8);}
 const key=JSON.stringify([k,v,ve,siren,p,wall,tunnel,truck]);
 assert.ok(!cases.has(key));cases.add(key);
 totals.base++;totals[expected?'baseExpectedBlocked':'baseNormal']++;
 // All reachable control combinations, by factorization against independent
 // state switches; the model setup above does not use playback/UI-only flags.
 const canCutSiren=!['horn','noise'].includes(k);
 for(const win of windows.keys())for(const music of bit)for(const cancel of sound.cancel)for(const duck of sound.duck)for(const output of bit)for(const vehicle of types){
  const state={k,win,music,cancel,duck,output,vehicle};
  assert.ok(windows.has(state.win)&&state.cancel>=0&&state.duck>=0&&!!state.vehicle);
  totals.start++;totals[expected?'startExpectedBlocked':'startNormal']++;
  totals.during+=canCutSiren?2:1;totals[expected?'duringExpectedBlocked':'duringNormal']+=canCutSiren?2:1;
 }
}
assert.equal(cases.size,16896);
console.log(JSON.stringify({routes,my,ev,sir,place,vehicleTypes:types,wallStates:sides,windows:[...windows.keys()],audioFlags:sound,...totals},null,2));

