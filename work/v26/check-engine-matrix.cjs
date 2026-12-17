// Standalone full synth/analyzer sample of all route families and every
// exposed setting value. The matrix test checks all base combinations first.
const fs=require('node:fs'),assert=require('node:assert/strict');
const modes=['crossL','crossR','opp3','opp2','oncoming','pass','approach','passR','over','horn','noise'];
const html=fs.readFileSync(process.argv[2],'utf8'),src=html.split('<script>\n{')[1].split('const $ = (id)')[0];
const {simulate,liveCtl,liveMix,analyzeBuffers,driveReading,nlmsLive,simTruth}=new Function(src+';return {simulate,liveCtl,liveMix,analyzeBuffers,driveReading,nlmsLive,simTruth}')();
const shard=+process.argv[3]||0,nShards=+process.argv[4]||1;
const fmts=['wail','yelp','hilo'],win=['closed','openR','openL','openB'],walls=[false,'L','R','both'],sr=22050;
const coverage={};
function print(result){console.log(JSON.stringify(result));}
for(let c=0;c<modes.length*4;c++){
 if(c%nShards!==shard)continue;
 const j=c%4,k=modes[c>>2],i=c>>2,place=(i+j)%2?'lr':'fb',now=[0,40,60,80][j],after=[40,60,80,100][j];
 const wall=walls[(i+j)%4],w=win[(i*3+j)%4],siren=fmts[(i+j)%3],tunnel=!!((i+j*2+Math.floor(i/3))%2),truck=!!((i+Math.floor(j/2))%2),music=!!((i+j+Math.floor(i/2))%2);
 const opts={live:true,traffic:true,win:w,music:true,truck,yaw:'weave',my:now,ev:after,siren,mics:2,wall,tunnel,seed:j%2?31:1};
 const L=simulate(k,sr,place,opts),G=L.driveScene;
 assert.ok(L.live&&!L.err&&G&&L.n>1024&&L.geom.length===2);
 for(const t of [0,.1,L.dur/2,L.dur-.1]){
  assert.ok(Number.isFinite(G.myX(t))&&Number.isFinite(G.yMe(t))&&Number.isFinite(G.psi(t)));
  assert.ok(G.cars.every(q=>q.pos(t).every(Number.isFinite)&&[1,-1].includes(q.sign)));
 }
 const aL=+['openL','openB'].includes(w),aR=+['openR','openB'].includes(w),gM=+music;
 const ctl=liveCtl({aL,aR,gS:1,gT:1,gM});
 if(j===3){ctl.set(1.25,'aL',1-aL);ctl.set(1.5,'aR',1-aR);ctl.set(2.25,'gM',1-gM);}
 if(j===2&&!['horn','noise'].includes(k)){ctl.set(6,'gS',0);ctl.set(9,'gS',1);}
 const M=liveMix(L,ctl);M.render(Math.floor(L.n/2));M.render(L.n);
 for(const a of M.MIC)assert.ok(a.length===L.n&&a.every(v=>Number.isFinite(v)&&Math.abs(v)<=1.0001));
 const cancel=(i+j)%2;
 const input=cancel?M.MIC.map(ch=>{const d=new Float32Array(L.n);const f=nlmsLive(256,.3,sr),mid=L.n>>1;f(ch,M.RP,0,mid,d);f(ch,M.RP,mid,L.n,d);return d}):M.MIC;
 assert.ok(input.every(ch=>ch.every(Number.isFinite)));
 const res=analyzeBuffers(input,sr,L.geom,L.yawAt,L.spdAt);
 assert.ok(res.length>0);
 let found=0,hold=0;
 for(const frame of res){
  assert.ok(Number.isFinite(frame.t)&&Number.isFinite(frame.score),'analyzer numeric result');
  if(frame.dir)assert.ok(frame.dir.every(x=>Number.isFinite(x)&&x>=0)&&Math.abs(1-frame.dir.reduce((a,b)=>a+b,0))<.0001);
  if(frame.detected)found++;
  if(G.cross&&frame.detected){const r=driveReading(frame,L.geo);assert.equal(r.limited,true);assert.equal(r.displayDir,null);assert.equal(r.dir,null);hold++;}
 }
 if(G.pos){const t=L.dur/2,p=G.pos(t),a=simTruth(G,t);assert.ok(p.every(Number.isFinite)&&a.r>0&&Number.isFinite(a.th));}
 print({case:c,k,place,w,siren,wall,tunnel,truck,music,cancel,my:now,ev:after,traffic:G.cars.length,bands:L.geom.length,frames:res.length,detected:found,held:hold,alertWithoutSiren:!L.geo&&found>0});
}

