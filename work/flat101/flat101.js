// 개발판 101: 가로 화면의 뒤쪽 거울은 상황 단추와 크게 보기 단추 사이에 놓는다
{const slot=globalThis.mirrorSlot76
 globalThis.mirrorSlot76=()=>{
  if(document.documentElement.dataset.im!=='flat')return slot()
  const v=document.getElementById('driveView').getBoundingClientRect(),a=document.getElementById('roadPicker').getBoundingClientRect(),b=document.getElementById('focusView').getBoundingClientRect()
  if(!v.width||!b.width)return slot()
  const left=(a.width?a.right:v.left)-v.left+8,right=b.left-v.left-8;return right-left>=128?{left,right,top:b.top-v.top,row:b.height}:null}}
