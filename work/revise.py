from pathlib import Path as P
def read(p):return P('work/'+p).read_text()
def write(p,s):P('work/'+p).write_text(s)
def cut(s,a,b,v):return s[:s.index(a)]+v+s[s.index(b,s.index(a)):]
s=read('before/pearl').split('let p=group')[0].replace("function pearl(){","function unpack(data){").replace("atob('@model')","atob(data)")
write('pearl',s+'return geo}\n'+read('newparts'))
s=read('before/vehicle')
s=cut(s,'for(let [rad','mesh(p,new T.SphereGeometry','}\n').replace('return bake(p)','return rig(bake(p),[-1.38,1.36],.372,.887)')
write('vehicle',s)
s=read('before/link')
s=cut(s,'for(let s of [-1,1])for(let z','const foliage',read('extra'))
s=cut(s,'box(ground,0xa6','for(let s of [-1,1])',read('road'))
s=cut(s,'if(j%2===0)','const batches',read('city'))
s=s.replace('box(ground,0xf6f7fa,x,.065,-105,.26,.14,290)','for(let j=-3;j<30;j++)box(marks,0xf6f7fa,x,.065,-8*j,.26,.14,8)').replace('1.96,.006','1.96,.006')
s=s.replace('box(junction,0xa6adb5,0,0,0,200,.052,15)','''box(junction,0xb5bbc2,0,0,0,200,.052,15).receiveShadow=true
for(let s of [-1,1]){
box(junction,0xffc45a,-5.25+54*s,.032,0,86,.008,.145)
box(junction,white,-5.25+5*s,.035,10.76*s,10,.01,.3)
for(let j=-6;j<=6;j++)box(junction,white,-5.25+12.35*s,.032,j*1.05,2.35,.008,.48)
for(let j=0;j<10;j++)for(let k of [-1,1])box(junction,white,-5.25+s*(16+j*8),.032,k*3.5,3.7,.007,.12)
}''')
s=s.replace('mesh(junction,new T.SphereGeometry(.19,16,10),0xff272c','for(let k of [0,.5])mesh(junction,new T.SphereGeometry(.168,16,10),0x33404b,x-s*(5-k),5.4,s*9+.18);mesh(junction,new T.SphereGeometry(.19,16,10),0xff272c')
s=s.replace('psi,result,sir','psi,result,sir,speed=60')
s=s.replace('cam.position.set(3.6,3.35,5.85);cam.lookAt(0,.73,0)','let f=Math.max(1, .69/(a*Math.tan(cam.fov*Math.PI/360))/1.75);cam.position.set(4.38*f,3.08*f+.54,5.76*f);cam.lookAt(0,.72,0)')
s=s.replace('ground.position.x=0;', '''roll(ego,mx)
sun.intensity=tun?.48:1.52
for(const [o,s] of beacons)o.material.opacity=sir&&target&&Math.sin(t*18)*s>0?5:0
ground.position.x=0;''')
s=s.replace('city.visible=!tun&&rx==null','city.visible=!tun&&(rx==null||over)')
s=s.replace("o.userData.wall=b.kind==='wall'","""o.userData.wall=b.kind==='wall'
o.receiveShadow=true
if(b.kind==='bld'&&Math.abs(x)<55){
for(let level=2;level<y-1;level+=3)box(blocks,0xd5dfe7,x,level,z,w+.05,1.24,l+.05)
box(blocks,0xf9fbff,x,y,z,w+.3,.35,l+.3)}
if(b.kind==='deck'){
for(let side of [-1,1]){box(blocks,white,x,b.z2+.02,z+side*3,.95*w,.025,.13);box(blocks,0xeeb842,x,b.z2+.02,z+side*.13,w,.025,.09)}
}
if(b.kind==='wall')for(let ht of [.5,3.85]){let rail=box(blocks,0x6c829b,x,ht,z,w+.08,.14,l);rail.userData.wall=true}""")
s=cut(s,'list.forEach((q,i)=>','mats.get(0xfe3649)',"""list.forEach((q,i)=>{
const id=q.c&&live&&Array.isArray(traffic)?traffic.indexOf(q.c):i,key=id<0?i:id
let obj=fleet[key]
if(!obj){
obj=fleet[key]=casts(car([0x9daab9,0xbec6ce,0x93a0ae,0xc3c9d2][key%4]))
if(key%3===1){obj.scale.set(1.045,1.13,1.055);box(obj,0x516071,0,1.524,.34,1.16,.027,.83)}
}
const x=q.x-(live?mx:0)
place(obj,x,q.y,q.h);roll(obj,(x+mx)*q.h[0]/obj.scale.z)
})
truck.visible=false;if(tr){place(truck,tr.rel(t),tr.y,[1,0]);roll(truck,mx+tr.rel(t))}
amb.visible=fire.visible=police.visible=false
if(target){
const ev=({fire,police,amb})[VT]||amb
place(ev,target[0],target[1]+my,h,target[2])
roll(ev,((mx+target[0])*h[0]+(target[1]+my)*h[1])/ev.scale.z)
}
""")
s=s.replace('speed=60','speed=60,traffic=null')
s=s.replace('o.visible=!!d;o.material.opacity=d?.[i]*.8+.055||0','o.visible=!!d&&d[i]>.09;o.material.opacity=d?.[i]*.84+.09||0')
s=cut(s,'let label=inspect','globalThis.refreshDrive?.()\n}catch',read('hud'))
write('link',s)
s=read('before/integrate.py').replace('psi:live','traffic:live?G.cars:null,speed:live?Math.max(0,(G.myX(t+.05)-mx)*72):opt.my,psi:live')
s=s.replace("read_text().replace('@model'","read_text().replace('@wheel',base64.b64encode(Path('work/wheel.bin').read_bytes()).decode()).replace('@model'")
s=cut(s,'  const tailView','  globalThis.pearlFallback',read('controls'))
s=s.replace("src=src.replace('<title>","src=src.replace('</style>',Path('work/ui').read_text()+'</style>',1)\nsrc=src.replace('<title>")
write('integrate.py',s)
