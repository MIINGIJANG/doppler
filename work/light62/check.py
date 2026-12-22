import subprocess as sp,base64,re,sys
from pathlib import Path
from PIL import Image
d=Path(__file__).resolve().parent
stage=sys.argv[1]
s=(d.parent/'v26/v26.html').read_text()
geo=s[s.index('const SCN ='):].split('\n}',1)[0]
geo=s[s.index('const SCN ='):s.index('\n}',s.index('function buildScene(c)'))+2]
js=""";try{
const pics=[],canvas=document.createElement('canvas');canvas.width=720;canvas.height=365;const ctx=canvas.getContext('2d')
for(const kind of ['city','junction','bridge','tunnel','river']){
const tun=kind==='tunnel',over=kind==='bridge',cross=over||kind==='junction',ws=buildScene({XI:352,cross,z:over?7:0,tunnel:tun,wall:kind.length===1||kind==='both'?kind:false})
for(const light of ['day','dusk','night']){const dx=kind==='river'?77:kind==='bridge'?12:20;document.getElementById('driveView').dataset.roadshape=kind==='river'?'bridge':'rolling';document.getElementById('driveView').dataset.weather=light==='night'&&kind==='river'?'rain':'dry';document.getElementById('driveView').dataset.light=light;
const mx=352-dx
globalThis.dopplerGL({g:ctx,W:720,H:365,dpr:1,mx,my:0,t:mx*.06,live:true,rx:cross?dx:null,over,tun,ws,target:cross?[dx,3,over?7:0]:[7,3.5,0],h:cross?[0,1]:[1,0],list:[{x:mx+(cross?-12:16),y:10.5,s:-1,h:[-1,0]},{x:mx+(cross?4:22),y:3.5,s:1,h:[1,0]},{x:mx+(cross?4:9),y:-3.5,s:1,h:[1,0]}],VT:'amb',psi:0,sir:true,speed:60})
if(!globalThis.dopplerGL)throw Error('GL');pics.push(canvas.toDataURL('image/jpeg',.87).split(',')[1])
}}
document.body.textContent='QA56'+pics.join('|')+'END56'
}catch(e){document.body.textContent=e.stack}"""
p=d/'qa.html'
p.write_text(s.replace('<script type=module>','<script type=module>\n'+geo+'\n').replace('</script>', '</script>').replace('</script>', '</script>') .split('<script type=module>')[0]+'<script type=module>\n'+geo+'\n'+s.split('<script type=module>')[1].split('</script>')[0]+'\n'+js+'</script>')
r=sp.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--no-first-run','--user-data-dir='+str(d/'profile'),'--enable-unsafe-swiftshader','--virtual-time-budget=3000','--dump-dom',p.as_uri()],capture_output=True,timeout=40)
m=re.search(rb'QA56([a-zA-Z0-9+/=|]+)END56',r.stdout)
if not m:print(r.stderr[-500:],r.stdout[-250:]);exit(1)
out=Image.new('RGB',(1080,5*183))
for i,b in enumerate(m[1].split(b'|')):
 f=d/f'{stage}{i}.jpg';f.write_bytes(base64.b64decode(b));out.paste(Image.open(f).resize((360,183)),(360*(i%3),183*(i//3)))
out.save(d/(stage+'.jpg'))
