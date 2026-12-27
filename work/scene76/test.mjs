// 개발판 76: 낮아진 시점에서도 내 차와 도로 끝이 보이는지, 경고 빛과 카드 색이 표시된 결과만 따르는지, 소리 분석과 안내 문구가 그대로인지 확인
import fs from 'node:fs'
import crypto from 'node:crypto'
import assert from 'node:assert/strict'
const html=fs.readFileSync(process.argv[2],'utf8'),here=new URL('.',import.meta.url)
const text=html.replace(/<script[\s\S]*?<\/script>/g,'')
for(const w of ['실제 도로에서의 감지 성능을 보장하지 않습니다','확률을 뜻하지 않습니다','확률 아님'])assert(text.includes(w),w)
const main=html.split('<script>\n{')[1].split('</script>')[0],core=main.slice(0,main.indexOf('const $ = (id)'))
assert.equal(crypto.createHash('sha256').update(core).digest('hex'),fs.readFileSync(new URL('core.sha256',here),'utf8').trim(),'analysis code changed')

// 화면 안내: 실제 실행 코드에 결과 값만 바꿔 넣는다
const el=(o={})=>({dataset:{},textContent:'',rect:null,on:{},getBoundingClientRect(){return this.rect||{width:0,height:0,left:0,right:0,top:0,bottom:0}},addEventListener(k,f){(this.on[k]??=[]).push(f)},click(trusted=false){for(const f of this.on.click||[])f({isTrusted:trusted===true})},...o})
function page({dark=false}={}){
 const card=el(),ids={},bar=el(),seen=[],clicks=[],root=el({dataset:{appearance:dark?'dark':'light'}})
 const lights=['day','dusk','night'].map(l=>{const b=el();b.dataset.light=l;b.addEventListener('click',()=>clicks.push(l));return b})
 const document={getElementById:k=>ids[k]??=el(),querySelector:q=>q==='.card.live'?card:bar,querySelectorAll:()=>lights,documentElement:root,body:{classList:{contains:()=>false}}}
 class MutationObserver{constructor(f){this.f=f}observe(n){seen.push([n,this.f])}}
 const env={};new Function('document','MutationObserver','globalThis','innerWidth',fs.readFileSync(new URL('../ui76/ui76.js',here),'utf8'))(document,MutationObserver,env,390)
 return {card,ids,bar,lights,clicks,root,env,tell(n){for(const [m,f] of seen)if(m===n)f()}}
}
assert(html.includes(fs.readFileSync(new URL('../ui76/ui76.js',here),'utf8').trim()),'page runs a different snippet')
const p=page(),show=(d,dir,state)=>{Object.assign(p.card.dataset,{detected:'false',held:'false',checking:'false'},d);p.ids.liveDir.textContent=dir;p.ids.state.textContent=state;p.tell(p.card);return p.ids.driveView.dataset.from}
for(const d of ['앞','뒤','왼쪽','오른쪽','좌전방','우전방','좌후방','우후방'])assert.equal(show({detected:'true'},d+' 86%','다가오는 중'),d)
assert.equal(p.card.dataset.calm,'false')
assert.equal(show({detected:'true',held:'true'},'뒤 86%','다가오는 중'),undefined,'held direction must not glow')
assert.equal(show({detected:'true',checking:'true'},'뒤 86%','다가오는 중'),undefined)
assert.equal(show({detected:'false'},'뒤 86%','대기'),undefined)
assert.equal(show({detected:'true'},'확인 중','방금 지나감'),undefined);assert.equal(p.card.dataset.calm,'false','just passed is still urgent')
show({detected:'true'},'앞 80%','멀어지는 중');assert.equal(p.card.dataset.calm,'true')
show({detected:'false'},'','멀어지는 중');assert.equal(p.card.dataset.calm,'false')
assert(!/target|\btruth|emergency|LAST|dopplerGL/.test(fs.readFileSync(new URL('../ui76/ui76.js',here),'utf8')),'must not read simulated positions')
// 어두운 화면은 밤, 직접 고른 조명은 그대로
p.root.dataset.appearance='dark';p.tell(p.root);p.root.dataset.appearance='light';p.tell(p.root);assert.deepEqual(p.clicks,['night','day'])
p.lights[1].click(true);p.root.dataset.appearance='dark';p.tell(p.root);assert.deepEqual(p.clicks,['night','day','dusk'])
assert.deepEqual(page({dark:true}).clicks,['night'])
// 거울은 두 단추 사이에만
Object.assign(p.ids.driveView,{rect:{left:0,right:390,top:0,bottom:496,width:390,height:496}})
p.env.mirrorSlot76();p.ids.roadPicker.rect={left:12,right:150,width:138};p.ids.focusView.rect={left:336,right:378,top:12,width:42,height:42}
const m=p.env.mirrorSlot76();assert(m.left>=150&&m.right<=336)
p.ids.roadPicker.rect={left:12,right:260,width:248};assert.equal(p.env.mirrorSlot76(),null)

