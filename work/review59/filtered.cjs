// Standalone full synth/analyzer sample of all route families and every
// exposed setting value. The matrix test checks all base combinations first.
const fs=require('node:fs'),assert=require('node:assert/strict');
const modes=['crossL','crossR','opp3','opp2','oncoming','pass','approach','passR','over','horn','noise'];
const html=fs.readFileSync(process.argv[2],'utf8'),src=html.split('<script>\n{')[1].split('const $ = (id)')[0];
const {simulate,liveCtl,liveMix,analyzeBuffers,driveReading,nlmsLive,simTruth}=new Function(src+';return {simulate,liveCtl,liveMix,analyzeBuffers,driveReading,nlmsLive,simTruth}')();
const present=new Function('driveReading','return '+html.slice(html.indexOf('function presentDrive('),html.indexOf('function playLive()')))(driveReading)
const sr=22050
for(let id=+process.argv[3];id<24;id+=4){
 const j=id>>3,k=['pass','crossL','crossR','over','pass','approach','horn','noise'][id%8],w=['closed','openL','openR','openB'][(id+j)%4],music=!!((id+j)%2),tunnel=id%8===4||id%8===7&&j===1,neg=['horn','noise'].includes(k)
 const L=simulate(k,sr,'fb',{live:true,traffic:true,win:w,music:true,truck:false,yaw:'weave',my:60,ev:80,siren:['wail','yelp','hilo'][j],mics:2,wall:false,tunnel,seed:5901+id})
 const ctl=liveCtl({aL:+['openL','openB'].includes(w),aR:+['openR','openB'].includes(w),gS:1,gT:1,gM:+music})
 const M=liveMix(L,ctl);M.render(L.n)
 const res=analyzeBuffers(M.MIC.map(ch=>{const out=new Float32Array(L.n);nlmsLive(256,.3,sr)(ch,M.RP,0,L.n,out);return out}),sr,L.geom,L.yawAt,L.spdAt)
 let weak=null,first=null,dist=null,held=0,n=0,err=0,events=0,on=false,near=Infinity,approach=0,recede=0,last=Infinity,delta=0
 for(const f of res){
 const r=present(f,L.geo),a=neg?null:simTruth(L.geo,r.t)
 if(a){assert(Number.isFinite(a.r));if(a.r<last)approach++;else recede++;last=a.r;near=Math.min(near,last);delta=Math.max(delta,Math.abs(L.driveScene.myX(r.t)-L.geo.myX(r.t)))}
 if(r.detected&&!on)events++;on=r.detected
 if(!on){weak=null;continue}
 if(r.score<.3)weak??=r.t;else if(weak!=null&&(r.score>=.45||r.t-weak<.35))weak=null; if(weak!=null&&r.t-weak>=.35)r.displayDir=null
 if(first==null){first=r.t;dist=a?.r??null}
 n++;if(r.displayDir==null||!a)held++;else err+=Math.acos(Math.cos(a.th-r.displayDir*Math.PI/4))*180/Math.PI
 }
 fs.writeFileSync(__dirname+'/filtered/'+id+'.json',JSON.stringify({id,k,w,music,tunnel,tone:neg?'none':['wail','yelp','hilo'][j],first,dist,n,held,events,mae:n>held?err/(n-held):null,near,approach,recede,delta}))
}
