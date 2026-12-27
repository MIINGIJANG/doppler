const s=require('fs').readFileSync(process.argv[2],'utf8'),assert=require('node:assert')
const run=new Function('frame','t',`let idleX,idleS,exit58,home58,VM='drive',show=()=>{},resumeRoad=()=>{},$=()=>({});
${s.slice(s.indexOf(' function depart(){'),s.indexOf(' function driveFrame(tv)'))}
depart();exit58.time=t;return leaveFrame58().list`)
const idle=new Function('idleS','opt',`let home58=true;${s.slice(s.indexOf('  const IDLE_CARS ='),s.indexOf('  const still =',s.indexOf('  const IDLE_CARS =')))};return idleCars()`)
for(const sign of [-1,1]){
const f={G:{},mx:0,speed:60,list:[{x:0,y:4.04*sign,s:1,c:{laneCenter:3.5*sign,cruise:17}}]}
let last=4.04
for(let i=0;i<=80;i++){const y=run(f,i/20)[0].y*sign;if(!(y<=last+1e-12&&last-y<.017))console.log(i,y,last);assert(y<=last+1e-12&&last-y<.017);last=y}
assert.equal(last,3.5)}
