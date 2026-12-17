// Reproduces three v7 false alarms with everything except the music path held fixed.
const fs=require('node:fs'),assert=require('node:assert/strict');
const html=fs.readFileSync(process.argv[2],'utf8'),src=html.split('<script>\n{')[1].split('const $ = (id)')[0];
const {simulate,liveCtl,liveMix,analyzeBuffers,nlmsLive}=new Function(src+';return {simulate,liveCtl,liveMix,analyzeBuffers,nlmsLive}')();
const sr=22050;
const cases=[
 {id:39,k:'horn',wall:false,tunnel:false,truck:false,my:80,ev:100,siren:'wail',win:'openL',seed:31,initialMusic:false,changes:true},
 {id:40,k:'noise',wall:'R',tunnel:true,truck:false,my:0,ev:40,siren:'yelp',win:'openL',seed:1,initialMusic:true},
 {id:42,k:'noise',wall:false,tunnel:true,truck:true,my:60,ev:80,siren:'wail',win:'closed',seed:1,initialMusic:true},
];
for(const x of cases){
 const L=simulate(x.k,sr,'fb',{...x,live:true,traffic:true,music:true,mics:2,yaw:'weave'});
 for(const mode of ['mixed','music-off','music-cancelled']){
  const aL=+['openL','openB'].includes(x.win),aR=+['openR','openB'].includes(x.win),gM=+(mode!=='music-off'&&x.initialMusic);
  const c=liveCtl({aL,aR,gM,gS:1,gT:1});
  if(x.changes){c.set(1.25,'aL',1-aL);c.set(1.5,'aR',1-aR);if(mode!=='music-off')c.set(2.25,'gM',1-gM);}
  const M=liveMix(L,c);M.render(L.n);
  const input=mode==='music-cancelled'?M.MIC.map(ch=>{const a=new Float32Array(L.n),nl=nlmsLive(256,.3,sr);nl(ch,M.RP,0,L.n,a);return a}):M.MIC;
  const res=analyzeBuffers(input,sr,L.geom,L.yawAt,L.spdAt),ds=res.filter(r=>r.detected);
  assert.ok(res.length&&res.every(r=>Number.isFinite(r.score)));
  console.log(JSON.stringify({id:x.id,kind:x.k,mode,frames:ds.length,first:ds[0]?.t??null}));
 }
}

