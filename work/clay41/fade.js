if(over&&rx!=null){
 const fade=Math.min(1,Math.max(0,(12-rx)/5),Math.max(0,(rx+31)/7))
 const alpha=1-.84*fade*fade*(3-2*fade)
 if(blocks.userData.lastAlpha!==alpha||blocks.userData.lastScene!==ws){
  blocks.userData.lastAlpha=alpha;blocks.userData.lastScene=ws
  for(const part of blocks.children){
   if(part.userData.kind!=='deck'&&!part.userData.deckDetail)continue
   if(!part.userData.original){
    part.userData.original=part.material
    if(!deckGhost.has(part.material)){
     const ghost=part.material.clone()
     ghost.transparent=true;ghost.depthWrite=false
     deckGhost.set(part.material,ghost)
    }
   }
   const base=part.userData.original
   part.material=alpha===1?base:deckGhost.get(base)
   if(alpha<1)part.material.opacity=alpha
  }
 }
}
