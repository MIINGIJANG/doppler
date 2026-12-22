if(variety===0){
 const fabric=local(9)>.5?0x547b70:0x9c6351
 box(city,fabric,walkEdge-s*.72,2.65,z,1.47,.18,span-.3).rotation.z=-s*.16
 box(city,fabric,walkEdge-s*1.42,2.44,z,.09,.23,span-.3)
 for(let k of [-1,1])box(city,trim,walkEdge-s*.28,1.12,z+3*k,.13,2.24,.1)
}else if(variety===2){
 for(let y=5.4;y<height-1;y+=2.79)for(const k of [-1,1]){
  box(city,trim,walkEdge-s*.48,y,z+k*3.73,1.21,.16,5.25)
  box(city,0x97abb6,walkEdge-s*1.02,y+.51,z+k*3.73,.09,.88,5.16)
 }
}else if(variety===3){
 for(const k of [-1,0,1])box(city,0x566d7a,walkEdge-s*.18,height*.5,z+k*6.94,.43,height,.36)
 box(city,pane,b+s*.18*depth,height+2.05,z,depth*.53,4.1,span*.74)
}
