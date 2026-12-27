const s=require('fs').readFileSync(process.argv[2],'utf8'),assert=require('node:assert')
const run=new Function('frame','t',`let idleX,idleS,exit58,home58,VM='drive',show=()=>{},resumeRoad=()=>{},$=()=>({});
${s.slice(s.indexOf(' function depart(){'),s.indexOf(' function driveFrame(tv)'))}
depart();exit58.time=t;return leaveFrame58().list`)
const idle=new Function('idleS','opt',`let home58=true;${s.slice(s.indexOf('  const IDLE_CARS ='),s.indexOf('  const still =',s.indexOf('  const IDLE_CARS =')))};return idleCars()`)
let min=Infinity
for(let t=0;t<600;t+=.1){
 const a=idle(t,{my:60}),d=Math.abs(a[1].x-a[2].x);assert(Math.min(d,260-d)>30)
}
for(const sign of [-1,1])for(const bus of [true,false]){
 const gap=bus?9.4:7.3
 const f={G:{cross:true},mx:0,speed:0,rx:15,list:[0,1,2].map(i=>({x:-sign*i*gap,s:sign,y:7,c:{laneCenter:7,cruise:13+i*4,bus}}))}
 let prev=[0,-gap,-2*gap]
 for(let j=0;j<=600;j++){
 const a=run(f,j/30).map(q=>q.x*sign)
 a.forEach((x,i)=>{assert(x>=prev[i]-1e-7);if(i){min=Math.min(min,a[i-1]-x);assert(a[i-1]-x>=gap-1e-6);if(j===600)assert(a[i-1]-x>gap+10)}});prev=a
 }}
console.log('min',min)
