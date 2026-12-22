const fs=require('fs'),src=fs.readFileSync('before.html','utf8').split('<script>\n{')[1].split('const $ = (id)')[0]
const fn=new Function(src.replace('function yelp53','function old53')+fs.readFileSync('bank.js','utf8')+';return yelp53')()
for(let id of fs.readdirSync('dev').map(Number).filter(i=>i<=200).sort((a,b)=>a-b)){
 if(id<121||id%4!=+process.argv[2])continue
 const x=new Float32Array(fs.readFileSync('dev/'+id).buffer),N=512,s={},res=[]
 for(let i=256;i<x.length/2-2048;i+=N){
  const q=fn({N,sr:22050,bufL:[0,x.length/2].map(j=>x.subarray(j+i,j+i+2048))},s)
  if(q!=null)res.push([q,s.extra])
 }
 fs.writeFileSync('scores/'+id,JSON.stringify(res))
}
