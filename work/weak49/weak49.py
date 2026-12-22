from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('if(sum>moving)moving=sum','''if(sum>moving){
      moving=sum
      if(n===8){s.tip=(i+lo+offs[n-1])*bin;s.velocity=factor*rate}
    }''')
 sub("if(long>=6)reason='slow'", """if(long>=6)reason='slow'
  // Faint wail: require two connected sweeps with opposite slopes.
  // The extended FFT windows overlap, so measure elapsed span as well as count.
  if(slow>2.55&&slow>plateau+1.2&&s.tip>=535&&s.tip<=1690){
   const v=s.velocity,f=s.tip,prev=s.leg
   if(prev&&t-prev.end<.19&&v*prev.v>0&&Math.abs(f-prev.f-v*(t-prev.end))<42){
    prev.end=t;prev.f=f;prev.n++;prev.peak=Math.max(prev.peak,slow)
   }else{
    if(prev&&prev.n>=3&&prev.end-prev.start>=.12&&Math.abs(prev.f-prev.initial)>=54)s.lastLeg=prev
    s.leg={start:t,end:t,initial:f,f,v,n:1,peak:slow}
   }
   const a0=s.lastLeg,b=s.leg
   if(a0&&a0.v*b.v<0&&b.start-a0.end<.48&&t-a0.start<1.8&&
      Math.abs(b.initial-a0.f)<540*(b.start-a0.end)+40&&
      b.n>=4&&t-b.start>=.13&&Math.abs(b.f-b.initial)>=60&&
      a0.n+b.n>=8&&Math.max(a0.peak,b.peak)>=4.6&&long>=4){
     s.reversalUntil=t+.5
     reason='slow'
   }
  }""")
 sub('const ridge=frac>.165&&ton.length>=20?sweep:null',"""const weakWail=t<this.ridges?.reversalUntil&&ton.length>=3
    const ridge=(frac>.165&&ton.length>=20)?sweep:weakWail?"slow":null""")
 return s
if __name__=='__main__':(d/'ready.html').write_text(apply((d/'before.html').read_text()))
