const fs=require('fs'),fn=new Function(fs.readFileSync('bank.js','utf8')+';return sweepBank52')()
const cnt={}
for(const file of fs.readdirSync('dev').sort((a,b)=>a-b)){
 const data=new Float32Array(fs.readFileSync('dev/'+file).buffer),s={},results=[]
 for(let i=0;i<data.length;i+=264){
  const z=fn(s,data.subarray(i,i+56),data.subarray(i+56,i+264),22050/512,512/22050)
  if(z)results.push(z)
 }
 const k=file<=80?'w':file<=100?'y':file<=120?'h':'negative'
 if(results.length)cnt[k]=(cnt[k]||0)+1
 if(results.length&&k==='negative')console.log(file,results[0])
}
console.log(cnt)
