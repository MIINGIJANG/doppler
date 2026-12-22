from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('function ridgeEvidence(a,t){',(d/'bank.js').read_text()+'\nfunction ridgeEvidence(a,t){')
 sub('const integrated=sweepBank52',"""const match=yelp53(a,s)
 if(match!=null){
  if(match>1.85&&s.previousMatch>1.85&&Math.max(match,s.previousMatch)>2.25)s.yelpUntil=t+.38
  s.previousMatch=match
 }
 const integrated=sweepBank52""")
 sub('const ridge=(frac>.165','const veto53=narrow53(this,t)\n    const ridge=veto53?null:t<this.ridges?.yelpUntil?"fast":(frac>.165')
 sub('const acoustic=runUp?0:Math.max(score,hilo)','const acoustic=runUp||veto53?0:Math.max(score,hilo)')
 return s
if __name__=='__main__':(d/'ready.html').write_text(apply((d/'before.html').read_text()))
