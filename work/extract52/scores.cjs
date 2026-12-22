const fs=require('fs'),fn=new Function(fs.readFileSync('bank.js','utf8')+';return sweepBank52')()
for(const file of fs.readdirSync('dev').sort((a,b)=>a-b)){
 const data=new Float32Array(fs.readFileSync('dev/'+file).buffer),s={},results=[]
 for(let i=0;i<data.length;i+=264){
  const z=fn(s,data.subarray(i,i+56),data.subarray(i+56,i+264),22050/512,512/22050)
  if(z)results.push(z)
 }
 console.log(file,...[0,1,2,3].map(j=>Math.max(...results.map(a=>a[j])).toFixed(2)))
 fs.writeFileSync('scores/'+file,JSON.stringify(results))
}
