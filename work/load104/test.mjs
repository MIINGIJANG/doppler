// 개발판 104: 자료를 떼어 낸 배포 파일이 떼기 전과 내용이 같은지, 준비 순서가 맞는지 브라우저 없이 본다
//   node work/load104/test.mjs <배포 html> <떼기 전 html>
import fs from 'node:fs';import zlib from 'node:zlib';import crypto from 'node:crypto';import assert from 'node:assert/strict'
const h=fs.readFileSync(process.argv[2],'utf8'),plain=fs.readFileSync(process.argv[3],'utf8'),d=f=>fs.readFileSync(new URL(f,import.meta.url),'utf8')
const sha=b=>crypto.createHash('sha256').update(b).digest('hex'),raw=s=>Buffer.from(s,'base64')
// 1. 자료 묶음: 이름, 순서, 내용
const blocks=[...h.matchAll(/<script type="text\/plain">([A-Za-z0-9+/=]+)<\/script><script>data104\.put\("(\w+)",([\d.]+)\)<\/script>\n/g)].map(m=>({name:m[2],data:m[1],part:+m[3],at:m.index})),get=k=>blocks.find(b=>b.name===k)
assert.equal(h.split('data104.put(').length-1,blocks.length);assert.equal(new Set(blocks.map(b=>b.name)).size,blocks.length)
assert.equal(blocks.at(-1).part,1);blocks.reduce((a,b)=>(assert(b.part>=a),b.part),0)
const code=h.indexOf('<script type=module async>\n');assert(code>0);assert(get('three').at<code&&blocks.filter(b=>b.name!=='three').every(b=>b.at>code),'three는 코드 앞, 나머지는 뒤')
assert(blocks.findIndex(b=>b.name==='kit')===1,'모델이 그림보다 먼저')
const kit=/,src=Uint8Array\.from\(atob\('([A-Za-z0-9+/=]+)'\)/.exec(plain)[1],size=+/const head=\{"size":(\d+),/.exec(plain)[1]
assert.equal(get('kit').data,kit);assert.equal(zlib.inflateRawSync(raw(kit)).length,size);assert(h.includes(`unzip104(s,${size})`))
const at=plain.indexOf('src77={'),pics=Object.fromEntries([...plain.slice(at,plain.indexOf('}\nfor(const [k,o]',at)).matchAll(/"?(\w+)"?:"(data:image\/\w+;base64,)([A-Za-z0-9+/=]+)"/g)].map(m=>[m[1],[m[2],m[3]]]))
const list=JSON.parse(/src77=(\{[^}]*\})/.exec(h.slice(code))[1]);assert.deepEqual(Object.keys(list).sort(),Object.keys(pics).sort());
const at2=plain.indexOf('const sky102={'),sky=Object.fromEntries([...plain.slice(at2,plain.indexOf('}\n',at2)).matchAll(/(\w+):"(data:image\/\w+;base64,)([A-Za-z0-9+/=]+)"/g)].map(m=>[m[1],[m[2],m[3]]])),list2=JSON.parse(/const sky102=(\{[^}]*\})/.exec(h.slice(code))[1])
assert.deepEqual(Object.keys(list2).sort(),Object.keys(sky).sort());assert.equal(blocks.length,Object.keys(pics).length+Object.keys(sky).length+3);assert(blocks.slice(-Object.keys(sky).length).every(b=>sky[b.name]),'단계용 하늘은 맨 뒤')
for(const [k,[type,data]] of Object.entries({...pics,...sky})){assert.equal({...list,...list2}[k],type+'@',k);assert.equal(get(k).data,data,k)}
{const m=/const data105=\(\)=>'([A-Za-z0-9+/=]+)'/.exec(plain);assert.equal(get('sound').data,m[1],'소리 묶음');assert(h.includes("const data105=()=>data104.take('sound')")&&h.includes('globalThis.unzip104=unzip104\n'))}
// 2. three: 원본과 같은 판에서 나왔고, 내보내는 이름과 셰이더 글이 모두 같다
const meta=JSON.parse(d('three.json')),min=zlib.inflateRawSync(raw(get('three').data));assert.equal(min.length,meta.size);assert(h.includes(`await data104.take('three'),${meta.size})`))
const from=[...plain.slice(plain.indexOf('<script type=module>')).matchAll(/decode\('([A-Za-z0-9+/=]+)'\)/g)].map(m=>raw(m[1]));assert.deepEqual(from.map(sha),meta.from)
const load=s=>import('data:text/javascript;base64,'+Buffer.from(s).toString('base64')),A=await load(from[1].toString().replaceAll('./three.core.js','data:text/javascript;base64,'+from[0].toString('base64'))),B=await load(min)
assert.deepEqual(Object.keys(B).sort(),Object.keys(A).sort());assert.equal(B.REVISION,A.REVISION);assert.deepEqual(B.ShaderChunk,A.ShaderChunk);for(const k in A.ShaderLib)for(const n of ['vertexShader','fragmentShader'])assert.equal(B.ShaderLib[k][n],A.ShaderLib[k][n],k)
// 3. 코드: 자료를 읽는 자리 말고는 떼기 전과 글자까지 같다
const cut=(s,a,b,put='')=>{const i=s.indexOf(a),j=s.indexOf(b,i);assert(i>=0&&j>=0,a.slice(0,60));return s.slice(0,i)+put+s.slice(j)}
let x=h,y=plain;for(const b of blocks)x=x.replace(`<script type="text/plain">${b.data}</script><script>data104.put("${b.name}",${b.part.toFixed(3)})</script>\n`,()=>'')
x=x.replace('</script>\n</body>','</script></body>');x=x.replace('<script>\n'+d('data.js')+'</script>\n',()=>'');x=cut(x,'<script type=module async>\nconst inflate104','const blob=s=>','<script type=module>\n').replace("const T=await import(blob(new TextDecoder().decode(await unzip104(await data104.take('three'),"+meta.size+'))))','#three').replace(JSON.stringify(list),'#pics').replace(JSON.stringify(list2),'#sky').replace('const raw104=await kit104\n','').replace(',raw=raw104','#kit')
y=cut(y,"const core=blob(decode('",'\nT.ColorManagement','#three');y=cut(y,'src77={','\nfor(const [k,o] of Object.entries({day:','src77=#pics');y=cut(y,'const sky102={','\n','const sky102=#sky');y=cut(y,"const data105=()=>'",'\n// ---- 개발판 105: 주행 소리 켜고',"const data105=()=>data104.take('sound')");y=cut(y,",src=Uint8Array.from(atob('",'\n // RFC 1951','#kit');y=cut(y,' // RFC 1951',' const lin=new Float32Array(256)')
assert.equal(x.length,y.length);assert(x===y,'코드가 다르다')
// 4. 옛 브라우저용 풀기가 브라우저의 것과 같은 값을 낸다
const old=new Function('src','raw',h.slice(h.indexOf('const inflate104=(src,raw)=>{')+29,h.indexOf(' return raw}\n'))+';return raw');assert.equal(sha(old(raw(kit),new Uint8Array(size))),sha(zlib.inflateRawSync(raw(kit))))
{const U=new Function('inflate104','DecompressionStream',d('unzip.js')+';return unzip104'),slow=[];const none=U((b,o)=>(slow.push(1),old(b,o)),undefined),fast=U(()=>assert.fail('느린 길'),globalThis.DecompressionStream);assert.equal(sha(await none(get('kit').data,size)),sha(await fast(get('kit').data,size)));assert.equal(slow.length,1)}
// 5. 받는 도구: 온 것부터 꺼내고, 끝까지 안 온 것은 알려 준다
{const gone=[],line={style:{}},doc={querySelector:()=>line,addEventListener:(k,f)=>{doc.end=f}},G={};new Function('globalThis','document',d('data.js'))(G,doc)
 const send=(k,t,p)=>{const e={textContent:t,remove:()=>gone.push(k)};doc.currentScript={previousElementSibling:e,remove:()=>gone.push('me')};G.data104.put(k,p)}
 const early=G.data104.take('kit');send('three','a',.5);assert.equal(line.style.transform,'scaleX(0.3)');assert.equal(await G.data104.take('three'),'a');send('kit','b',1);assert.equal(await early,'b');assert.deepEqual(gone,['three','me','kit','me'])
 assert.equal(G.data104.bar(.5),.8);const lost=G.data104.take('road');doc.end();await assert.rejects(lost);await assert.rejects(G.data104.take('walk'));assert.equal(await G.data104.take('kit'),'b')}
