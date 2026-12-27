// 개발판 90: 크게 보기에서도 재생 막대가 덮은 만큼 시점을 올린다
;(()=>{const lift=globalThis.sceneLift76;if(!lift)return
 globalThis.sceneLift76=()=>{
  if(!document.body.classList.contains('focusDrive'))return lift()
  const v=document.getElementById('driveView').getBoundingClientRect(),b=[...document.querySelectorAll('.viewer .lvbar,.viewer .replayBar')].find(e=>e.offsetHeight)?.getBoundingClientRect()
  return b&&v.height&&b.top<v.bottom?Math.round((v.bottom-b.top)*.62)+34:0
 }})();
