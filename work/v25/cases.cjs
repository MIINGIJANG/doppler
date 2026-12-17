function make(i){
 let seed=(i+150032)*16807>>>0
 const r=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
 const pick=a=>a[Math.floor(r()*a.length)]
 for(let j=0;j<4;j++)r()
 let kinds=['pass','passR','approach','oncoming','opp2','opp3','pass','oncoming','crossL','crossR','over','over','crossL','crossR','passR','pass','opp2','oncoming','over','approach']
 const kind=i>=30000?(i%2?'horn':'none'):kinds[i%20],my=pick([0,35,40,50,60,60,60,70,80]),ev=kind.startsWith('pass')||kind==='approach'?Math.max(55,my+pick([15,20,30,40,50])):pick([55,65,75,80,90,105])
 let opts={seed:i+78601,my,ev,mics:2,music:false,siren:pick(['wail','yelp','hilo']),win:pick(['closed','closed','closed','openL','openR','openB']),wall:pick([false,false,'L','R','both']),traffic:true,truck:r()<.21,tunnel:r()<.12,yaw:pick(['weave','weave','normal','none']),sirenDb:95+Math.floor(r()*10),sirenF:.91+r()*.18,sirenRate:.82+r()*.38}
 return {kind,opts,place:pick(['fb','lr'])}
}
module.exports=make
