from pathlib import Path
d=Path(__file__).parent
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('</head>','<style>'+ (d/'nav.css').read_text()+'</style></head>')
 sub('const hz = h * 0.15, cx = w * 0.5, D0 = h<340?29:22, k0 = Math.min(w*.53/21,h*.018)', '''const hz=Math.max(76,Math.min(112,h*.26)),cx=w*.5,D0=h<340?32:28,k0=Math.min(w*.65/21,h*.022)''')
 sub('h<340?.675:h<450?.69:.705','h<340?.67:h<450?.69:.705')
 sub('y-.115,y+.115','y-.09,y+.09')
 sub('const lane=5.25-s*5','''for(let j=0;j<6;j++){
          const c=5.25+s*(16+j*8)
          for(const k of [-3.5,3.5])quad(XI+k-.08,XI+k+.08,c-1.85,c+1.85,night?'#788ba6':'#c3cfdf')
        }
        const lane=5.25+s*5''')
 sub('XI+s*10.76-.15,XI+s*10.76+.15','XI+s*10.76-.22,XI+s*10.76+.22')
 sub('quad(mx,to,-1.68,1.68,night?',"""quad(mx,to,-1.72,1.72,'rgba(16,66,153,.22)')
    quad(mx,to,-1.57,1.57,night?""")
 sub('quad(mx,to,-1.51,1.51','quad(mx,to,-1.41,1.41')
 sub('quad(mx,to,-1.27,1.27,ink)',"""quad(mx,to,-1.19,1.19,ink)
    for(const side of [-1,1])quad(mx,to,side*1.08-.055,side*1.08+.055,'rgba(204,241,255,.48)')""")
 sub('const next=atLight?',"""const slowing=atLight&&!wait&&speed>0&&frame.remaining<50
    const next=slowing?'교차로 · 정차 예정':atLight?""")
 sub("const state=wait?'wait':beneath?", "const state=wait?'wait':slowing?'slowing':beneath?")
 sub('if(phK!==state)PH.turn.querySelector', 'PH.turn.querySelector')
 a=s.index("    PH.turn.querySelector('.ph-lanes').setAttribute")
 b=s.index('\n',a)
 line=s[a:b]
 s=s[:a]+s[b:]
 sub('phK=state;PH.turn.className',line.strip()+'\n      phK=state;PH.turn.className')
 sub('rx-(G.over?6:0)):meters','rx-(G.over?6:0)):slowing?Math.max(1,Math.ceil(frame.remaining)):meters')
 sub("put('phSpd',String(Math.round(speed)))","""put('phSpd',String(Math.round(speed)))
    $p('phSpd').parentElement.classList.toggle('stopped',!!wait)""")
 sub("PH.ban.classList.toggle('on',!!a)", """PH.ban.classList.toggle('on',!!a)
    const sector=a&&!r.limited?r.displayDir:null
    const icon=PH.ban.querySelector('.ph-appi')
    const mode=sector==null?'hold':String(sector)
    if(icon.dataset.sector!==mode){
      icon.dataset.sector=mode
      if(sector!=null)icon.style.setProperty('--turn',(-45*sector)+'deg')
    }""")
 a=s.index('    // where the system thinks the siren is, around my arrow')
 b=s.index('  // the card at the top',a)
 s=s[:a]+(d/'pin.js').read_text()+s[b:]
 return s
if __name__=='__main__':(d/'ready.html').write_text(apply((d/'before.html').read_text()))
