from pathlib import Path
p=Path('work/link')
s=Path('work/link.old').read_text()
s=s.replace('cam.fov=a<1?56:44','cam.fov=39+Math.max(0,1.1-a)*16').replace('12.4+Math.max(0,1.25/a-1)*7','9.35+Math.max(0,1/a-1)*3.8').replace('1.55,over?5.15:5.7,back);cam.lookAt(-.35,0,-5)','0,over?5.05:5.75,back);cam.lookAt(0,.35,-4.35)')
s=s.replace('ground.position.x=my;ego.rotation.y=psi','ground.position.x=0;ego.rotation.y=psi*.085;ego.position.x=-.09*my').replace('q.y-my','q.y').replace('tr.y-my','tr.y').replace('target[1],h','target[1]+my,h')
s=s.replace('0xb1bdcc','0xadb4bd').replace('0xdce4ed','0xe3e6ea').replace('0xffbf43','0xe8b447').replace('0x78baff,0,.007,-52,2.26,.01,104','0x529ff9,0,.007,-52,1.94,.01,104')
s=s.replace('for(let j=-4;j<28;j++){','''box(ground,0xf6f7fa,x,.065,-105,.26,.14,290)
for(let j=-4;j<28;j++){''')
a=s.index('let z=-j*8');b=s.index('const batches',a)
s=s[:a]+'''let z=-j*8
box(tunnel,0xffe7a1,x-s*.23,5,z,.21,.17,4)
if(j%2===0){
let h=5+9*(.5+.5*Math.sin(j*2.4+s)),b=x+s*(13+2.5*Math.cos(j*7+s))
box(city,0xf0f2f5,b,h/2,z,12,h,15.2)
box(city,0xe2e7ec,b-s*6,.94,z,.08,1.88,14.7)
for(let i=0;i<5;i++)box(city,0xf6f8fa,b-s*6.05,h/2,z-6+i*3,.24,h,.3)
box(city,0xe1e5e9,b-s*6.05,h-.5,z,.2,.42,15.2)
let tx=x+s*2.7
box(city,0xabb5b7,tx,1,z,.15,2,.15)
mesh(city,foliage,0xc5d3cf,tx,2.9,z).scale.set(1.23,1.85,1.23)
}else{
box(city,0xaab3be,x+s*1.25,3.15,z,.09,6.3,.09)
box(city,0xb4bec7,x+s*.24,6.28,z,2.14,.09,.17)
}
}
}
''' + s[b:]
s=s.replace('0xdce4ec','0xeff1f5').replace('0x8597aa:0xa4b3c2','0x9fa6af:0xb5bdc6')
s=s.replace('const ego=', '''const ego=''').replace('const ground=', 'const ground=')
s=s.replace('mats.get(red).emissive.setHex','mats.get(0xfe3649).emissive.setHex').replace('0x99000a','0xdd0015')
s=s.replace('let d=result','let d=result')
p.write_text(s)
p=Path('work/integrate.py')
s=Path('work/old.py').read_text().replace('v+=Path',"""v=v[:v.index('function car(')]+Path('work/vehicle').read_text()
v=v.replace('0xeff5fc','0xf7f8fa').replace('0x25394e','0x334051').replace('n=32','n=48').replace('**.32','**.49').replace('0xb2c0d4,1.85','0xbac1ca,2.26').replace('0xfff8ee,2.05','0xfffcfa,1.52')
v+=Path""")
p.write_text(s)
