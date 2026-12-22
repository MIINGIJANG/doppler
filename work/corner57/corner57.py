def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('bridgeGround.visible=!!(over&&rx!=null&&!tun)','bridgeGround.visible=!!(rx!=null&&!tun)')
 sub('x+s*6,-.18,-10,12,.32,490','x+s*16,-.18,-10,32,.32,490')
 sub('const crossingPavement=','''// Continuous side-street sidewalks and corner facades.
for(const side of [-1,1])for(const dir of [-1,1]){
 const corner=-5.25+side*11;
 box(junction,0xd6d6d0,corner+side*44,.032,dir*9.47,88,.135,3.86)
 box(junction,0xbcbdba,corner+side*44,.044,dir*7.56,88,.115,.10)
 const x=corner+side*13.4
 box(junction,0xdce0df,x,5.35,dir*13.45,11.5,10.7,3.95)
 for(let floor=0;floor<4;floor++){
  const y=1.52+floor*2.58
  for(let k=-1;k<=1;k++)box(junction,0x65869b,x+3.68*k,y,dir*11.45,3.37,floor?1.45:2.26,.09)
  box(junction,0x65869b,x-side*5.76,y,dir*13.45,.084,floor?1.45:2.26,3.4)
 }
 box(junction,0xb2c0c9,x,2.83,dir*13.21,11.75,.18,4.48)
}
const crossingPavement=''')
 sub('o.position.y>5&&Math.abs(o.position.z)>8','o.position.y>5&&Math.abs(o.position.z)>8&&Math.abs(o.position.z)<10')
 sub('let x=-5.25+s*11.6','let x=-5.25+s*11.33')
 sub('const corner=-5.25+s*11.6','const corner=-5.25+s*11.33')
 sub('corner+s*(.8+j*.96)','corner+s*(2.72+j*.96)')
 sub('corner+k*2.19,.061,11.48*s,4.42','corner+k*3.38,.061,11.48*s,6.78')
 sub('corner+2.34*k+m*.64','corner+4.52*k+m*.64')
 sub('12.35*s,.032,j*1.05,2.35','12.64*s,.032,j*1.05,2.12')
 sub("-5.25+54*s,.032,0,86","-5.25+55.5*s,.032,0,83")
 sub("s*(16+j*8),.032","s*(16.4+j*8),.032")
 return s
