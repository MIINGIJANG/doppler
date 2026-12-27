from pathlib import Path
def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('<span id="detailMode59"></span>','<div><span id="detailMode59"></span><small id="detailTime72"></small></div>')
 sub('#detailHint59{display:flex;', '''#detailHint59{position:sticky;top:0;z-index:5;background:var(--card);border-bottom:1px solid var(--line);display:flex;''')
 sub('#detailHint59 button,#cancel59{','''#detailHint59>div{min-width:0}
#detailMode59{font-weight:700;color:var(--ink)}
#detailTime72:not(:empty){display:block;font-size:12px;font-variant-numeric:tabular-nums;margin-top:3px}
#detailHint59 button,#cancel59,#detailOpen{min-height:44px}
#detailHint59 button{flex-shrink:0;min-width:84px}
#detailHint59[data-alert="true"] #detailTime72{color:var(--red);font-weight:650}
#detailHint59 button,#cancel59{''')
 sub("    const playing=!!liveRun", """    const playing=!!liveRun
    const status72=document.querySelector('.card.live').dataset
    const alert72=status72.detected==='true'
    const clock72=playing||livePaused?$('runClock').textContent:''
    const info72=[clock72,alert72?(status72.checking==='true'?'경고 유지 · 재확인':status72.held==='true'?'방향 보류':'사이렌 감지'):''].filter(Boolean).join(' · ')
    if($('detailTime72').textContent!==info72)$('detailTime72').textContent=info72
    if($('detailHint59').dataset.alert!==String(alert72))$('detailHint59').dataset.alert=String(alert72)""")
 sub("document.querySelector('.live').dataset.held=String(!!r?.limited)","""document.querySelector('.live').dataset.held=String(!!(r?.limited||r?.unresolved))
  document.querySelector('.live').dataset.checking=String(!!r?.rechecking)""")
 sub("const note=data.held==='true'?", "const note=data.checking==='true'?'재확인 중':data.held==='true'?")
 sub(' const watch=new MutationObserver(setText)',''' const watch=new MutationObserver(setText)
 watch.observe(document.querySelector('.card.live'),{attributes:true,attributeFilter:['data-checking','data-held','data-detected']})''')
 return s
if __name__=='__main__':
 d=Path(__file__).parent
 (d/'after.html').write_text(apply((d/'before.html').read_text()))
