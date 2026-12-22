from pathlib import Path
def apply(s):
 a='if(slow>2.55&&slow>plateau+1.2&&s.tip>=535&&s.tip<=1690){'
 b='Math.abs(b.initial-a0.f)<540*(b.start-a0.end)+40'
 assert s.count(a)==s.count(b)==1
 return s.replace(a,'''// Extend a confirmed slope through a short fade only near its predicted bin.
  const lastSweep=s.leg
  const follows=lastSweep&&lastSweep.n>=2&&t-lastSweep.end<.1&&
    lastSweep.v*s.velocity>0&&Math.abs(s.tip-lastSweep.f-lastSweep.v*(t-lastSweep.end))<2*a.bin/4
  if((slow>2.55||(follows&&slow>2.2))&&slow>plateau+1.2&&s.tip>=535&&s.tip<=1690){''').replace(b,'''// At a reversal the two fitted tips may lie on opposite ends of the FFT window.
      Math.abs(b.initial-a0.f)<540*(b.start-a0.end)+40+
       (a0.n>=6&&b.n>=5&&Math.min(a0.peak,b.peak)>4.5?Math.min(45,540*a.NL/a.sr):0)''')
if __name__=='__main__':Path('ready.html').write_text(apply(Path('before.html').read_text()))
