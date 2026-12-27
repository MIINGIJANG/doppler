from pathlib import Path
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('function playLive() {','''// Consume every audio hop even if the display skips frames.
function warningGate71(){
  let weak=null,recovery=null,held=false
  return sample=>{
    const {t,score,detected}=sample
    if(!detected){
      weak=recovery=null;held=false
    }else if(!held){
      if(score<.30)weak??=t
      else weak=null
      held=weak!=null&&t-weak>=.35
    }else{
      if(score>=.45)recovery??=t
      else recovery=null
      if(recovery!=null&&t-recovery>=.15){
        weak=recovery=null;held=false
      }
    }
    return held?t-weak:null
  }
}
function playLive() {''')
 sub('let lastChart=-1,visualTime=0,weakSince=null','const gate71=warningGate71()\n  let lastChart=-1,visualTime=0,held71=null')
 i=s.index('function playLive() {')
 j=s.index('results.push(res); fs += hop;',i)
 s=s[:j]+'held71=gate71(res); '+s[j:]
 sub(s[s.index('    if(cur?.detected&&cur.score<.3)'):s.index('    const elapsed=Math.floor',j)],'''    if(cur?.detected&&held71!=null)
      cur={...cur,displayDir:null,dir:null,unresolved:true,rechecking:true,heldSeconds:held71,motion:'unknown'}
''')
 return s
if __name__=='__main__':
 d=Path(__file__).parent
 (d/'after.html').write_text(apply((d/'before.html').read_text()))
