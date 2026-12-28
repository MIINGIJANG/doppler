// 개발판 100: 화면이 낮은 휴대폰에서는 장면을 조금 더 올려 내 차 뒤의 방향 화살표 자리를 남긴다
{const lift=globalThis.sceneLift76
 globalThis.sceneLift76=()=>{const y=lift?.()??0;return document.documentElement.dataset.im==='phone'&&innerHeight<=760&&!document.body.classList.contains('focusDrive')?Math.round(y*1.2):y}}
