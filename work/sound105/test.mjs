// 개발판 105: 소리 섞기, 감지 규칙, 알림음, 설정 칸을 브라우저 없이 본다
//   node work/sound105/test.mjs <떼기 전 html>
import fs from 'node:fs';import zlib from 'node:zlib';import assert from 'node:assert/strict'
const html=fs.readFileSync(process.argv[2],'utf8'),d=f=>fs.readFileSync(new URL(f,import.meta.url),'utf8'),src=html.split('<script>\n{')[1].split('const $ = (id)')[0]
const m=new Function(src+';return {simulate,liveCtl,liveMix,nlmsLive,analyzeBuffers,SirenAnalyzer,SOUND105,ALERT105,bank105,ambience105,voice105,pattern105}')(),sr=22050
// 1. 묶음: 파일에 실린 것이 원본과 같고, 소리마다 쓸 만한 크기로 풀린다
const raw=zlib.inflateRawSync(Buffer.from(/const data105=\(\)=>'([^']+)'/.exec(html)[1],'base64')),head=JSON.parse(d('bank.json'));assert(raw.equals(fs.readFileSync(new URL('bank.bin',import.meta.url))));assert(html.includes('SIZE='+raw.length+','))
const bank=m.bank105(raw,head),need=[...Object.keys(m.SOUND105).filter(k=>k!=='traffic'),'idle','bus','truck',...Object.keys(m.ALERT105)]
for(const k of need){const z=bank(k);assert(z&&z.n>2000,k);let p=0;for(const v of z.x)p=Math.max(p,Math.abs(v));assert(p>.1&&p<=1.001,k+' '+p);if(z.loop){let d=0;for(let i=1;i<z.n;i++)d=Math.max(d,Math.abs(z.x[i]-z.x[i-1]));assert(Math.abs(z.x[0]-z.x[z.n-1])<=d*1.05,k+' 이음매')}}
assert.equal(bank('hilo'),null,'만든 사이렌은 프로그램에 싣지 않는다')
// 2. 모두 끄면 감지기가 듣는 신호가 환경음이 없던 때와 비트까지 같다. 켜면 달라진다
const drive=(k,o={},c={},on=null,opt={},secs=6)=>{const L=m.simulate(k,sr,'fb',{live:true,music:true,traffic:true,mics:2,yaw:'weave',my:60,ev:80,siren:'wail',wall:false,seed:7,...o}),n=Math.min(L.n,sr*secs),amb=on&&m.ambience105(L,bank,on,opt),M=m.liveMix(L,m.liveCtl({aL:0,aR:0,gS:1,gT:1,gM:0,...c}),amb);opt.go?.(amb);M.render(n);return {L,M,n,amb,ear:M.EAR&&M.EAR.map(x=>x.subarray(0,n)),mic:M.MIC.map(x=>x.subarray(0,n))}}
const same=(a,b)=>a.every((x,k)=>Buffer.from(x.buffer,x.byteOffset,x.byteLength).equals(Buffer.from(b[k].buffer,b[k].byteOffset,b[k].byteLength)))
const base=drive('pass'),off=drive('pass',{},{},{}),auto=Object.fromEntries(Object.keys(m.SOUND105).filter(k=>m.SOUND105[k].auto).map(k=>[k,1])),on=drive('pass',{},{},auto)
assert(same(base.mic,off.mic),'끄면 104와 같다');assert(!same(base.mic,on.mic));assert.equal(base.ear,null)
// 3. 크기와 자리
const rms=(x,a=1,b=6)=>{let s=0,n=0;for(let i=a*sr|0;i<b*sr&&i<x.length;i++){s+=x[i]*x[i];n++}return 10*Math.log10(s/n)}
const quiet=drive('noise',{traffic:false},{},auto),open=drive('noise',{traffic:false},{aL:1},auto),wet=drive('noise',{traffic:false},{},auto,{wet:()=>true}),plain=drive('noise',{traffic:false})
// 귀에 들리는 크기에 가깝게: 350Hz 아래를 두 번, 7kHz 위를 한 번 깎는다
const hi=x=>{const y=new Float32Array(x.length),h=Math.exp(-2*Math.PI*350/sr),l=1-Math.exp(-2*Math.PI*7000/sr);let a=0,b=0,p=0,q=0,c=0;for(let i=0;i<x.length;i++){a=h*(a+x[i]-p);p=x[i];b=h*(b+a-q);q=a;c+=l*(b-c);y[i]=c}return y}
assert(Math.abs(rms(hi(quiet.mic[0]))-rms(hi(plain.mic[0])))<3,'달리는 소리의 합계는 그대로');assert(rms(hi(open.mic[0]))>rms(hi(quiet.mic[0]))+2,'창문을 열면 커진다');assert(rms(hi(wet.mic[0]))>rms(hi(quiet.mic[0]))+.8,'비')
{const h={reverse:1},only=c=>{const a=drive('noise',{traffic:false},c,h),b=drive('noise',{traffic:false},c,{});return a.ear.map((x,k)=>rms(x.map((v,i)=>v-b.ear[k][i]),2,4.5))},shut=only({}),wide=only({aR:1});assert(wide[1]>shut[1]+6,'오른쪽 창문을 열면 오른쪽 소리가 커진다');assert(wide[1]>wide[0]+4,'오른쪽 길가의 소리는 오른쪽 귀에 크다 '+wide)}
// 4. 감지 규칙
const hear=(x,L=quiet.L)=>{const cl=x.mic??x,z=m.analyzeBuffers(cl.map(v=>v.slice()),sr,L.geom,L.yawAt,L.spdAt).find(r=>r.detected);return z?z.t:null}
{const t=hear(on,on.L);assert(t>.5&&t<2.6,'웨일 '+t);const y=drive('pass',{siren:'yelp'},{},auto,{},4),h=drive('pass',{siren:'hilo'},{},auto,{},5);const a=hear(y,y.L),b=hear(h,h.L);assert(a<2,'요울프 '+a);assert(b<3.2,'하이로 '+b)}
const tone=(f,n=sr*6)=>{const g=quiet.mic.map(x=>x.slice(0,n)),ph=[0,0,0,0,0,0,0,0,0];for(let i=0;i<n;i++){const t=i/sr,[hz,amp,harm]=f(t);let v=0;for(let h=1;h<=harm.length;h++){ph[h]+=2*Math.PI*hz*h/sr;v+=harm[h-1]*Math.sin(ph[h])}g.forEach((x,k)=>{x[i]+=amp*v})}return g},pure=[1,.2]
const saw=(t,p)=>{const x=t/p%1;return x<.5?2*x:2-2*x}
assert.notEqual(hear(tone(t=>[700+800*saw(t,.31),.06,pure])),null,'요울프 꼴은 들린다')
assert.equal(hear(tone(t=>[700+560*saw(t,.5),.06,pure])),null,'1초에 두 번 도는 도난 경보')
assert.equal(hear(tone(t=>{const u=t%1.2,b=u<.4;return [b?840:657,.09*Math.exp(-3.4*(b?u:u-.4)),pure]})),null,'잦아드는 두 음 차임')
assert.equal(hear(tone(t=>{const u=t%1.3;return [u<.8?190+150*Math.sin(Math.PI*u/.8):190,u<.8?.05:0,[.3,.6,1,.9,.7,.4,.3,.2]]})),null,'배음이 촘촘한 목소리 꼴')
assert.equal(hear(tone(t=>[t%3<.5?650+900*(t%3):650,t%3<.5?.06:0,pure])),null,'한 번 미끄러지고 마는 소리')
assert(!/driveScene|simTruth|geo\b|\.pos\(|scenario/.test(d('hear.js').replace(/^\/\/.*$/gm,'')),'감지 규칙은 정답과 장면을 읽지 않는다')
{const x=drive('pass',{siren:'yelp'},{},auto,{wet:()=>true},6),t=hear(x,x.L);assert(t!=null&&t<8,'비 오는 날 뒤에서 오는 옐프 '+t)}
{const cut=f=>({mic:quiet.mic.map(c=>c.map(f)),L:quiet.L});for(const [n,f] of [['중간부터',(v,i)=>i>4*sr?0:v],['처음부터',()=>0],['고요 뒤 소음',(v,i)=>i<4*sr?0:v]])assert.equal(hear(cut(f)),null,'신호가 끊긴 고요 '+n)}
// 5. 앱 알림음: 마이크로 새어 들어와도 기준 신호로 빼므로 잘못 울리지 않고, 틀지 않으면 아무것도 더하지 않는다
{const go=a=>Object.keys(m.ALERT105).forEach((k,i)=>a.alert(k,Math.round((.5+1.8*i)*sr))),x=drive('noise',{traffic:false},{},{},{go},10),y=drive('noise',{traffic:false},{},{},{},10),clean=x.M.MIC.map(c=>{const o=new Float32Array(x.n);m.nlmsLive(256,.3,sr)(c,x.M.RP,0,x.n,o);return o});assert(rms(x.mic[0],.5,2)>rms(y.mic[0],.5,2)+1,'알림음이 마이크에 들어온다');assert.equal(hear(clean,x.L),null)}
// 6. 알림 순서, 저장, 켜고 끄기
{const at=html.indexOf('const sound105=(()=>{'),code=html.slice(at,html.indexOf('\n})()\n',at)+6),store={sound105:JSON.stringify({auto:1,on:{chat:true,rain:false,몰라:true},vol:{chat:.5,rain:9}})},S=new Function('SOUND105','ALERT105','localStorage','data105',code+';return sound105')(m.SOUND105,m.ALERT105,{getItem:k=>store[k]??null,setItem:(k,v)=>{store[k]=v}},()=>'')
 assert.equal(S.level('chat'),.5);assert.equal(S.level('rain'),0);assert.equal(S.level('engine'),1);assert.equal(S.level('horn'),0,'방해음은 켜야 나온다');assert.equal(S.vol('rain'),1.5);S.S.auto=0;assert.equal(S.level('engine'),0);assert.equal(S.level('chat'),.5);S.S.on.horn=true;S.save();assert(JSON.parse(store.sound105).on.horn)
 const q=S.cues(),r=(detected,motion)=>({detected,motion}),log=[];for(const [t,x] of [[.1,null],[1,r(false)],[3,r(true,'unknown')],[3.5,r(true,'approach')],[5.2,r(true,'approach')],[6,r(true,'approach')],[9,r(true,'recede')],[12,r(true,'recede')],[15,r(false)]]){const k=q(x,t);if(k)log.push(k+t)}assert.deepEqual(log,['on0.1','detect3','near5.2','passed9','end15']);S.S.alert=0;const z=S.cues();assert.equal(z(null,0),null);assert.equal(z(r(true,'approach'),1),null)}
// 7. 화면: 소리 칸과 바로가기, 스크립트가 찾는 자리
for(const id of ['sound43','list105','trial105','found105'])assert.equal(html.split(`id="${id}"`).length,2,id)
assert(html.includes('aria-controls="sound43"')&&html.includes('active=shortcuts43.length-1'));assert.equal(new Set(Object.values(m.SOUND105).map(s=>s.name)).size,Object.keys(m.SOUND105).length)
console.log(`sound105: ${need.length} clips, off = 104 bit for bit, levels and sides ok, 3 sirens heard, 5 look-alikes ignored, alerts and settings ok`)
