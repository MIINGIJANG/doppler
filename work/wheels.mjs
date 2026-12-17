import fs from 'node:fs'
const html=fs.readFileSync('outputs/Doppler-v24-3D.html','utf8'),src=html.split('<script>\n{')[1].split('</script>')[0]
new Function('{'+src)
const sim=new Function(src.slice(0,src.indexOf('  const n = Math.floor(dur * sr);',src.indexOf('function simulate(')))+'return {myX,SC,XI,pos:crossPos||(t=>[vm*t+xr(t),lane.y,1])}};return simulate')()
globalThis.pearlStatus={};const s=html.split('<script type=module>')[1].split('</script>')[0]
let ctx={createRadialGradient:()=>({addColorStop(){}}),fillRect(){}}
Object.assign(globalThis,{window:{dispatchEvent(){}},document:{createElement:()=>({style:{},getContext:()=>ctx}),getElementById:()=>({parentNode:{appendChild(){}}})}})
await new Function('return (async()=>{'+s.replace("URL.createObjectURL(new Blob([s],{type:'text/javascript'}))","'data:text/javascript;base64,'+Buffer.from(s).toString('base64')").replace('new T.WebGLRenderer({antialias:true})','{getContext:()=>({isContextLost:()=>false}),setSize(){},setPixelRatio(){},render(scene,c){scene.updateMatrixWorld();globalThis.cars=[ego,amb,fire,police,truck,...fleet];c.updateMatrixWorld();globalThis.cam=c;globalThis.V=T.Vector3}}')+'})()')()
let g=new Proxy({createLinearGradient:ctx.createRadialGradient,measureText:()=>({width:100})},{get:(o,k)=>o[k]||(()=>{})})
function draw(d,vt='amb',aspect=.594){
dopplerGL({g,W:aspect*570,H:570,dpr:1,mx:d,my:0,t:d/15,live:true,rx:null,ws:null,target:[6,3.5,0],h:[1,0],list:[{x:d+30,y:0,h:[1,0]},{x:42-d,y:7,h:[-1,0]},{x:24,y:-3.5,h:[1,0]}],truck:{rel:()=>4,y:-3.5},VT:vt,psi:0,sir:true})
return cars.map(o=>o.children.filter(w=>w.name==='wheel').map(w=>w.rotation.x))}
for(let [i,vt] of ['amb','fire','police'].entries()){
let before=draw(0,vt),after=draw(.19,vt),paused=draw(.19,vt)
if(JSON.stringify(paused)!==JSON.stringify(after))throw Error('pause')
for(let j of [0,i+1,4,5,6,7]){
 if(after[j].length!==(j===4?6:4))throw Error('missing axle')
 for(let [k,w] of after[j].entries())if((Math.abs(w-before[j][k])>.0001)!==(j!==7))throw Error('spin '+j)
}
console.log(vt,'spin and pause verified')}
pearlStatus.onclick()
for(let a of [.45,.59,.8,1,1.6,2.1]){
draw(0,'amb',a)
let max=0;cars[0].traverse(o=>{if(o.isMesh&&!o.material.map){
let attr=o.geometry.attributes.position,v=new V
for(let j=0;j<attr.count;j++){v.fromBufferAttribute(attr,j).applyMatrix4(o.matrixWorld).project(cam);max=Math.max(max,Math.abs(v.x),Math.abs(v.y))}}})
console.log(a,max);if(max>=1)throw Error('clip')}
