from pathlib import Path
import subprocess,base64,re
d=Path(__file__).resolve().parent
s=Path('work/v26/v26.html').read_text()
s=s.replace('return { depart,cancelDeparture',"""globalThis.qa58=()=>{
 const logs=[],pics=[]
 for(const kind of ['cross','over','tunnel','wall','road']){
 const over=kind==='over',cross=over||kind==='cross',tunnel=kind==='tunnel',wall=kind==='wall'?'both':false,XI=116
 const G={over,cross,tunnel,wall,XI,scene:buildScene({XI,cross,z:over?7:0,wall,tunnel})}
 frame={G,mx:100,rx:cross?16:null,speed:kind==='cross'?0:60,list:[]}
 review.end()
 idleT=0
 for(let i=1;i<=140;i++){
  idle(i*100)
  if([1,40,65,140].includes(i)){
    logs.push([kind,i,Math.round(idleX),!!exit58,document.getElementById('phSpd')?.textContent,globalThis.useGL!==false,globalThis.greenQA])
    pics.push(cv.toDataURL('image/jpeg',.77).split(',')[1])
  }
 }
 }
 return JSON.stringify(logs)+'|'+pics.join('|')
 }
 return { depart,cancelDeparture""").replace('render(last.r, null);','if([100,4000,6500,14000].includes(ts))render(last.r,null);').replace('r.render(scene,cam);g.drawImage','globalThis.greenQA=junction.visible&&lenses58.some(o=>o.material===green58);r.render(scene,cam);g.drawImage')
s=s.replace('</script></body>',"""try{document.body.textContent='RESULT58'+globalThis.qa58()+'DONE58'}catch(e){document.body.textContent=e.stack}</script></body>""")
p=d/'qa.html';p.write_text(s)
r=subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--no-first-run','--user-data-dir='+str(d.parent/'all56'/'profile'),'--enable-unsafe-swiftshader','--virtual-time-budget=3000','--dump-dom',p.as_uri()],capture_output=True,timeout=45)
m=re.search(rb'<body[^>]*>RESULT58(.*?)DONE58',r.stdout)
if not m:print(r.stdout[-450:]);exit(1)
log,*pics=m[1].split(b'|');print(log.decode())
for i,b in enumerate(pics):(d/f'{i}.jpg').write_bytes(base64.b64decode(b))
