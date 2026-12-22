import subprocess as sp,base64,re,sys
from pathlib import Path
from PIL import Image
d=Path(__file__).resolve().parent
stage=sys.argv[1]
s=(d/(stage+'.html')).read_text()
geo=s[s.index('const SCN ='):].split('\n}',1)[0]
geo=s[s.index('const SCN ='):s.index('\n}',s.index('function buildScene(c)'))+2]
js=""";try{
const pics=[],canvas=document.createElement('canvas');canvas.width=720;canvas.height=365;const ctx=canvas.getContext('2d')
for(const kind of ['tunnel']){
const tun=kind==='tunnel',over=kind==='bridge',cross=over||kind==='junction',ws=buildScene({XI:352,cross,z:over?7:0,tunnel:tun,wall:kind.length===1||kind==='both'?kind:false})
for(const light of ['day','dusk','night']){const dx=22;document.getElementById('driveView').dataset.light=light;
const mx=352-dx
globalThis.dopplerGL({g:ctx,W:720,H:365,dpr:1,mx,my:0,t:mx*.06,live:true,rx:cross?dx:null,over,tun,ws,target:null,h:cross?[0,1]:[1,0],list:[],VT:'amb',psi:0,sir:true,speed:60})
pics.push(canvas.toDataURL('image/jpeg',.87).split(',')[1])
}}
document.body.textContent='QA56'+pics.join('|')+'END56'
}catch(e){document.body.textContent=e.stack}"""
p=d/'qa.html'
p.write_text(s.replace('<script type=module>','<script type=module>\n'+geo+'\n').replace('</script>', '</script>').replace('</script>', '</script>') .split('<script type=module>')[0]+'<script type=module>\n'+geo+'\n'+s.split('<script type=module>')[1].split('</script>')[0]+'\n'+js+'</script>')
r=sp.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--no-first-run','--user-data-dir='+str(d/'profile'),'--enable-unsafe-swiftshader','--virtual-time-budget=3000','--dump-dom',p.as_uri()],capture_output=True,timeout=40)
m=re.search(rb'QA56([a-zA-Z0-9+/=|]+)END56',r.stdout)
if not m:print(r.stderr[-500:],r.stdout[-250:]);exit(1)
out=Image.new('RGB',(540,7*115))
for i,b in enumerate(m[1].split(b'|')):
 f=d/f'{stage}{i}.jpg';f.write_bytes(base64.b64decode(b));out.paste(Image.open(f).resize((180,115)),(180*(i%3),115*(i//3)))
out.save(d/(stage+'.jpg'))