// 시점: 실제 장면 코드를 그대로 돌려 화면 비율마다 내 차 전체와 도로가 모이는 곳을 확인
const gradient=()=>({addColorStop(){}}),ctx={createRadialGradient:gradient,createLinearGradient:gradient,fillRect(){},save(){},restore(){},translate(){},scale(){},putImageData(){},fillText(){},createImageData:(w,h)=>({data:new Uint8Array(w*h*4)})}
const button={dataset:{},textContent:'',setAttribute(){}}
Object.assign(globalThis,{matchMedia:()=>({matches:false}),requestAnimationFrame:()=>1,pearlStatus:button,window:{dispatchEvent(){}},document:{createElement:()=>({style:{},getContext:()=>ctx}),getElementById:id=>id==='driveLight'?Object.create(button):button}})
const shim=fs.readFileSync(new URL('../camera65/test.mjs',here),'utf8').match(/^const shim=(".*");?$/m)[1]
globalThis.frames=[]
const script=html.split('<script type=module>')[1].split('</script>')[0]
await new Function('return (async()=>{'+script.replace("URL.createObjectURL(new Blob([s],{type:'text/javascript'}))","'data:text/javascript;base64,'+Buffer.from(s).toString('base64')").replace('new T.WebGLRenderer({antialias:true})',JSON.parse(shim))+'})()')()
let now=1000;Object.defineProperty(performance,'now',{value:()=>now})
const g=new Proxy({createLinearGradient:gradient,measureText:()=>({width:100})},{get:(o,k)=>o[k]||(()=>{})}),owner={myX:t=>15*t},paths={key:owner,ego:t=>[15*t,0],emergency:t=>[101,202,7]}
let low=9,sky=9,top=-9
for(const a of [.52,.62,.8,1,1.5,2.1])for(const tun of [false,true])for(const speed of [0,60]){
 button.dataset.camera='drive'
 for(let i=0;i<40;i++){now+=17;dopplerGL({g,W:a*620,H:620,dpr:1,mx:0,my:0,t:0,live:true,rx:null,ws:null,target:[111,3.5,0],h:[1,0],list:[],truck:{rel:()=>4,y:-3.5},VT:'amb',psi:0,sir:true,paths,tun,speed})}
 for(const x of [-.95,.95])for(const z of [-2.3,2.3])for(const y of [.05,1.45]){const q=new V(x,y,z).project(cam);assert(Math.abs(q.x)<.95&&q.y>-.95&&q.y<.9,`car leaves the frame ${a} ${tun} ${q.x} ${q.y}`);low=Math.min(low,q.y)}
 const far=new V(0,1.2,-260).project(cam);assert(far.z<1&&far.y>0&&far.y<.96,`horizon ${a} ${tun} ${far.y}`);top=Math.max(top,far.y);sky=Math.min(sky,far.y)
}
console.log(`low view keeps car (lowest ${low.toFixed(2)}) and road end (${sky.toFixed(2)}..${top.toFixed(2)}) in frame; alert colour follows shown result only; analysis code unchanged`)
