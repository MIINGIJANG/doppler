import fs from 'node:fs'
const html=fs.readFileSync('outputs/Doppler-v24-3D.html','utf8'),src=html.split('<script>\n{')[1].split('</script>')[0]
new Function('{'+src)
const sim=new Function(src.slice(0,src.indexOf('  const n = Math.floor(dur * sr);',src.indexOf('function simulate(')))+'return {myX,SC,XI,pos:crossPos||(t=>[vm*t+xr(t),lane.y,1])}};return simulate')()
globalThis.pearlStatus={};const s=html.split('<script type=module>')[1].split('</script>')[0]
let ctx={createRadialGradient:()=>({addColorStop(){}}),fillRect(){}}
Object.assign(globalThis,{window:{dispatchEvent(){}},document:{createElement:()=>({style:{},getContext:()=>ctx}),getElementById:()=>({parentNode:{appendChild(){}}})}})
await new Function('return (async()=>{'+s.replace("URL.createObjectURL(new Blob([s],{type:'text/javascript'}))","'data:text/javascript;base64,'+Buffer.from(s).toString('base64')").replace('new T.WebGLRenderer({antialias:true})','{getContext:()=>({isContextLost:()=>false}),setSize(){},setPixelRatio(){},render(scene,c){scene.updateMatrixWorld();globalThis.p=amb.position}}')+'})()')()
let g=new Proxy({createLinearGradient:ctx.createRadialGradient,measureText:()=>({width:100})},{get:(o,k)=>o[k]||(()=>{})})
for(let k of ['pass','crossL','crossR','over']){
let {myX,SC,XI,pos}=sim(k,44100,'fb',{live:true,my:60,ev:80})
for(let t=0;t<=32;t++){
let mx=myX(t),[x,y,z]=pos(t)
dopplerGL({g,W:800,H:600,dpr:1,mx,my:0,t,live:true,rx:XI?XI-mx:null,over:k==='over',tun:false,ws:SC,target:[x-mx,y,z-1],h:[1,0],list:[{x:33,y:3,h:[1,0]}],VT:'amb',psi:0,result:{detected:true,dir:[1,0,0,0,0,0,0,0]},sir:true})
if(p.x!==-y||p.z!==mx-x||p.y!==z-1)throw Error(k)
}console.log(k,'OK')}
console.log(pearlStatus.textContent);pearlStatus.onclick();dopplerGL({g,W:900,H:500,dpr:1,mx:1,my:0,t:0,rx:null,ws:null,list:[],psi:0});console.log(pearlStatus.textContent)
