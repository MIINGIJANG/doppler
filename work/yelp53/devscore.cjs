const fs=require('fs'),src=fs.readFileSync('before.html','utf8').split('<script>\n{')[1].split('const $ = (id)')[0]
const fn=new Function(src+fs.readFileSync('bank.js','utf8')+';return yelp53')()
for(let id of fs.readdirSync('dev').sort((a,b)=>a-b)){
 const x=new Float32Array(fs.readFileSync('dev/'+id).buffer),N=512,s={},res=[]
 for(let i=N;i<x.length/2-2048;i+=N){
  const q=fn({N,sr:22050,bufL:[0,x.length/2].map(j=>x.subarray(j+i,j+i+2048))},s)
  if(q!=null)res.push(q)
 }
 console.log(id,Math.max(...res).toFixed(2),Math.max(...res.map((q,i)=>Math.min(q,res[i+1]||0))).toFixed(2))
}