// 6. 비칠 거리를 구울 때 불빛은 그대로 두고 세기만 0으로 했다가 되돌린다
{const s=plain.slice(plain.indexOf('function strip77(look){'),plain.indexOf("let look77=''"));assert(s.includes('sun.target,pulse62]),glow104=pulse62.intensity'));const a=s.indexOf('pulse62.intensity=0;'),b=s.indexOf('r.render(scene,eye)'),c=s.indexOf('pulse62.intensity=glow104;');assert(a>0&&a<b&&b<c)}
// 7. 그림이 오기 전에는 그리지 않고, 첫 그림 다음에 거리 그림과 남은 준비를 한다
{const log=[],raf=[];let ok;const pics104={ready:false,shown:false,wait:new Promise(f=>ok=()=>{pics104.ready=true;f()})},warm96={step:0},G={dopplerGL:()=>log.push('그림'+(pics104.shown?'+거리':'')),refreshDrive:()=>G.dopplerGL({})}
 new Function('globalThis','pics104','warm96','post84','later104','requestAnimationFrame','console',d('wait.js'))(G,pics104,warm96,{},()=>log.push('나머지'),f=>raf.push(f),console)
 assert.equal(G.late104,true);G.dopplerGL({});assert.deepEqual(log,[]);warm96.step=1;G.dopplerGL({});assert.deepEqual(log,['그림']);warm96.step=2;G.dopplerGL({});assert.equal(log.length,1);assert.equal(raf.length,0)
 warm96.step=3;ok();await new Promise(f=>setImmediate(f));assert.equal(G.late104,false);assert.deepEqual(log,['그림','그림']);while(raf.length)raf.shift()();assert.deepEqual(log,['그림','그림','그림+거리','나머지'])}
