// One small road-space chevron, oriented to the same eight sectors as the estimate.
// It never reads the position of the emergency vehicle.
const senseMarker=group(scene)
const markerShape=new T.Shape()
markerShape.moveTo(-.49,0);markerShape.lineTo(0,.36);markerShape.lineTo(.49,0)
markerShape.lineTo(.37,-.12);markerShape.lineTo(0,.13);markerShape.lineTo(-.37,-.12);markerShape.closePath()
const markerGeo=new T.ShapeGeometry(markerShape)
for(const [tint,k,y] of [[0xffffff,1.21,.078],[0xe31e46,1,.088]]){
 const m=new T.Mesh(markerGeo,new T.MeshBasicMaterial({color:tint,side:T.DoubleSide,depthWrite:false}))
 m.rotation.x=-Math.PI*.5;m.position.y=y;m.scale.setScalar(k);m.renderOrder=k>1?4:5
 senseMarker.add(m)
}
senseMarker.visible=false
