// 비칠 거리를 구울 때처럼 거리를 길 전체로 채운다
function fill104(){for(const {batch,records} of streetTiles){if(batch.userData.lite)batch.userData.lite.count=0;const n=records.length/4;for(let i=0;i<n;i++){const q=records[i];batch.setMatrixAt(i,q.lod==='far'||q.mood&&!(q.mood&mood79.v)?streetMatrix.makeScale(0,0,0):q.m);if(q.color)batch.setColorAt(i,q.color)}batch.count=n;batch.instanceMatrix.needsUpdate=true;if(batch.instanceColor)batch.instanceColor.needsUpdate=true}}
// 겹친 잎을 그리는 차례는 묶음마다 처음 한 번 잰 둘레(boundingSphere)로 정해지고, 묶음의 색 칸도 처음 채울 때 생긴다. 거리 그림을 나중에 구우면
// 그 둘을 다른 순간에 하게 되어 잎 가장자리가 조금 달라지고 셰이더를 한 번 더 만든다. 그래서 준비만 하는 첫 장에서 구울 때와 똑같이 채워 재 둔다
function order104(){
 const was=streetTiles.map(({batch})=>[batch,batch.count,batch.userData.lite?.count]);fill104()
 city.traverseVisible(o=>{if(o.isInstancedMesh&&o.boundingSphere===null)o.computeBoundingSphere()})
 for(const [b,n,l] of was){b.count=n;if(b.userData.lite)b.userData.lite.count=l}
 lastStreet75=''
}
