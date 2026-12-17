// Causal input. A short and a long history of mic observations. Relative level only.
// The estimator never receives scene ids, coordinates, scenario timing or source state.
function trackFeatures(history,row,t){
 history.push({row,t})
 while(history.length>1 && t-history[0].t>4.25)history.shift()
 let out=[row[16],row[17],row[18],Math.max(-9,Math.min(9,row[23])),row[25],row[31],row[32],row[33],row[34],row[35]]
 const n=history.length
 for(const len of [.56,3.65]){
  let start=n-1
  while(start>0&&t-history[start-1].t<len)start--
  let dir=Array(16).fill(0),means=Array(8).fill(0),sumT=0,sumT2=0,sumL=0,sumTL=0
  let minF=2,maxF=-2,totF=0,ton=0,h=0,at=0,med=0,sumL2=0,tt=0,dt=0
  const count=n-start
  for(let j=start;j<n;j++){
   const q=history[j].row,u=history[j].t-t
   for(let k=0;k<16;k++)dir[k]+=q[k]/count
   const obs=[q[19],Math.min(50,q[21]),q[24],q[26],q[27],q[28],q[29],q[30]]
   for(let k=0;k<8;k++)means[k]+=obs[k]/count
   med+=q[17]/count
   if(!q[19])continue
   ton++;sumT+=u;sumT2+=u*u;sumL+=q[20];sumTL+=q[20]*u;sumL2+=q[20]*q[20]
   minF=Math.min(minF,q[22]);maxF=Math.max(maxF,q[22]);totF+=q[22]
   dt+=q[28]*u;tt+=q[28]
  }
  const denom=sumT2*ton-sumT*sumT
  const trend=(x,y)=>denom>.02?Math.max(-25,Math.min(25,(ton*y-sumT*x)/denom)):0
  let avg=ton?sumL/ton:0
  out.push(...dir,...means,med,trend(sumL,sumTL),trend(tt,dt),ton?minF:0,ton?maxF:0,ton?totF/ton:0,ton?Math.min(20,Math.sqrt(Math.max(0,sumL2/ton-avg*avg))):0)
  if(len<1){h=avg;history.short=ton?avg:null}
  else out.push(history.short!=null&&ton?Math.max(-24,Math.min(24,history.short-avg)):0)
 }
 return out
}
