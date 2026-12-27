from pathlib import Path
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('const bases=variety===0?3:5;', '''// Framed shop entry with a shaded transom, kept inside the lot.
const entry68=z+lopsided*(variety===0?3.4:1.72)
box(city,0x566d7a,walkEdge-s*.19,1.25,entry68,.16,2.5,1.98)
for(const sign of [-1,1])box(city,pane,walkEdge-s*.28,1.19,entry68+sign*.465,.06,2.26,.86)
box(city,trim,walkEdge-s*.33,2.52,entry68,.6,.1,2.22)
const bases=variety===0?3:5;''')
 sub('const glassHeight=variety','if(y+(variety===3?.99:variety===0?.52:.775)>height-.16)break;\n const glassHeight=variety')
 sub('  const value62=local','''  // Return windows on both end walls for oblique and reverse views.
  if(variety!==0||level===0){
   const end68=z+k*(half+.025)
   for(const bay of [-1,1])box(city,pane,b+bay*depth*.22,y,end68,depth*(variety===3?.38:.29),glassHeight,.075)
  }
  const value62=local''')
 sub('const growth=.81+local(25)*.31,spread=.82+local(26)*.35;', '''const slim68=local(23)<.36
const growth=.85+local(25)*.26,spread=slim68?.72:.93+local(26)*.16;
const leaf68=local(27)>.5?0x6f9b55:0x508561;''')
 sub('aspect59=.85+.36*local(29)','aspect59=slim68?1.38:.84+.24*local(29)')
 sub('seed>0?0x6f9b55:0x508561,tx+dx*spread,dy+seed*.47,z+dz*spread','leaf68,tx+dx*spread*lopsided,dy+(slim68?.85:.23)+seed*.22,z+dz*spread')
 sub('aspect59,rad);','aspect59,rad*(slim68?.8:1));')
 sub('box(junction,0xdce0df,x,5.35,dir*13.45,11.5,10.7,3.95)\n for(let floor=0;floor<4;floor++){','''const floors68=side===dir?4:side>0?3:5
 const height68=10.7+(floors68-4)*2.58
 box(junction,side===dir?0xdce0df:0xd7cdbf,x,height68/2,dir*13.45,11.5,height68,3.95)
 box(junction,0xb2c0c9,x,height68,dir*13.45,11.72,.18,4.04)
 for(let floor=0;floor<floors68;floor++){''')
 return s
if __name__=='__main__':
 d=Path(__file__).parent
 (d/'after.html').write_text(apply((d/'before.html').read_text()))