//    그림이 코드보다 먼저 다 와 있었어도 첫 그림 다음의 일을 빠뜨리지 않는다
{const log=[],raf=[],pics104={ready:true,shown:false,wait:Promise.resolve()},warm96={step:3},G={dopplerGL:()=>log.push('그림'+(pics104.shown?'+거리':'')),refreshDrive:()=>G.dopplerGL({})}
 new Function('globalThis','pics104','warm96','post84','later104','requestAnimationFrame','console',d('wait.js'))(G,pics104,warm96,{},()=>log.push('나머지'),f=>raf.push(f),console);assert.equal(G.late104,false);G.dopplerGL({});while(raf.length)raf.shift()();assert.deepEqual(log,['그림','그림+거리','나머지'])}
// 8. 거리 그림을 나중에 구워도 겹친 잎의 차례와 색 칸이 같게, 준비만 하는 첫 장에서 길 전체로 한 번 채워 재고 되돌린다
{const log=[],tile=(n,l)=>{const batch={count:n,userData:{lite:l==null?undefined:{count:l,isInstancedMesh:true,boundingSphere:null,computeBoundingSphere(){this.boundingSphere='작은'+this.count}}},instanceMatrix:{},isInstancedMesh:true,boundingSphere:null,setMatrixAt(i,m){log.push(m)},setColorAt(){this.instanceColor={}},computeBoundingSphere(){this.boundingSphere='둘레'+this.count}};return {batch,records:Array.from({length:8},(_,i)=>({m:'m'+i,color:i===1?1:0,lod:i?'':'far'}))}},tiles=[tile(5,3),tile(0)]
 const city={traverseVisible(f){for(const {batch} of tiles){f(batch);if(batch.userData.lite)f(batch.userData.lite)}}},G=new Function('streetTiles','city','streetMatrix','mood79',"let lastStreet75='x';"+d('order.js')+';order104();return {fill104,last:lastStreet75}')(tiles,city,{makeScale:()=>'0'},{v:1})
 assert.deepEqual(log,['0','m1','0','m1']);assert.equal(G.last,'');for(const {batch} of tiles){assert.equal(batch.boundingSphere,'둘레2');assert(batch.instanceColor)}assert.deepEqual([tiles[0].batch.count,tiles[0].batch.userData.lite.count,tiles[1].batch.count],[5,3,0]);assert.equal(tiles[0].batch.userData.lite.boundingSphere,'작은0')
 assert(plain.includes("else if(warm96.step===1&&!tun&&city.visible)order104()"))}
