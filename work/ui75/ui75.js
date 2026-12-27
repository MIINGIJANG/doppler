;(()=>{
 // 감지 결과를 한 문장으로. 화면에 이미 표시된 판단 결과만 읽고 시뮬레이션 정답은 읽지 않는다.
 const $=id=>document.getElementById(id),card=document.querySelector('.card.live'),say=$('say75'),hud=$('hud75').firstElementChild
 const names=/^(좌전방|우전방|좌후방|우후방|왼쪽|오른쪽|앞|뒤)/
 const set=(e,v)=>{if(e.textContent===v)return false;e.textContent=v;return true}
 function sentence(){
  const d=card.dataset,state=$('state').textContent,dir=names.exec($('liveDir').textContent)?.[0]
  if(d.detected==='true'){
   if(d.checking==='true')return '사이렌을 다시 확인하고 있어요'
   if(d.held!=='true'&&dir)return dir+'에서 사이렌이 들려요'
   return '사이렌이 들려요'
  }
  if(state==='대기 중')return '출발하면 주변 소리를 들어요'
  if(state.startsWith('확인 중'))return '무슨 소리인지 확인하고 있어요'
  if(state==='사이렌 미감지')return '지금은 사이렌이 들리지 않아요'
  return state
 }
 function paint(){
  if(set(say,sentence())){say.classList.remove('swap75');void say.offsetWidth;say.classList.add('swap75')}
  set(hud,/\d+/.exec($('driveSpeed').textContent)?.[0]??'–')
 }
 const watch=new MutationObserver(paint)
 watch.observe(card,{attributes:true,attributeFilter:['data-detected','data-held','data-checking']})
 for(const id of ['state','liveDir','driveSpeed'])watch.observe($(id),{childList:true,characterData:true,subtree:true})
 paint()
 // 판단 상세: 화면에 적힌 값(앞뒤·좌우 %, 신호 점수)을 눈금과 고리로 옮긴다.
 function gauge(){
  for(const [id,far] of [['jFB','뒤'],['jLR','오른쪽']]){
   const text=$(id).textContent,m=/^(앞|뒤|왼쪽|오른쪽) (\d+)%/.exec(text),axis=$(id+'75')
   axis.dataset.on=String(!!m||/^(바로 옆|가운데)/.test(text))
   axis.style.setProperty('--at75',m?(m[1]===far?+m[2]:100-m[2]):50)
   axis.dataset.side=m?(m[1]===far?'far':'near'):''
  }
  $('ring75').style.strokeDashoffset=100-(parseFloat($('sBar').style.width)||0)
 }
 const read=new MutationObserver(gauge)
 for(const id of ['jFB','jLR'])read.observe($(id),{childList:true,characterData:true,subtree:true})
 read.observe($('sBar'),{attributes:true,attributeFilter:['style']})
 gauge()
})()
