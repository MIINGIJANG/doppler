
const W=buildScene({cross:false,wall:'both',tunnel:false});
draw(0,1.2,{mx:85,rx:null,ws:W});
const R=W.boxes.find(b=>b.side==='R'),L=W.boxes.find(b=>b.side==='L');
assert.equal(R.z2,4);assert.equal(L.z2,4); // exact unchanged acoustic height
let shifted=0;
for(const {batch,records} of EX.streetTiles)for(let i=0;i<records.length;i++){
 const rec=records[i],dx=batch.userData.shift[i]||0,edge=rec.tree?.side===1?-R.y1:rec.tree?.side===-1?L.y2:null;
 if(edge!==null)assert.ok(rec.tree.inner+rec.tree.side*dx>=edge+.439);
 else assert.equal(dx,0,'nontree building or street furniture never moved');
 if(dx!==0)shifted++;
}
assert.ok(shifted>0,'tree clusters too close to the road wall were moved');
for(const k of ['wallConcrete','wallAcrylic','wallPosts'])assert.equal(EX.blocks.children.filter(o=>o.userData.kind===k).length,2);
const acrylic=EX.blocks.children.filter(o=>o.userData.kind==='wallAcrylic');
assert.ok(acrylic.every(o=>o.material.transparent&&!o.material.depthWrite&&o.material.depthTest&&o.material.opacity<=.32));
draw(0,1.2,{mx:85,rx:null,ws:null});
assert.ok(EX.streetTiles.every(({batch})=>batch.userData.shift.every(dx=>!dx)));
console.log('Passed: tree clearances on both sides, one post/acrylic/concrete assembly each, intact acoustic geometry and original tree placement after walls are off.');

