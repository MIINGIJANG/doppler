const fs=require('fs'),source=fs.readFileSync('work/extract52/before.html','utf8').split('<script>\n{')[1].split('const $ = (id)')[0];
const {simulate,liveCtl,liveMix,analyzeBuffers,nlmsLive}=new Function(source.replace('const sweep=this.geom', 'if(this.ridges?.frame%2===1)globalThis.dump.push(...this.P.subarray(0,56),...this.PL.subarray(0,208));const sweep=this.geom')+';makeMusic=n=>new Float32Array(n);return {simulate,liveCtl,liveMix,analyzeBuffers,nlmsLive}')();
const sr=22050
const rows=require('../hold51/plan.json').rows
for(const {id,kind,pos,...opt} of rows){
 if((id-1)%6!==+process.argv[2]||!((id-1)%20<6))continue
 const L=simulate(kind,sr,'fb',{...opt,live:true,music:false,traffic:true,mics:2,win:'closed',wall:false})
 const m=liveMix(L,liveCtl({aL:0,aR:0,gM:0,gT:1,gS:+(pos||kind==='horn')}))
 m.render(L.n>>1);m.render(L.n)
 const chs=m.MIC.map(x=>{let y=new Float32Array(L.n);nlmsLive(256,.3,sr)(x,m.RP,0,L.n,y);return y})
 globalThis.dump=[];analyzeBuffers(chs,sr,L.geom,L.yawAt,L.spdAt)
 fs.writeFileSync('work/extract52/dev/'+id,new Uint8Array(new Float32Array(dump).buffer))
}
