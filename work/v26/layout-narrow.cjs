// Testing the exact app CSS, DOM, phone and warning renderer. Mock only 3D.
const fs=require('node:fs'), old=fs.readFileSync(process.argv[2],'utf8'), html=fs.readFileSync(process.argv[3],'utf8');
function fixture(x){
 const probe="var lastShowR = null;\n"+qaProbe.toString()+"\nglobalThis.layoutQA=qaProbe;";
 return x.replace(/<link rel="stylesheet" href="https:[^"]+">/,'').replace("</head>","<script>globalThis.dopplerGL=()=>{};<"+"/script></head>").replace(/<script type=module>[\s\S]*?<\/script>/,'').replace("var lastShowR = null;",probe);
}
function qaProbe(action){
 if(action==='idle'){ livePaused=null;V3.draw(null,null);refreshDrive(); return; }
 const geo={cross:true,over:false,from:1,XI:260,myX:t=>246,yMe:()=>0,psi:()=>0,pos:t=>[261,27-t*13,1],cars:[],sharedTracks:true};
 simObj={driveScene:geo,geo};mode='sim';livePaused={};
 const held=driveReading({detected:true,dir:[.9,.1,0,0,0,0,0,0],displayDir:0,motion:'unknown',score:.8},geo);
 V3.draw(held,21);
}
async function qa(){
 const iframe=document.createElement('iframe');
 iframe.style.cssText='width:1200px;height:860px;display:block;border:0';
 iframe.setAttribute('sandbox','allow-same-origin allow-scripts');
 document.body.append(iframe);
 const result=document.querySelector('#result'),wait=ms=>new Promise(r=>setTimeout(r,ms));
 const load=html=>new Promise((done,reject)=>{iframe.onload=done;iframe.srcdoc=html;setTimeout(()=>reject(Error('load timeout')),3000)});
 const next=async(w)=>{iframe.style.width=w+'px';iframe.contentDocument.getElementById('phMap')?.getBoundingClientRect();await wait(100);};
 const metrics=()=>{
  const d=iframe.contentDocument,W=iframe.contentWindow,$=s=>d.querySelector(s),b=s=>$(s).getBoundingClientRect();
  const p=$('.phone'), pc=$('#phMap'), r=b('.scene'), c=b('#play'), controls=b('#driveTools'), ph=b('.phone');
  return {view:W.innerWidth,overflow:d.documentElement.scrollWidth>W.innerWidth+2,display:W.getComputedStyle(p).display,
  phone:[Math.round(ph.width),Math.round(ph.height),Math.round(ph.left),Math.round(ph.top)],road:[r.right,r.bottom],cardButton:[c.width,c.top,c.bottom],
  canvas:[pc.width,pc.clientWidth,pc.height,pc.clientHeight],toolbarButtons:[...$('#driveTools').children].every(el=>{
   const q=el.getBoundingClientRect();return q.left>=controls.left-1&&q.right<=controls.right+1&&q.height>0;
  }),banner:$('#phBan').classList.contains('on'),bannerText:$('#phB2').textContent};
 };
 try{
  await load(ORIGINAL);await next(390);const old=metrics();if(old.display!=='none')throw Error('regression not reproduced: '+JSON.stringify(old));
  await next(1200);await load(FIX);await wait(100);
  const checks=[];
  for(const w of [1200,1024,768,669,390,375,320,1200]){
   await next(w);
   const W=iframe.contentWindow;
   W.layoutQA('idle');
   let m=metrics();
   if(!(m.view===w&&m.display!=='none'&&m.phone[0]>150&&m.phone[1]>300&&m.toolbarButtons&&m.cardButton[0]>0))throw Error('idle '+JSON.stringify(m));
   if(w<=669&&!(m.cardButton[1]>=m.road[1]-1&&m.phone[3]>m.cardButton[2]))throw Error('order '+JSON.stringify(m));
   if(w>669&&!(m.phone[2]>=m.road[0]-1))throw Error('inline '+JSON.stringify(m));
   W.layoutQA('drive');
   m=metrics();
   if(!m.banner||!m.bannerText.includes('방향 보류')||m.canvas[1]===0||m.canvas[0]!==m.canvas[1]||m.canvas[2]!==m.canvas[3])throw Error('drive '+JSON.stringify(m));
   checks.push([w,m.phone.slice(0,2),m.overflow,m.bannerText]);
  }
  // Resize again with the drive held and ensure the app keeps the warning.
  await next(320);const resized=metrics();
  if(resized.canvas[1]===0||resized.canvas[0]!==resized.canvas[1]||!resized.banner)throw Error('resize during held warning '+JSON.stringify(resized));
  result.textContent='PASS '+JSON.stringify(checks);
 }catch(e){result.textContent='FAIL '+e.message}
}
const safe=x=>JSON.stringify(x).replace(/</g,'\\u003c');
process.stdout.write('<!doctype html><meta charset=utf-8><p id=result>Pending</p><script>const ORIGINAL='+safe(fixture(old))+',FIX='+safe(fixture(html))+';('+qa.toString()+')();</script>');

