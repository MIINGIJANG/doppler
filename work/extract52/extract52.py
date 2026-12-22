from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('function ridgeEvidence(a,t){',(d/'bank.js').read_text()+'\nfunction ridgeEvidence(a,t){')
 sub('const dt=a.hop/a.sr\n const [fast,still]',"""const dt=a.hop/a.sr
 const integrated=sweepBank52(s,a.P,a.PL,a.bin,dt*2)
 if(integrated){s.bankReason=integrated;s.bankUntil=t+.36}
 const [fast,still]""")
 sub('sweep:weakWail?"slow":null','sweep:weakWail?"slow":t<this.ridges?.bankUntil?this.ridges.bankReason:null')
 return s
if __name__=='__main__':(d/'candidate.html').write_text(apply((d/'before.html').read_text()))