// 9. 단계를 처음 켤 때: 오래 걸리는 계산은 조각조각 먼저 하고, 셰이더는 그림자 것까지 미리 준비하고, 다 된 뒤에 화면을 바꾼다
{const log=[],later=[];let look,clock=0;class Any{constructor(){this.children=[];this.texture={};this.uniforms={}}add(){}dispose(){}setSize(){}}Any.prototype.onBeforeCompile=()=>{};const T=new Proxy({},{get:()=>Any}),g={refreshDrive(){log.push('그림')}},fog={},scene={fog,traverse(){}},r={shadowMap:{},info:{programs:[{isReady:()=>ready}]},getRenderTarget:()=>null,setRenderTarget(){},compile(){log.push('셰이더')}};let ready=false
 const L=new Function('globalThis','T','scene','cam','r','ego','u77','clock102','curve61','performance','setTimeout','setInterval','clearInterval','dark104',fs.readFileSync(new URL('../level102/level.js',import.meta.url),'utf8')+';return level102')(g,T,scene,{},r,{},{},{hold:false,random(){}},{},{now:()=>clock},f=>{later.push(f);return 1},f=>{look=f;return 2},()=>{},()=>log.push('그림자 셰이더'))
 L.tool.every(()=>{});L.add(2,{early:()=>[1,2,3].map(n=>()=>{clock+=5;log.push('조각'+n)}),on:()=>log.push('켬'),off:()=>log.push('끔')});g.LEVEL=2;assert.deepEqual(log,[]);assert(L.waiting)
 later.shift()();assert.deepEqual(log.splice(0),['조각1','조각2']);later.shift()();assert.deepEqual(log.splice(0),['조각3','켬','셰이더','그림자 셰이더','끔']);assert.equal(later.length,0)
 await new Promise(f=>setImmediate(f));look();assert(L.waiting);ready=true;look();assert(!L.waiting);assert.deepEqual(log,['켬','그림'])
 assert(d('../level102/levels/7.js').includes('early:()=>'));assert(plain.includes('if(level102.now&&strips77.size>had104&&!clock102.hold){requestAnimationFrame(()=>globalThis.refreshDrive?.());return}'))
 const F=d('first.js');assert(F.includes('const fog=scene.fog;scene.fog=null;try{return r.compileAsync(bag104(veils104(L)),cam,scene)}finally{scene.fog=fog}'))}
console.log(`load104: ${blocks.length} parts unchanged (${(h.length/1e6).toFixed(2)}M chars from ${(plain.length/1e6).toFixed(2)}M), code identical, three r${B.REVISION} same exports and shaders, order ok`)
