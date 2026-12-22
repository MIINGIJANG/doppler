from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('(.023*haunch*shoulder-.008*(1-haunch)-.032*belt)','(.032*haunch*shoulder-.014*(1-haunch)-.041*belt)')
 sub('Y-=aft*(fast?.138:.082)+nose*.05','''Y-=aft*(fast?.143:.084)+nose*.065
 if(fast){
   const roof=smooth(.93,1.33,y)
   Y-=roof*(.027+.034*smooth(.15,1.55,z))
   X*=1-.018*roof
   Z+=.045*roof*(1-smooth(.75,1.7,z))
 }''')
 sub('nose*(.092-.244*u*u)','nose*(.115-.278*u*u)')
 sub('-.185*u*u-.082','-.206*u*u-.082')
 sub('roughness:.18,metalness:.32,clearcoat:.83','roughness:.255,metalness:.22,clearcoat:.58')
 sub('5.89+.88*Math.pow(2*u-1,2)+1.75','6.04+.75*Math.pow(2*u-1,2)+1.54')
 sub('7.18+3.66*corner,12.46-1.05*corner','7.02+3.81*corner,12.29-1.22*corner')
 sub('function dopplerWheelGeometry(){','function dopplerWheelGeometry(far=false){')
 sub('const steps=52;', 'const steps=far?14:52;')
 sub('const w=.37-.17*t+.033*Math.sin(t*Math.PI)','const w=.49-.16*t+.04*Math.sin(t*Math.PI)')
 sub('blade(a,0,0xd1d8dd)\n  blade(a,.56,0x56636e)','if(!far)blade(a,0,i===0?0xdfe5e9:0xa6b2be)')
 sub('const wheelGeo=dopplerWheelGeometry();','const wheelGeo=dopplerWheelGeometry(),farWheel45=dopplerWheelGeometry(true);')
 sub('shade(p,3.86,size*1.33);shade(p,2.79,size*1.19)','shade(p,3.64,size*1.32);shade(p,2.88,size*1.23)')
 sub('new T.PlaneGeometry(.64,1.06)','new T.PlaneGeometry(.66,1.17)')
 sub('tirePads(ego)\nconst tailBlade','''tirePads(ego);tirePads(amb)
amb.scale.set(1.025,1.045,.982)
const tailBlade''')
 sub('braking?5:1.38','braking?4.4:1.14')
 sub('brakingGlow.material.opacity=.45','brakingGlow.material.opacity=.34')
 sub('new T.PlaneGeometry(3.2,2.6)','new T.PlaneGeometry(3.86,2.1)')
 sub('const rearPool=new Set();',(d/'lod.js').read_text()+'\nconst rearPool=new Set();')
 sub('tirePads(obj)\n}',"""tirePads(obj)
 if(key%4===2)obj.scale.set(.963,1.012,.899)
 else if(key%4===3)obj.scale.set(.994,.966,1.035)
}""")
 sub('place(obj,x,q.y,q.h)','place(obj,x,q.y,q.h)\nvehicleLOD45(obj,Math.abs(x))')
 return s
if __name__=='__main__':(d/'ready.html').write_text(apply((d/'before.html').read_text()))
