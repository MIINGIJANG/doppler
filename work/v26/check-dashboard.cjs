// Entry point event regression. UI, speaker and clock are simulated, and no
// hardware devices are accessed. The mixer, analysis and button logic are real.
const fs=require('node:fs'),assert=require('node:assert/strict');
const src=fs.readFileSync(process.argv[2],'utf8').split('<script>\n{')[1].split('</script>')[0];
function part(a,b){let i=src.indexOf(a),j=src.indexOf(b,i+1);assert.ok(i!==-1&&j>i,a);return src.slice(i,j)}
const noop=()=>{}, els=new Map(),hooks=new Map();
const element=k=>{if(!els.has(k))els.set(k,{style:{},dataset:{},classList:{add:noop,remove:noop,toggle:noop},parentNode:{classList:{toggle:noop}},getAttribute(k){return this[k]},setAttribute(k,v){this[k]=String(v)},click(){return this.onclick?.()},addEventListener(t,f){if(!hooks.has(k))hooks.set(k,[]);hooks.get(k).push(f)},querySelector:()=>element('radar'),querySelectorAll:()=>[],append:noop});return els.get(k)};
const scenarios=['pass','crossL','crossR','horn','noise','over'], lanes=scenarios.map(k=>Object.assign(element('lane-'+k),{dataset:{s:k}})),presets=scenarios.map(k=>Object.assign(element(k),{dataset:{preset:k}}));
const document={getElementById:element,querySelector(q){return q.includes('data-s=')?element('lane-'+q.split('"')[1]):element(q)},querySelectorAll(q){return q==='[data-s]'?lanes:q==='[data-preset]'?presets:[]}};
let call,id=0;const requestAnimationFrame=f=>(call=f,++id),cancelAnimationFrame=()=>{call=null};
class AudioContext{constructor(){this.currentTime=0}resume(){}createGain(){return{gain:{cancelScheduledValues:noop,setTargetAtTime:noop},connect:noop,disconnect:noop}}createBuffer(n,l){return {getChannelData:()=>new Float32Array(l)}}createBufferSource(){return{start:noop,stop:noop,connect:noop}}}
const code=[src.slice(0,src.indexOf('function draw(arr,')),
 'const draw=()=>{},paintRoad=()=>{},askTilt=()=>{},placeMode="fb",navigator={},setInterval=()=>0,clearInterval=()=>{},MutationObserver=class{observe(){}};',
 part('function heardT(a)', '// lane dashes'),part('let prepID=0','function playLoaded()'),
 "function playLoaded(){return playLive()}",
 part("document.querySelectorAll('[data-s]').forEach(b => b.onclick","// ----- phone placement:"),
 part("function setRoadSpeed()", "$('file').onchange"),
 part('var liveRun = null','// ---- v11: road conditions'),
 part('  const k = b.dataset.env','  paintEnv(null);').replace('  const k = b.dataset.env','function env(b){ const k = b.dataset.env')+'}',
 src.slice(src.indexOf(';(()=>{\n const liveCard=document.querySelector'),src.lastIndexOf('\n}')).trim()
].join('\n');
const init=new Function("document","window","requestAnimationFrame","cancelAnimationFrame",code+
';return {env,clock:t=>{actx.currentTime=t},state:()=>({scenario,active:!!liveRun,paused:!!livePaused,frames:results.length})}');
const $=element, driver=init(document,{AudioContext},requestAnimationFrame,cancelAnimationFrame);
$('optCancel').checked=true;$('quietRun').setAttribute('aria-pressed','true');
async function run(){
 $('lane-crossL').click();assert.equal(driver.state().scenario,'crossL');
 const prep=$('play').click();assert.ok($('play').disabled);
 $('lane-horn').click();await prep;assert.ok(!$('play').disabled&&!driver.state().active);
 $('lane-crossR').click();await $('play').click();assert.equal(driver.state().active,true);
 assert.equal(globalThis.driveOutput.gain.value,0);
 for(let i=1;i<=22;i++){driver.clock(i);call();}
 assert.ok(driver.state().frames>1500);
 console.log('Synthetic t=22s:', $('state').textContent, $('sSide').textContent);
 assert.equal($('sSide').textContent,'판단 보류');assert.match($('driveSpeed').textContent,/km\/h$/);assert.match($('driveRange').textContent,/ m$/);
 $('lane-crossR').click();assert.equal(driver.state().active,true);
 $('lane-over').click();assert.equal(driver.state().active,false);assert.equal(call,null);assert.equal($('runClock').textContent,'대기');assert.equal($('sSide').textContent,'–');assert.equal(driver.state().frames,0);
 $('lane-crossR').click();await $('play').click();driver.clock(23);call();
 $('stop').click();assert.ok(driver.state().paused);assert.equal(call,null);
 await $('play').click();assert.ok(driver.state().active);$('stop').click();
 driver.env({dataset:{env:'truck'},getAttribute:noop,setAttribute:noop});
 assert.ok(!driver.state().paused&&!driver.state().active);assert.equal($('play').textContent,'시작');
 console.log('Passed: preparation cancellation, held reading on live path, unchanged/changed environment selections, pause, resume, paused environment change, muted output.');
}
run().catch(err=>{console.error(err);process.exitCode=1})

