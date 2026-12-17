const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const [baseFile,candidate]=process.argv.slice(2);
const html=fs.readFileSync(baseFile,'utf8'),src=html.split('<script>\n{')[1].split('const $ = (id)')[0];
const {simulate}=new Function(src+';return {simulate}')();
const primitive=fs.readFileSync(__dirname+'/check-dashboard.cjs','utf8');
function harness(file){
 const base=primitive.slice(primitive.indexOf('const src'),primitive.indexOf('const $=element, driver=init'));
 let code=base.replace('process.argv[2]','file');
 code=code.replace('class AudioContext{','const heard=[];class AudioContext{');
 code=code.replace('createBuffer(n,l){return {getChannelData:()=>new Float32Array(l)}}','createBuffer(n,l){const ch=Array.from({length:n},()=>new Float32Array(l));heard.push(...ch);return {getChannelData:i=>ch[i]}}');
 const link=";return {env,load:(s,p,opts,L)=>{scenario=s;place=p;Object.assign(opt,opts);mode='sim';simObj=L;simKey=simK();lv.aL=+['openL','openB'].includes(opts.win);lv.aR=+['openR','openB'].includes(opts.win);lv.gM=+opts.qaMusic;syncLive()},act:(k,v)=>setLive(k,v),snapshot:()=>({raw:lastSim.sig,results:lastSim.res.slice(),len:lastSim.len}),clock:t=>{actx.currentTime=t},state:()=>({scenario,active:!!liveRun,paused:!!livePaused,frames:results.length})}";
 code=code.slice(0,code.indexOf("const init=new Function"))+'const init=new Function("document","window","requestAnimationFrame","cancelAnimationFrame",code+'+JSON.stringify(link)+');';
 return new Function('file','require','fs','assert',code+';return {els:element,heard,driver:init(document,{AudioContext},requestAnimationFrame,cancelAnimationFrame),frame:()=>call?.()}')(file,require,fs,assert);
}
function hash(chs,len){
 const h=crypto.createHash('sha256');
 for(const c of chs){const a=typeof len==='number'?c.subarray(0,len):c;h.update(Buffer.from(a.buffer,a.byteOffset,a.byteLength))}
 return h.digest('hex');
}
async function stream(file,opts,L,clean){
 const {els,heard,driver,frame}=harness(file);
 driver.load(opts.kind,opts.place,opts,L);
 els('optCancel').checked=clean;els('optDuck').checked=false;els('quietRun').setAttribute('aria-pressed','true');
 await els('play').click();assert.ok(driver.state().active);
 for(let t=.25;t<=L.dur+.75;t+=.25){
  driver.clock(t);frame();
  if(opts.switches&&t===1.25)driver.act('aL',0);
  if(opts.switches&&t===1.5)driver.act('aR',1);
  if(opts.switches&&!opts.forceMute&&t===2.25)driver.act('gM',1);
 }
 const q=driver.snapshot();assert.ok(q.len>0&&q.results.length);
 return {signal:hash(q.raw,q.len),audible:hash(heard),det:q.results.filter(r=>r.detected).length,frames:q.results.length,
   first:q.results.find(r=>r.detected)?.t??null, outputChunks:heard.length, len:q.len};
}
(async()=>{
 const defaults={my:60,ev:80,place:'fb',kind:'pass',siren:'wail',win:'closed',wall:false,tunnel:false,truck:false,traffic:true,live:true,mics:2,music:true,yaw:'weave',seed:1,qaMusic:true};
 const options=[
  {...defaults,kind:'noise',my:0,ev:40,win:'openL',wall:'R',tunnel:true,siren:'yelp'},
  {...defaults,kind:'noise',tunnel:true,truck:true},
  {...defaults,kind:'horn',my:80,ev:100,win:'openL',seed:31,qaMusic:false,switches:true},
  {...defaults,kind:'pass',wall:'both',my:40,ev:100},
  {...defaults,kind:'oncoming',qaMusic:false,tunnel:true,siren:'yelp'},
  {...defaults,kind:'crossL',win:'openB',place:'lr',truck:true},
  {...defaults,kind:'over',wall:'both',my:80,ev:100,win:'openB',place:'lr',siren:'hilo',truck:true,seed:31},
 ];
 for(const opt of options){
  const L=simulate(opt.kind,22050,opt.place,opt),a=await stream(baseFile,opt,L,true),b=await stream(baseFile,opt,L,false),c=await stream(candidate,opt,L,true),d=await stream(candidate,opt,L,false);
  assert.deepEqual(a,c,'default playback and analyzed samples unchanged');
  const e=await stream(baseFile,{...opt,qaMusic:false,forceMute:true},L,false);
  assert.equal(d.signal,e.signal,'mixed listening analysis bit-identical to road-only baseline');
  assert.equal(d.audible,b.audible,'mixed listening audio identical');
  assert.deepEqual([d.det,d.first,d.frames],[e.det,e.first,e.frames],'detection and timing identical to the previous no-music mixed baseline');
  const key=opt.kind+'_'+opt.my+'_'+opt.ev;
  console.log(JSON.stringify({key,music:opt.qaMusic,switches:!!opt.switches,mixedBefore:b.det,mixedAfter:d.det,defaultUnchanged:c.det,noMusicReference:e.det,processed:d.frames,defaultSignal:a.signal===c.signal,rawAudible:b.audible===d.audible,referenceSignal:e.signal===d.signal}));
 }
})().catch(e=>{console.error(e);process.exitCode=1});
