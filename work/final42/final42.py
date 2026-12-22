from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub("xr = (t) => Math.min(x0 + vrel * t, gap);", """// Match ego speed continuously, ending at the preset gap.
      const distance=Math.min((gap-x0)*.92,vrel*vrel/5)
      const onset=gap-distance
      xr=t=>{
       const line=x0+vrel*t
       if(line<=onset||distance===0)return line
       const u=Math.max(0,1-(line-onset)/(2*distance))
       return gap-distance*u*u
      };""")
 sub('return [side*x,y,.3]',"""// Keep the emergency lane clear, yielding within the outer lane.
      if(side>0&&lane?.dir===1&&mag>1){
        const delta=x-(vm*t+xr(t))
        if(delta<75&&delta>-48){
          const ease=v=>v<=0?0:v>=1?1:v*v*(3-2*v)
          const offset=.46*ease((75-delta)/60)*ease((delta+48)/40)
          return [x,y+Math.sign(y)*offset,.3]
        }
      }
      return [side*x,y,.3]""")
 sub('!trafCars.some(q=>q.pos(0)[1]===y)','!trafCars.some(q=>q.laneCenter===y)')
 sub('trafCars.filter(q=>q.pos(0)[1]===y)','trafCars.filter(q=>q.laneCenter===y)')
 sub('return {pos:position,sign:side};','return {pos:position,sign:side,laneCenter:y};')
 sub('s:c.sign,h:[c.sign,0]', 's:c.sign,h:c.laneCenter!=null&&Math.abs(p[1]-c.laneCenter)>.0001?head(c.pos,t)||[c.sign,0]:[c.sign,0]')
 sub('if(index==null || !out.dir || !(out.dir[index]>=.60))',"""// Hold ambiguous or non-finite sector estimates; no ground truth input.
  const p=out.dir
  if(!Number.isInteger(index)||index<0||index>=8||p?.length!==8||
     !Number.isFinite(p[index])||p[index]<.60||
     p.some((v,i)=>!Number.isFinite(v)||v<0||v>1||(i!==index&&p[index]-v<.23)))""")
 sub("PH.turn.querySelector('.ph-lanes').setAttribute('aria-label',wait?'2차로 신호 대기':'현재 2차로 직진')","if(phK!==state)PH.turn.querySelector('.ph-lanes').setAttribute('aria-label',wait?'2차로 신호 대기':'현재 2차로 직진')")
 sub("PH.ban.setAttribute('aria-hidden',String(!a))","if(PH.ban.getAttribute('aria-hidden')!==String(!a))PH.ban.setAttribute('aria-hidden',String(!a))")
 sub("const d = new Date(); $p('phClock').textContent = String(d.getHours()).padStart(2,'0') + ':' + String(d.getMinutes()).padStart(2, '0');","const d=new Date();put('phClock',String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0'))")
 sub('const rearSet=new Set();function place','const rearSet=rearPool;rearSet.clear();function place')
 sub('const worldCenter=new T.Vector3()', 'const rearPool=new Set();const worldCenter=new T.Vector3()')
 return s
if __name__=='__main__':(d/'ready.html').write_text(apply((d/'before.html').read_text()))
