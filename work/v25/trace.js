function frameVector(A,t,tonal,L,tonDb,fT,dirNow,slope,score,hilo,glide,gconf,tdoa,frac,span,motion){
 const d=dirNow||A.dirS||Array(8).fill(.125)
 const logF=Math.log2(fT/850)
 const row=[...d,...(A.dirS||d),A.placeKey==='lr'?1:0,A.spd??0,A.llr||0,tonal?1:0,L,tonDb,logF,slope||0,score,hilo,glide,gconf||0,tdoa||0,frac,Math.min(2,span||1),motion==='pass'?1:0,...(A.pw||[1,0,0,0]).slice(0,4)]
 while(row.length<36) row.push(0)
 return row.map(x=>Number.isFinite(+x)?+x:0)
}
