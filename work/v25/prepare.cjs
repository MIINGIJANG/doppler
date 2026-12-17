const fs=require('fs'),root='work/v25/'
const ft=new Function(fs.readFileSync(root+'features.js','utf8')+';return trackFeatures')()
let all=[]
const [low,high,key]=process.argv.slice(2)
for(let i=+low;i<+high;i++){
 let p=root+'raw/'+i+'.json';if(!fs.existsSync(p))continue
 const {frames,row}=JSON.parse(fs.readFileSync(p)),h=[]
 for(const [t,th,v,r,det,mo,f,d] of frames){
 const x=ft(h,f,t)
 if(!det||!d)continue
 all.push(i,t,th,v,r,mo==='approach'?0:mo==='pass'||mo==='recede'?1:2,...d,...x)
 }
}
console.log('prepared',key,all.length/87)
fs.writeFileSync(root+key+'.bin',Buffer.from(new Float32Array(all).buffer))
