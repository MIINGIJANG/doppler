globalThis.matchMedia=()=>({matches:true})
globalThis.frames=[]
import fs from 'node:fs';
import assert from 'node:assert/strict';
// 배포 파일은 큰 자료를 코드 뒤로 떼어 놓았다(개발판 104). 3D 코드를 돌려 보려면 build.py가 함께 만드는 떼기 전의 글을 읽는다
const given=fs.readFileSync(process.argv[2],'utf8'),html=given.includes('data104.put(')?fs.readFileSync(new URL('../v26/plain.html',import.meta.url),'utf8'):given,src=html.split('<script>\n{')[1].split('</script>')[0];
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
for(const [y,s] of [[3.5,1],[10.5,-1]]){
 const pos=u=>[45+s*(u<4?8*u-u*u:16),y]
 for(const [t,brake] of [[2,true],[4.5,true],[5,false]]){
 const c={pos:brake?pos:u=>[45+s*u*8,y]},q={s,c,x:c.pos(t)[0],y,h:[s,0]}
 draw(t,1.5,{list:[q],mx:0,truck:null,target:null})
 const v=cars[5].userData.brakeLamp?.emissiveIntensity
 console.log(y,t,v)
 assert(brake?v>4:v<1)
 }
}
