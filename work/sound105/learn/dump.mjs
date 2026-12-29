// 감지 모델이 배울 자료 뽑기. 빌드한 plain.html의 감지기를 그대로 돌려 칸마다 숫자 28개(look105)를 적는다
//   node work/sound105/learn/dump.mjs clip <이름> <wav 폴더> <siren|그 밖의 이름> <SNR들: 0,10,20> <출력 폴더>
//   node work/sound105/learn/dump.mjs drive <이름> <첫 씨앗> <출력 폴더>      여섯 환경의 모의 주행, 사이렌 있는 것과 없는 것 한 쌍씩
//   node work/sound105/learn/dump.mjs more <이름> <첫 씨앗> <출력 폴더>       비, 터널, 출차 경고음이 나는 주행을 더
//   node work/sound105/learn/dump.mjs one <이름> <첫 씨앗> <출력 폴더>        방해음과 실내음을 하나씩만 켠 주행
// wav는 22,050Hz 모노. 녹음 자료는 저장소에 넣지 않는다(METHODS.md에 이름과 라이선스). 나눠 돌리려면 PART=0/4처럼 준다
import fs from 'node:fs'
const here=new URL('.',import.meta.url),html=fs.readFileSync(process.env.PAGE||new URL('../../v26/plain.html',here),'utf8'),src=html.split('<script>\n{')[1].split('const $ = (id)')[0]
const m=new Function(src+';return {simulate,liveCtl,liveMix,nlmsLive,SirenAnalyzer,SOUND105,bank105,ambience105}')(),sr=22050
const [kind,name,...rest]=process.argv.slice(2),out=rest.at(-1),[part,of]=(process.env.PART||'0/1').split('/').map(Number),meta=[],bufs=[];let off=0
// OLD=<개발판 104의 plain.html>을 주면 주행마다 104가 처음 알아들은 때를 함께 적는다. 더 늦어지지 않게 가르칠 때 쓴다
const old=process.env.OLD&&new Function(fs.readFileSync(process.env.OLD,'utf8').split('<script>\n{')[1].split('const $ = (id)')[0]+';return analyzeBuffers')()
const wav=f=>{const b=fs.readFileSync(f);let p=12;while(p<b.length-8){const id=b.toString('latin1',p,p+4),n=b.readUInt32LE(p+4);if(id==='data'){const x=new Float32Array(n>>1);for(let i=0;i<x.length;i++)x[i]=b.readInt16LE(p+8+i*2)/32768;return x}p+=8+n+(n&1)}}
const clean=(M,n)=>M.MIC.map(c=>{const y=new Float32Array(n);m.nlmsLive(256,.3,sr)(c,M.RP,0,n,y);return y})
function put(o,cl,L){
 const A=new m.SirenAnalyzer(sr,L.geom),N=A.N,a=new Float32Array(N),b=new Float32Array(N);A.log105=[]
 for(let s=0;s+N<=cl[0].length;s+=A.hop){a.set(cl[0].subarray(s,s+N));b.set(cl[1].subarray(s,s+N));const t=(s+N/2)/sr;A.frame(a,b,null,L.yawAt(t),L.spdAt(t))}
 if(old&&kind!=='clip'){const f=old(cl,sr,L.geom,L.yawAt,L.spdAt).find(z=>z.detected);o.t104=f?f.t:null}
 const x=new Float32Array(A.log105.filter((_,i)=>i%29<28));o.g=name;o.o=off;o.n=x.length/28;off+=x.length;bufs.push(Buffer.from(x.buffer));meta.push(o)
}
if(kind==='clip'){
 // 시속 60km로 달리는 차 안 소음에 2초부터 얹는다. SNR은 300~5,000Hz에서 잰다
 const [dir,label,snr]=rest,band=x=>{const w=2*Math.PI/sr,h=Math.exp(-w*300),l=Math.exp(-w*5000);let p=0,q=0,o=0;return x.map(v=>{q=h*(q+v-p);p=v;return o=l*o+(1-l)*q})},power=x=>{const y=band(x),e=[];for(let i=0;i+441<=y.length;i+=441){let s=0;for(let j=0;j<441;j++)s+=y[i+j]**2;e.push(s/441)}const t=Math.max(...e)*.05,z=e.filter(v=>v>t);return Math.sqrt(z.reduce((a,b)=>a+b,0)/z.length)},n=sr*9,beds={}
 const bed=i=>beds[i]??=(()=>{const L=m.simulate('noise',sr,'fb',{live:true,music:true,traffic:false,my:60,ev:80,mics:2,yaw:'weave',wall:false,seed:77+13*i}),M=m.liveMix(L,m.liveCtl({aL:0,aR:0,gS:0,gT:0,gM:0}));M.render(n);return {L,M,e:power(M.MIC[0].subarray(sr,n))}})()
 fs.readdirSync(dir).filter(f=>f.endsWith('.wav')).sort().forEach((f,i)=>{if(i%of!==part)return;const x=wav(dir+'/'+f),e=power(x);if(!(e>0))return
  for(const s of snr.split(',').map(Number)){const b=bed((i+s)%5),g=b.e/e*10**(s/20);put({id:f,c:label,y:label==='siren'?1:0,s,at:2,T:9,len:x.length/sr},clean({RP:b.M.RP,MIC:b.M.MIC.map((c,k)=>c.slice(0,n).map((v,j)=>v+g*(x[j-2*sr-(k?4:0)]||0)))},n),b.L)}})
}else{
 const bank=m.bank105(fs.readFileSync(new URL('../bank.bin',here)),JSON.parse(fs.readFileSync(new URL('../bank.json',here)))),names=Object.keys(m.SOUND105),auto=Object.fromEntries(names.filter(k=>m.SOUND105[k].auto).map(k=>[k,1]))
 const ENV=[{},{wet:1},{c:{aL:1}},{on:{chat:1,nav:1}},{on:{radio:1,fan:1}},{on:{horn:1,rev:1,bike:1}},{on:{garage:1}}],jobs=[];let seed=+rest[0],q=0
 if(kind==='drive')for(const k of ['oncoming','opp2','pass','crossL','crossR'])for(const siren of ['wail','yelp','hilo'])for(const n of [0,1]){seed++;for(let e=0;e<3;e++)jobs.push({k,siren,seed,e:(q++*5+n)%6,tunnel:!/cross/.test(k)&&n===1&&e===2})}
 else if(kind==='more')for(const k of ['pass','opp2','oncoming'])for(const siren of ['yelp','hilo','wail'])for(const n of [0,1,2,3]){seed++;for(const [e,tunnel] of [[1,false],[0,true],[6,false],(3+n)%2?[1,true]:[3,false]])jobs.push({k,siren,seed,e,tunnel})}
 else for(let n=1;n<5;n++)for(const w of [0,1])for(const one of names.filter(k=>!m.SOUND105[k].auto))jobs.push({k:'noise',seed:seed+n,one,w,e:0})
 jobs.forEach((j,i)=>{if(i%of!==part)return;const e=ENV[j.e],L=m.simulate(j.k,sr,'fb',{live:true,music:true,traffic:true,mics:2,yaw:'weave',my:60,ev:80,wall:false,tunnel:!!j.tunnel,seed:j.seed,...(j.siren?{siren:j.siren}:{})}),n=Math.min(L.n,Math.round(sr*(/cross/.test(j.k)?22:14)))
  for(const y of kind==='one'?[0]:[1,0]){const M=m.liveMix(L,m.liveCtl({aL:j.w||0,aR:0,gT:1,gS:y,gM:0,...e.c}),m.ambience105(L,bank,{...auto,...e.on,...(j.one?{[j.one]:1}:{})},{wet:()=>!!e.wet}));M.render(n);put({id:JSON.stringify(j),c:y?'siren':j.one||'none',y,s:'drive',at:0,T:n/sr,len:n/sr,seed:j.seed},clean(M,n),L)}})
}
fs.mkdirSync(out,{recursive:true});fs.writeFileSync(`${out}/${name}_${part}.bin`,Buffer.concat(bufs));fs.writeFileSync(`${out}/${name}_${part}.json`,JSON.stringify(meta));console.log(name,part,meta.length)
