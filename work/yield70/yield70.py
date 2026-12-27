from pathlib import Path
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('    const sway=bus?.38:.67','''    const sway=bus?.38:.67
    // Same track for replay, tyre audio and the rendered vehicle.
    const closing70=Math.max(0,ve-mag)
    const approach70=33+closing70*(2.8+.16*id)
    const release70=21+closing70*2.65
    const lateral70=lane?.y===0?.54:.32
    const ease70=v=>v<=0?0:v>=1?1:v*v*v*(10+v*(6*v-15))''')
 sub(s[s.index('        if(delta<75&&delta>-48)'):s.index('      }\n      return [side*x',s.index('        if(delta<75&&delta>-48)'))],'''        if(delta<18+approach70&&delta>-12-release70){
          const offset=lateral70*ease70((18+approach70-delta)/approach70)*ease70((delta+12+release70)/release70)
          return [x,y+Math.sign(y-lane.y)*offset,.3]
        }
''')
 sub('return {...q,x:q.offset+q.s*meters-e.d,brake64:', '''const center=q.c?.laneCenter??q.y
    const u70=Math.min(1,Math.max(0,(e.time-.45)/3.2))
    const blend70=u70**3*(10+u70*(6*u70-15))
    const y=q.y+(center-q.y)*blend70
    const lateral=(center-q.y)*30*u70*u70*(1-u70)**2/3.2
    const h=Math.abs(center-q.y)<1e-6?q.h:[q.s,lateral/Math.max(1,q.v0+(v-q.v0)*a*a*(3-2*a))]
    return {...q,y,h,x:q.offset+q.s*meters-e.d,brake64:''')
 sub("i===1||i===2?9:5","i===1||i===2?6.5:5")
 return s
if __name__=='__main__':
 d=Path(__file__).parent
 (d/'after.html').write_text(apply((d/'before.html').read_text()))
