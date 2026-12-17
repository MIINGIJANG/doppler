import fs from 'node:fs'
const html=fs.readFileSync('outputs/Doppler-v24-3D.html','utf8'),src=html.split('<script>\n{')[1].split('</script>')[0]
new Function('{'+src)
const sim=new Function(src.slice(0,src.indexOf('  const n = Math.floor(dur * sr);',src.indexOf('function simulate(')))+'return {myX,SC,XI,pos:crossPos||(t=>[vm*t+xr(t),lane.y,1])}};return simulate')()
globalThis.pearlStatus={};const s=html.split('<script type=module>')[1].split('</script>')[0]
let ctx={createRadialGradient:()=>({addColorStop(){}}),fillRect(){}}
Object.assign(globalThis,{window:{dispatchEvent(){}},document:{createElement:()=>({style:{},getContext:()=>ctx}),getElementById:()=>({parentNode:{appendChild(){}}})}})
await new Function('return (async()=>{'+s.replace('const ego=',fs.readFileSync('work/raster','utf8')+';const ego=').replace("URL.createObjectURL(new Blob([s],{type:'text/javascript'}))","'data:text/javascript;base64,'+Buffer.from(s).toString('base64')").replace('new T.WebGLRenderer({antialias:true})','{getContext:()=>({isContextLost:()=>false}),setSize(){},setPixelRatio(){},render(scene,c){scene.updateMatrixWorld();preview(scene,c)}}')+'})()')()
let g=new Proxy({createLinearGradient:ctx.createRadialGradient,measureText:()=>({width:100})},{get:(o,k)=>o[k]||(()=>{})})
globalThis.fs=fs;globalThis.W0=480;globalThis.H0=550;
pearlStatus.onclick();dopplerGL({g,W:W0,H:H0,dpr:1,mx:24,my:0,t:1,live:true,rx:null,ws:null,target:[6,3.5,0],h:[1,0],list:[[35,0],[34,3.5],[13,-3.5],[0,10.5],[20,7],[45,14]].map(([x,y])=>({x:x+24,y,h:[y>5?-1:1,0]})),VT:'amb',psi:0,sir:true})