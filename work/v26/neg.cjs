const fs=require('fs'),src=fs.readFileSync(process.argv[2],'utf8').split('<script>\n{')[1].split('const $ = (id)')[0]
const {analyzeBuffers}=new Function(src+';return {analyzeBuffers}')()
let fail=0
for(let [kind,sr] of [['silence',22050],['silence',48000],['broadband',22050],['motor',22050],['motor',44100],['single',22050],['ticks',22050],['dupe',22050],['mono',44100]]){
 let seed=2243;let rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296-.5)
 let x=Float32Array.from({length:sr*7},(_,i)=>{
 const t=i/sr,p=2*Math.PI*t
 if(kind==='silence')return 0
 if(kind==='single')return .05*Math.sin(p*855)
 if(kind==='ticks')return (i%7400===0)?.33:0
 if(kind==='motor')return .013*Math.sin(p*(330+t*27))+.025*Math.sin(2*p*(330+t*27))+.004*rand()
 return .05*rand()
 })
 let ch=kind==='mono'?[x]:[x,x],arr=analyzeBuffers(ch,sr,kind==='mono'?null:[[0,0,0],[.14,0,0]],()=>0,()=>14)
 let alarm=arr.filter(r=>r.detected).length,ridge=arr.filter(r=>r.ridge).length
 console.log(kind,sr,alarm,ridge,arr.every(r=>Number.isFinite(r.score)))
 fail+=+(alarm>0)
}
console.log('false alarms',fail)
