const fs=require('node:fs'),assert=require('node:assert/strict'),{createHash}=require('node:crypto');
const get=p=>{const v=fs.readFileSync(p,'utf8').split('<script>\n{')[1].split('const $ = (id)')[0];return new Function(v+';return {simulate,liveCtl,liveMix,analyzeBuffers,nlmsLive}')()};
const [_,x,p,q,sh,parts]=process.argv,B=get(p),A=get(q),shard=+sh||0,shards=+parts||1;
const hash=a=>{const h=createHash('sha256');for(const s of a)h.update(Buffer.from(s.buffer,s.byteOffset,s.byteLength));return h.digest('hex').slice(0,12);};
const kinds=['horn','noise'],wins=['closed','openL','openR','openB'],walls=[false,'L','R','both'];
const SR=22050;
for(let n=0;n<32;n++){
 if(n%shards!==shard)continue;
 const k=kinds[n>>4],win=wins[(n>>2)%4],speed=[0,40,60,80][n%4],wall=walls[(n+n/4|0)%4],truck=!!((n>>2)%2),seed=[1,31,99,150][n%4],place=n%2?'lr':'fb',music=!!(n%2);
 const opts={live:true,traffic:true,music,truck,yaw:'weave',my:speed,ev:80,siren:'wail',mics:2,wall,tunnel:true,seed,win};
 function measure(M,tunnel){
  const L=M.simulate(k,SR,place,{...opts,tunnel});
  const C=M.liveCtl({aL:+(win==='openL'||win==='openB'),aR:+(win==='openR'||win==='openB'),gS:1,gT:1,gM:+music});
  if(n%4===3){C.set(4,'aL',+(win!=='openL'&&win!=='openB'));C.set(7,'gM',+!music);}
  const R=M.liveMix(L,C);R.render(L.n);
  const measure=s=>{
   const res=M.analyzeBuffers(s,SR,L.geom,L.yawAt,L.spdAt);
   assert.ok(res.length&&res.every(r=>Number.isFinite(r.t)&&Number.isFinite(r.score)));
   return res.filter(r=>r.detected).length;
  };
  const d=R.MIC.map(sig=>{const out=new Float32Array(L.n);M.nlmsLive(256,.3,SR)(sig,R.RP,0,L.n,out);return out;});
  return {hash:hash(R.CH),frames:Math.floor(L.n/SR*100),mix:measure(R.CH),default:measure(d)};
 }
 const a=measure(B,true),b=measure(A,true);
 assert.notEqual(a.hash,b.hash);
 // Don't paper over a new false alert in either listening mode.
 assert.ok(b.mix<=a.mix&&b.default<=a.default,JSON.stringify({n,k,speed,win,wall,truck,seed,place,a,b}));
 console.log(JSON.stringify({n,k,speed,win,wall,truck,seed,place,music,a,b}));
}
