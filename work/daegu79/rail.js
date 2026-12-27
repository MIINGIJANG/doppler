// 도시철도 3호선처럼 길 위를 가로지르는 모노레일. 배경일 뿐이라 감지와 가림 계산은 이 코드를 모른다.
// 궤도빔 폭 0.85m, 높이 1.8m, 윗면 10m, 차량 3량 46m
const rail79={w:1e4,side:0,on:false},line79=group(ground),cars79=group(line79)
{
 const pier=kit75('railpier').near.wall,m=new T.Matrix4(),p=new T.InstancedMesh(pier,grit78(0xa9aaa8),10);p.frustumCulled=false;p.castShadow=true
 ;[-140,-109,-78,-47,-16.4,16.4,47,78,109,140].forEach((x,i)=>p.setMatrixAt(i,m.makeTranslation(x-5.25,0,0)));line79.add(p);line79.userData.grit=true
 for(const z of [-2.2,2.2]){const b=box(line79,0xaeb0ae,-5.25,9.1,z,330,1.8,.85);b.castShadow=true}
 const e=box(line79,0x6d7478,-5.25,8.3,0,330,.10,.7);e.castShadow=false
 for(const [g,geo] of Object.entries(kit75('railcar').near)){const c=new T.Mesh(geo,g==='pane'?new T.MeshStandardMaterial({color:0x11171c,roughness:.12,envMapIntensity:1.2,emissive:0xffe9c4,emissiveIntensity:0}):skins75[g]);c.castShadow=g==='metal';c.frustumCulled=false;cars79.add(c)}
 // 모노레일이 따라가는 옆길
 for(const s of [-1,1]){const a=box(line79,0x3b3c3e,-5.25+s*70,-.012,0,102,.02,13.4);a.receiveShadow=true;for(const q of [-1,1])box(line79,0xcfcfc9,-5.25+s*70,.002,q*5.9,102,.01,.14)}
}
function railUpdate(mx,now,base,rx,over,hide,night){
 // 앞쪽 거리 칸(16m)에 맞춰 세우고, 지나가면 1056m 앞에 다시 선다
 let w=rx==null?((mx-112+900)%1056+1056)%1056-900:base+16*Math.round((-rx-(over?128:144)-base)/16)
 rail79.on=!hide&&w<150;rail79.w=rail79.on?w:1e4;line79.visible=rail79.on;if(!rail79.on)return
 line79.position.z=w
 const x=((now*12.5+118)%300)-150,back=Math.floor((now*12.5+118)/300)%2
 cars79.position.set(-5.25+(back?-x:x),10,back?-2.2:2.2)
 cars79.children.forEach(c=>{if(c.material.emissiveIntensity!=null&&c.material.color.getHex()===0x11171c)c.material.emissiveIntensity=night*.85})
}
const railClear79=(z,half)=>Math.abs(z-rail79.w)<half+7.2
