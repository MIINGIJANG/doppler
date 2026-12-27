from pathlib import Path
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('lag64:v0<.5?.38+rank*.94:0','lag64:v0<.5?.32+(q.c?.bus?.31:q.s<0?.16:q.y<0?.09:0)+rank*1.12:0')
 sub('const clearance=q.s*(ahead.x-q.x)-gap','''// Open a rolling gap progressively as the leader clears the stop line.
      const advance=Math.max(0,ahead.s*(ahead.x+e.d-ahead.offset))
      const reserve=Math.min(22,(ahead.c?.cruise??16)*(q.c?.bus?1.3:1.05))
      const rolling=reserve*(-Math.expm1(-advance/(reserve*2.8)))
      const clearance=q.s*(ahead.x-q.x)-gap-rolling''')
 sub('const wave=i===1||i===2?(i===1?1:-1)*12*Math.sin(idleS/9):0','''const phase=i*2.17,period=6+i*.73
      const wave=(i===1||i===2?9:5)*(Math.sin(phase+idleS/period)-Math.sin(phase))''')
 return s
if __name__=='__main__':
 d=Path(__file__).parent
 (d/'after.html').write_text(apply((d/'before.html').read_text()))
