;(()=>{
 // 경고 빛의 방향과 카드 분위기는 화면에 이미 표시된 결과만 따른다.
 const $=id=>document.getElementById(id),card=document.querySelector('.card.live'),view=$('driveView')
 const names=/^(좌전방|우전방|좌후방|우후방|왼쪽|오른쪽|앞|뒤)/
 function mood(){
  const on=card.dataset.detected==='true',from=on&&card.dataset.held!=='true'&&card.dataset.checking!=='true'&&names.exec($('liveDir').textContent)?.[0]
  if(from){if(view.dataset.from!==from)view.dataset.from=from}else delete view.dataset.from
  const calm=String(on&&/멀어/.test($('state').textContent));if(card.dataset.calm!==calm)card.dataset.calm=calm
 }
 const watch=new MutationObserver(mood)
 watch.observe(card,{attributes:true,attributeFilter:['data-detected','data-held','data-checking']})
 for(const id of ['state','liveDir'])watch.observe($(id),{childList:true,characterData:true,subtree:true})
 mood()
 // 뒤쪽 거울은 도로가 모이는 곳을 가리지 않게 위쪽 단추 사이, 하늘 자리에 놓는다.
 globalThis.mirrorSlot76=()=>{
  const v=view.getBoundingClientRect(),a=$('roadPicker').getBoundingClientRect(),b=$('focusView').getBoundingClientRect()
  if(!v.width||!b.width)return null
  let left=(a.width?a.right:v.left)-v.left+8;const right=b.left-v.left-8
  // 낮고 넓은 화면에서는 도로가 모이는 가운데를 비우고 오른쪽에 붙인다
  if(v.height<380&&v.width>500)left=Math.max(left,v.width/2+24,right-210)
  return right-left>=128?{left,right,top:b.top-v.top,row:b.height}:null
 }
 // 재생 막대가 장면 아래를 덮는 화면에서는 그만큼 시점을 올려 내 차가 가려지지 않게 한다.
 globalThis.sceneLift76=()=>{
  const bar=document.querySelector('.viewer .lvbar'),v=view.getBoundingClientRect(),b=bar?.getBoundingClientRect()
  // 키가 작은 휴대폰에서는 아래 단추와 결과 카드에 내 차가 걸리지 않게 조금 올린다
  if(innerWidth<720&&v.height&&v.height<380)return Math.round((380-v.height)*.6)+10
  if(!b?.width||!v.height||b.top>=v.bottom||b.bottom>v.bottom+4||document.body.classList.contains('focusDrive'))return 0
  return Math.round((v.bottom-b.top)*.62)
 }
 // 어두운 화면을 켜면 장면도 밤이 된다. 도시 조명을 직접 고른 뒤에는 그 선택을 따른다.
 let chosen=false
 const lights=[...document.querySelectorAll('[data-light]')]
 for(const b of lights)b.addEventListener('click',e=>{if(e.isTrusted)chosen=true})
 let last=null
 const follow=()=>{const dark=document.documentElement.dataset.appearance==='dark';if(dark===last)return;const first=last===null;last=dark;if(chosen||first&&!dark)return;lights.find(b=>b.dataset.light===(dark?'night':'day'))?.click()}
 new MutationObserver(follow).observe(document.documentElement,{attributes:true,attributeFilter:['data-appearance']});follow()
})()
