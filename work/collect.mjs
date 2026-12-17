import fs from 'node:fs'
const html=fs.readFileSync('outputs/Doppler-v24-3D.html','utf8'),src=html.split('<script>\n{')[1].split('</script>')[0]
new Function('{'+src)
const sim=new Function(src.slice(0,src.indexOf('  const n = Math.floor(dur * sr);',src.indexOf('function simulate(')))+'return {myX,SC,XI,pos:crossPos||(t=>[vm*t+xr(t),lane.y,1])}};return simulate')()
globalThis.fs=fs;globalThis.pearlStatus={};const s=html.split('<script type=module>')[1].split('</script>')[0]
let ctx={createRadialGradient:()=>({addColorStop(){}}),fillRect(){}}
Object.assign(globalThis,{window:{dispatchEvent(){}},document:{createElement:()=>({style:{},getContext:()=>ctx}),getElementById:()=>({parentNode:{appendChild(){}}})}})
await new Function('return (async()=>{'+s.replace('const ego=',fs.readFileSync('work/dump','utf8')+';const ego=').replace("URL.createObjectURL(new Blob([s],{type:'text/javascript'}))","'data:text/javascript;base64,'+Buffer.from(s).toString('base64')").replace('new T.WebGLRenderer({antialias:true})','{getContext:()=>({isContextLost:()=>false}),domElement:{height:450},getPixelRatio:()=>1,setViewport(){},setSize(){},setPixelRatio(){},render(scene,c){scene.updateMatrixWorld();capture(scene,c)}}')+'})()')()
let g=new Proxy({createLinearGradient:ctx.createRadialGradient,measureText:()=>({width:100})},{get:(o,k)=>o[k]||(()=>{})})

globalThis.prefix=process.argv[2]
for(globalThis.which=0;which<3;which++){
const cross=which===1,rx=cross?16:null,ws=cross?sim('crossL',44100,'fb',{live:true}).SC:null
dopplerGL({g,W:760,H:450,dpr:1,mx:24,my:0,t:1,live:true,rx,ws,behind:which===2,target:cross?[14.25,3,0]:which===2?[-16,3.5,0]:[5,3.5,0],h:cross?[0,-1]:[1,0],list:[[32,0],[21,3.5],[9,-3.5],[0,10.5],[18,7],[45,14],[-17,-3.5]].filter(([x])=>!cross||x<4).map(([x,y])=>({x:x+24,y,h:[y>5?-1:1,0]})),VT:'amb',psi:0,sir:true})}
