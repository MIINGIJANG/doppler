// Deterministic held-out cases. The IDs/seeds are distinct from archived
// 4800–5135 development audio and the v7 matrix. Freeze the manifest before
// tuning. Do not compare the two held-out runs until a candidate is fixed.
const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const make=require('../v25/cases.cjs');
const root='work/v26/',manifest=root+'overpass-holdout-cases.json';
const ctx=['pass','oncoming','crossL','passR','crossR','opp2','approach','opp3'];
const sirens=['wail','yelp','hilo'],wins=['closed','openL','openR','openB'];
function caseAt(n){
 const key=712013+n*7919;
 let {opts,place}=make(key);
 const k=n<36?'over':n<52?ctx[(n-36)%ctx.length]:n%2?'noise':'horn';
 const nm=n%36, s=nm%3, band=Math.floor(nm/3)%4, speed=Math.floor(nm/12);
 const closed=band<2, win=closed?'closed':wins[1+(nm+speed)%3];
 const my=[35,60,80][speed],ev=[55,75,105][(speed+band+s)%3];
 const music=n%4===1||n%7===0, canc=n%2===0;
 const switchTime=n%5===0?4.25:null;
 opts={...opts,seed:key+78601,live:true,music:true,my,ev,siren:sirens[s],win,wall:n%5===1?'both':n%7===0?'R':false,tunnel:n>=36&&n%4===2,truck:n%6===1||n%7===3};
 if(['pass','passR','approach'].includes(k))opts.ev=Math.max(opts.my+15,opts.ev);
 return {id:n,k,opts,place,canc,music,switchTime};
}
const expected=Array.from({length:72},(_,n)=>caseAt(n));
if(process.argv[2]==='freeze'){
 const buf=JSON.stringify(expected,null,2)+'\n';
 if(fs.existsSync(manifest))assert.equal(fs.readFileSync(manifest,'utf8'),buf);else fs.writeFileSync(manifest,buf,{flag:'wx'});
 console.log(crypto.createHash('sha256').update(buf).digest('hex'),expected.length);
 process.exit(0);
}
const got=JSON.parse(fs.readFileSync(manifest,'utf8'));assert.deepEqual(got,expected);
const [html,sh,nn]=process.argv.slice(2),shard=+sh||0,count=+nn||1;
const src=fs.readFileSync(html,'utf8').split('<script>\n{')[1].split('const $ = (id)')[0];
const {simulate,liveCtl,liveMix,analyzeBuffers,nlmsLive,simTruth,driveReading}=new Function(src+';return {simulate,liveCtl,liveMix,analyzeBuffers,nlmsLive,simTruth,driveReading}')();
const sr=22050;
for(const c of got){
 if(c.id%count!==shard)continue;
 const L=simulate(c.k,sr,c.place,c.opts);assert.ok(L.live&&!L.err);
 const ctl=liveCtl({aL:+['openL','openB'].includes(c.opts.win),aR:+['openR','openB'].includes(c.opts.win),gM:+c.music,gS:1,gT:1});
 if(c.switchTime!==null){ctl.set(c.switchTime,'aL',1);ctl.set(c.switchTime+1.5,'gM',+!c.music);}
 const mix=liveMix(L,ctl);mix.render(L.n);
 const S=c.canc?mix.MIC.map(x=>{const y=new Float32Array(L.n);nlmsLive(256,.3,sr)(x,mix.RP,0,L.n,y);return y;}):mix.CH;
 const R=analyzeBuffers(S,sr,L.geom,L.yawAt,L.spdAt);assert.ok(R.length&&R.every(r=>Number.isFinite(r.t)&&Number.isFinite(r.score)));
 const positives=R.filter(r=>r.detected);
 let near=null, range=Infinity;
 if(L.geo){for(let t=0;t<L.n/sr;t+=.025){const a=simTruth(L.geo,t);if(a.r<range){range=a.r;near=t;}}}
 const during=near===null?0:positives.filter(r=>Math.abs(r.t-near)<=2).length;
 if(c.k==='over'||c.k.startsWith('cross'))for(const r of positives){const x=driveReading(r,L.geo);assert.ok(x.limited&&x.dir===null&&x.displayDir===null);}
 console.log(JSON.stringify({id:c.id,kind:c.k,siren:c.opts.siren,win:c.opts.win,place:c.place,seed:c.opts.seed,canc:c.canc,music:c.music,my:c.opts.my,ev:c.opts.ev,sirenDb:c.opts.sirenDb,frames:R.length,closest:near,first:positives[0]?.t??null,detFrames:positives.length,during,peak:Math.max(...R.map(r=>r.score)),noSiren:!L.geo}));
}
