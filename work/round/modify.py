from pathlib import Path as P
read=lambda n:P('work/round/'+n).read_text()
def cut(s,a,b,v):return s[:s.index(a)]+v+s[s.index(b,s.index(a)):]
s=read('vehicle')
s=cut(s,'if(van){','// Bake static',"""panel(p,trim,0,.402,-2.308,1.352,.199,.11,.069)
panel(p,0xc3cedb,0,.454,-2.372,.39,.096,.012)
for(let side of [-1,1]){
rail(trim,[[.3*side,.692,-2.35],[.677*side,.718,-2.279],[.89*side,.773,-2.085]],.064)
rail(white,[[.335*side,.705,-2.415],[.673*side,.738,-2.344],[.921*side,.794,-2.109]],.025)
for(let z of [-.05,1.115])box(p,trim,side*.956,.837,z,.04,.029,.167)}
return rig(bake(p),[-1.38,1.36],.372,.887)}
""")
s=s.replace('function car(c,van=false){','function car(c,van=false){\nif(van)return coach(c)')
P('work/vehicle').write_text(s+read('coach')+read('auto'))
s=read('link')
s=cut(s,' box(amb,',' box(police,','')
s=s.replace('box(fire,0xcad4df,s*1.05','box(fire,0xcad4df,s*1.092').replace('s*1.08,1.75','s*1.118,1.75')
s=cut(s,'obj=fleet[key]=casts','}\nconst x=q.x','''const shadeColor=[0x93a2af,0xaeb9c4,0x8896a6,0xc1c8cf][key%4]
obj=fleet[key]=casts(key%3===1?crossover(shadeColor):car(shadeColor))
''')
s=s.replace('const foliage=new T.IcosahedronGeometry(1,1)','''const foliage=new T.IcosahedronGeometry(1,2)
const leaves=foliage.attributes.position
for(let i=0;i<leaves.count;i++){
let x=leaves.getX(i),y=leaves.getY(i),z=leaves.getZ(i)
let k=1+.073*Math.cos(7*x+4*y)*Math.sin(5*z-3*x)+.031*Math.sin(12*y+7*z)
leaves.setXYZ(i,x*k,y*k,z*k)}
foliage.computeVertexNormals()
const pole=new T.CylinderGeometry(.068,.106,1,12)''')
s=s.replace('const seed=Math.sin(2.48*j+s*5),height=7+9*(.5+.5*seed)','const seed=Math.sin(2.48*j+s*5),height=6+14*(.5+.5*seed)')
s=s.replace('box(city,0xaab6b6,tx,1.27,z,.19,2.55,.19)','''mesh(city,pole,0x93a09f,tx,1.365,z).scale.y=2.73
box(city,0xdde5e1,tx,.188,z,1.871,.047,5.49)
for(let q of [-1,1])box(city,0xa7bbb3,tx,.378,z+q*1.85,1.695,.395,1.352)''')
s=s.replace('1.28],[-.55','1.44],[-.55').replace('dy+seed*.32','dy+seed*.53').replace('r0*1.06','r0*(1.12+seed*.19)')
s=s.replace('box(city,0xadb7c1,x+s*1.3,3.18,z,.088,6.36,.088)','''mesh(city,pole,0xa7b2be,x+s*1.3,3.18,z).scale.set(.61,6.36,.61)
box(city,0x8796a7,x+s*1.3,.28,z,.233,.55,.233)''')
s=s.replace('for(let y=4.95;', '''if(seed>0){
for(let col=-3;col<=3;col++)box(city,0xf1f4f7,b-s*6.14,height*.5+1.75,z+col*2,.32,height-3.5,.162)
}else{
for(let floor=3.6;floor<height-.5;floor+=3)box(city,0xf6f8fa,b-s*6.15,floor,z,.62,.186,14.7)
}
for(let y=4.95;''')
s=s.replace('0xd3dbe3,b-s*6.04','seed>0?0xc2cdd9:0xb8c9d3,b-s*6.04')
s=s.replace('const wedges=[]','''for(let s of [-1,1]){
const corner=-5.25+s*11.6
for(let j=0;j<4;j++){
let x=corner+s*(.8+j*.96)
box(junction,0x596978,x,.45,s*7.95,.113,.9,.113)
box(junction,0xfce2a3,x,.74,s*7.95,.124,.096,.124)}
box(junction,0x536271,corner,.535,s*9,.296,1.07,.296)
box(junction,0x526170,corner-s*5,5.721,s*9,1.89,.069,.567)
box(junction,0xf8fafc,corner-s*2.81,5.331,s*9,1.654,.607,.149)
box(junction,0x52866e,corner-s*2.81,5.331,s*9+.085,1.588,.548,.035)
for(let k of [-1,1]){
let u=corner-s*2.81+k*.329
box(junction,white,u,5.331,s*9+.116,.037,.347,.018)
for(let d of [-1,1])box(junction,white,u+d*.064,5.425,s*9+.123,.042,.19,.02).rotation.z=d*.772
}
}
const wedges=[]''')
s=s.replace('for(let level=2;level<y-1;level+=3)box(blocks,0xd5dfe7,x,level,z,w+.05,1.24,l+.05)','''for(let level=4.7;level<y-1;level+=3)box(blocks,0xc6d3dc,x,level,z,w+.05,1.56,l+.05)
box(blocks,0xb5c6d4,x,1.7,z,w+.14,3.2,l+.14)
box(blocks,0xf5f7f9,x,3.37,z,w+1.23,.24,l+1.23)
for(let k=-2;k<=2;k++){
for(let side of [-1,1]){
box(blocks,0xe6edf1,x+side*w/2,y*.5,z+k*l*.21,.34,y,.228)
box(blocks,0xe6edf1,x+k*w*.21,y*.5,z+side*l/2,.228,y,.34)}}''')
s=s.replace('o.receiveShadow=true','o.receiveShadow=true')
P('work/link').write_text(s)
