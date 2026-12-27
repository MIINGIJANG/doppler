globalThis.matchMedia=()=>({matches:false})
globalThis.frames=[]
import fs from 'node:fs';
import assert from 'node:assert/strict';
const html=fs.readFileSync(process.argv[2],'utf8'),src=html.split('<script>\n{')[1].split('</script>')[0];
new Function('{'+src);
const script=html.split('<script type=module>')[1].split('</script>')[0];
const gradient=()=>({addColorStop(){}});
const ctx={createRadialGradient:gradient,createLinearGradient:gradient,fillRect(){},save(){},restore(){},translate(){},scale(){},putImageData(){},fillText(){},createImageData(w,h){return {data:new Uint8Array(w*h*4)}}};
const button={dataset:{},textContent:'',setAttribute(){}};
Object.assign(globalThis,{pearlStatus:button,window:{dispatchEvent(){}},document:{createElement:()=>({style:{},getContext:()=>ctx}),getElementById:id=>id==='driveLight'?(globalThis.lightBtn=Object.create(button)):button}});
const shim="{isWebGLRenderer:true,domElement:{height:620},getPixelRatio:()=>1,setViewport(){},shadowMap:{},capabilities:{getMaxAnisotropy:()=>4},getContext:()=>({isContextLost:()=>false}),setSize(){},setPixelRatio(){},render(scene,c){globalThis.frames.push([false,scene.background,amb.visible,ego.visible]);scene.updateMatrixWorld(true);globalThis.cars=[ego,amb,fire,police,truck,...fleet];c.updateMatrixWorld(true);globalThis.cam=c;globalThis.V=T.Vector3;globalThis.sky=scene.background;globalThis.EX={T,city,junction,blocks,streetTiles,ribbon,wedges};globalThis.clip=scene.fog}}";
await new Function('return (async()=>{'+script.replace("URL.createObjectURL(new Blob([s],{type:'text/javascript'}))","'data:text/javascript;base64,'+Buffer.from(s).toString('base64')").replace('new T.WebGLRenderer({antialias:true})',shim)+'})()')();
const stamps=[];const g=new Proxy({createLinearGradient:gradient,fillText:(...a)=>stamps.push(a),roundRect:(...a)=>stamps.push(a),measureText:()=>({width:100})},{get:(o,k)=>o[k]||(()=>{})});
const owner={myX:t=>15*t}, paths={key:owner,ego:t=>[15*t,0],emergency:t=>[101+10*Math.cos(t),202+10*Math.sin(t),7]};
function draw(t,aspect=1.55,more={}){
 const mx=t*15;
 dopplerGL({g,W:aspect*620,H:620,dpr:1,mx,my:0,t,live:true,rx:null,ws:null,target:[111-mx,3.5,0],h:[1,0],
    list:[{x:42-t*8,x0:42,y:7,s:-1,h:[-1,0]},{x:31,x0:31,y:-3.5,s:1,h:[1,0]}],truck:{rel:()=>4,y:-3.5},VT:'amb',psi:0,sir:true,paths,...more});
}
const wheels=o=>o.children.filter(w=>w.name==='wheel');
const spin=o=>wheels(o).map(w=>w.userData.spin.rotation.x);
const {buildScene}=new Function(src.slice(0,src.indexOf("const $ = (id)"))+";return {buildScene}")();
let now=1000
globalThis.requestAnimationFrame=()=>1
Object.defineProperty(performance,'now',{value:()=>now})
let delta=0
for(const a of [.52,1,1.6,2.1])for(const tun of [false,true])for(const mode of ['drive','wide','clay']){
 button.dataset.camera=mode
 for(let i=0;i<32;i++){now+=17;draw(0,a,{tun,speed:60});assert(cam.position.toArray().every(Number.isFinite))}
 const anchor=()=>new V(0,.73,0).project(cam)
 const p=anchor(),z=cam.zoom
 for(const speed of [60,55,45,25,10,4,0]){
  draw(0,a,{tun,speed})
  delta=Math.max(delta,p.distanceTo(anchor()))
  assert(cam.zoom>=z)
 }
 if(mode!=='clay')assert(cam.zoom>z)
}
console.log('max anchor deviation',delta)
assert(delta<.001)
