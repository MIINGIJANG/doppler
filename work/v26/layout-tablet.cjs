// Testing the exact app CSS, DOM, phone and warning renderer. Mock only 3D.
const fs=require('node:fs'), html=fs.readFileSync(process.argv[2],'utf8');
function fixture(x){
 const probe="var lastShowR = null;\n"+qaProbe.toString()+"\nglobalThis.layoutQA=qaProbe;";
 return x.replace(/<link rel="stylesheet" href="https:[^"]+">/,'').replace("</head>","<script>globalThis.dopplerGL=()=>{};<"+"/script></head>").replace(/<script type=module>[\s\S]*?<\/script>/,'').replace("var lastShowR = null;",probe);
}
function qaProbe(action){
 if(action==='idle'){ livePaused=null;V3.draw(null,null);refreshDrive(); return; }
 const geo={cross:true,over:false,from:1,z0:1,XI:260,myX:t=>246,yMe:()=>0,psi:()=>0,pos:t=>[261,27-t*13,1],cars:[],sharedTracks:true};
 simObj={driveScene:geo,geo,live:true,mySpd:()=>0};mode='sim';livePaused={};
 const held=driveReading({detected:true,dir:[.9,.1,0,0,0,0,0,0],displayDir:0,motion:'unknown',score:.8,slope:null},geo);
 show(held,true,21);V3.draw(held,21);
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
  const canvas=$('#view3d'), p=$('.phone'), pc=$('#phMap'), f=b('.phone .ph-frame'), ctl=b('.phone .lvbar'), r=b('.scene'), c=b('#play'), ph=b('.phone'), live=b('.card.live');
  return {view:W.innerWidth,overflow:d.documentElement.scrollWidth>W.innerWidth+2,display:W.getComputedStyle(p).display,
  phone:[Math.round(ph.width),Math.round(ph.height),Math.round(ph.left),Math.round(ph.top)],road:[r.right,r.bottom],panelHeights:[r.height,ph.height,live.height],tops:[r.top,ph.top,live.top],bottoms:[r.bottom,ph.bottom,live.bottom],frameAspect:f.width/f.height,roadCanvas:[canvas.width,canvas.height,canvas.clientWidth,canvas.clientHeight],padding:[r.left,r.top,d.documentElement.clientWidth-(W.innerWidth>=1024?live.right:r.right),b('section[aria-labelledby=setH]').top-Math.max(r.bottom,ph.bottom,live.bottom)],insets:W.innerWidth>=1024?[ph.left-r.right,live.left-ph.right]:W.innerWidth>=390?[ph.top-r.bottom,live.left-ph.right]:[ph.top-r.bottom,live.top-ph.bottom],cardButton:[c.width,c.top,c.bottom],live:[live.left,live.top,live.bottom],cfg:b('section[aria-labelledby=setH]').top,audio:b('section[aria-labelledby=anaH]').top,controlGroup:[f.top,f.bottom,ctl.top,ctl.bottom,$('.phone .lvbar').querySelectorAll('[data-lv]').length],speed:$('#driveSpeed').textContent,range:$('#driveRange').textContent,
  canvas:[pc.width,pc.clientWidth,pc.height,pc.clientHeight],toolbarButtons:!$('#driveTools')&&![...$('.scene').querySelectorAll('button')].some(el=>el.offsetWidth),banner:$('#phBan').classList.contains('on'),bannerText:$('#phB2').textContent};
 };
 try{
  await load(FIX);await wait(100);
  const d=iframe.contentDocument;
  const lanes=[...d.querySelectorAll('section[aria-labelledby=setH] [data-s]')].map(b=>b.dataset.s);
  if(d.querySelectorAll('button[data-lv]').length!==4||!d.querySelector('.phone #rewind')||!d.querySelector('.phone #routeProgress')||lanes.length!==11||new Set(lanes).size!==11||d.querySelector('[data-preset]')||!d.querySelector('section[aria-labelledby=anaH] #quietRun'))throw Error('settings duplication');
  const mute=d.querySelector('#quietRun'),win=d.querySelector('[data-lv="aL"]');
  mute.click();win.click();
  if(mute.getAttribute('aria-pressed')!=='true'||win.getAttribute('aria-pressed')!=='true')throw Error('control not wired');
  win.click();
  const checks=[];
  for(const w of [1366,1200,1024,900,768,547,430,390,375,320,1366]){
   await next(w);
   const W=iframe.contentWindow;
   W.layoutQA('idle');
   let m=metrics();
   const aligned=q=>Math.max(...q)-Math.min(...q)<=1, spacing=q=>q.every(v=>Math.abs(v-16)<=1);
   if(!spacing(m.padding)||!spacing(m.insets)||Math.abs(m.frameAspect-393/852)>.003||m.roadCanvas[0]!==m.roadCanvas[2]||m.roadCanvas[1]!==m.roadCanvas[3])throw Error('panel spacing / rendering '+JSON.stringify(m));
   if(w>=1024&&(!aligned(m.tops)||!aligned(m.bottoms)||!aligned(m.panelHeights)))throw Error('panel edges '+JSON.stringify(m));
   if(w===1024){W.document.querySelector('#detailsLive').open=true;await wait(100);const d=metrics();if(!aligned(d.tops)||!aligned(d.bottoms))throw Error('opened details shift '+JSON.stringify(d));W.document.querySelector('#detailsLive').open=false;}
   if(!(m.view===w&&m.display!=='none'&&m.phone[0]>150&&m.phone[1]>300&&!m.overflow&&m.cfg>=m.live[2]&&m.controlGroup[2]>=m.controlGroup[1]&&Math.abs(m.controlGroup[2]-m.controlGroup[1]-16)<=1&&m.controlGroup[4]===4&&m.cardButton[2]<=m.controlGroup[3]&&m.audio>m.cfg&&m.toolbarButtons&&m.cardButton[0]>0))throw Error('idle '+JSON.stringify(m));
   if(w<390&&!(m.phone[3]>=m.road[1]-2&&m.live[1]>m.phone[3]+m.phone[1]-2))throw Error('stack order '+JSON.stringify(m));
   if(w>=390&&w<1024&&!(Math.abs(m.phone[3]-m.live[1])<1&&m.cardButton[0]>=44&&m.live[0]<m.road[0]))throw Error('tablet order '+JSON.stringify(m));
   if(w>=1024&&!(m.phone[2]>=m.road[0]-1&&m.live[0]>=m.phone[2]+m.phone[0]-2&&Math.abs(m.live[1]-m.phone[3])<4&&Math.abs(m.controlGroup[0]-m.live[1])<4))throw Error('three column order '+JSON.stringify(m));
   W.layoutQA('drive');
   m=metrics();
   if(m.speed!=='0 km/h'||!/^[1-9]\d* m$/.test(m.range)||!m.banner||!m.bannerText.includes('방향 보류')||m.canvas[1]===0||m.canvas[0]!==m.canvas[1]||m.canvas[2]!==m.canvas[3])throw Error('drive '+JSON.stringify(m));
   checks.push({w,heights:m.panelHeights.map(v=>Math.round(v)),padding:m.padding.map(v=>Math.round(v)),gap:m.insets.map(v=>Math.round(v)),phoneXY:[m.phone[2],m.phone[3]],liveXY:m.live.slice(0,2).map(v=>Math.round(v)),bodyDims:m.roadCanvas.slice(0,2),startWidth:Math.round(m.cardButton[0])});
  }
  // Resize again with the drive held and ensure the app keeps the warning.
  await next(320);const resized=metrics();
  if(resized.canvas[1]===0||resized.canvas[0]!==resized.canvas[1]||!resized.banner)throw Error('resize during held warning '+JSON.stringify(resized));
  result.textContent='PASS '+JSON.stringify(checks);
 }catch(e){result.textContent='FAIL '+e.message}
}
const safe=x=>JSON.stringify(x).replace(/</g,'\\u003c');
process.stdout.write('<!doctype html><meta charset=utf-8><p id=result>Pending</p><script>const FIX='+safe(fixture(html))+';('+qa.toString()+')();</script>');

