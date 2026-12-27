// 개발판 95: 다시보기 막대에 경고 구간을 함께 그린다. 재생 막대에 남은 표시(#marks83)를 시간으로 바꿔 쓴다
;(()=>{const $=id=>document.getElementById(id),seek=$('reviewSeek'),bar=document.querySelector('.replayBar'),marks=$('marks83');if(!seek||!marks)return
 const total=()=>{const m=/\/\s*(\d+):(\d+)/.exec($('runClock').textContent);return m?m[1]*60+ +m[2]:0}
 function paint(){
  const all=total(),end=+seek.max||0;if(!all||!end)return
  const cut=[...marks.children].map(e=>[parseFloat(e.style.left),parseFloat(e.style.left)+parseFloat(e.style.width)].map(v=>Math.min(100,Math.max(0,v*all/end)))).filter(([a,b])=>b>a)
  let at=0;const stops=[];for(const [a,b] of cut){stops.push(`transparent ${at}% ${a}%`,`var(--hot95) ${a}% ${b}%`);at=b}
  stops.push(`transparent ${at}% 100%`);seek.style.setProperty('--marks95',`linear-gradient(90deg,${stops.join(',')})`)
 }
 const sync=()=>seek.style.setProperty('--at95',(seek.value-seek.min)/((seek.max-seek.min)||1)*100+'%')
 seek.addEventListener('input',sync);new MutationObserver(()=>{paint();sync()}).observe(bar,{attributes:true,attributeFilter:['hidden']})
 new MutationObserver(sync).observe($('reviewClock'),{childList:true,characterData:true,subtree:true})
})();
