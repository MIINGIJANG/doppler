from pathlib import Path
d=Path(__file__).parent
def apply(s):
 a=s.index('// Dechirp the microphones separately.')
 b=s.index('// Veto concentrated',a)
 s=s[:a]+(d/'bank.js').read_text()+s[b:]
 line='  s.previousMatch=match'
 assert s.count(line)==1
 return s.replace(line,"""  // Secondary path needs consecutive, phase-aligned sweeps and local contrast.
  if(s.extra>.78&&s.lastExtra>.78&&Math.max(match,s.previousMatch)>1.4)s.yelpUntil=t+.38
  s.lastExtra=s.extra
"""+line)
if __name__=='__main__':(d/'ready.html').write_text(apply((d/'before.html').read_text()))
