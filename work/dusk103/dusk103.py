"""개발판 103 · 노을로 고정: 조명 고르기(주간, 노을, 야간)를 없애고 거리는 언제나 노을이다. 어두운 화면은 메뉴와 카드, 내비게이션 색만 바꾼다."""
import re
def apply(s):
    def R(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
    # 설정 창의 조명 단추
    s,n=re.subn(r'<div class="seg" role="group" aria-label="도시 조명"[^>]*>.*?</div>','',s,count=1,flags=re.S);assert n==1 and 'data-light="' not in s
    # 장면은 언제나 노을. 예전 선택이 어디에 남아 있어도 읽지 않는다
    R("const light47=document.getElementById('driveView').dataset.light||'day'","const light47='dusk'")
    R("const night47=light47==='night',useDusk=light47==='dusk'","const night47=false,useDusk=true")
    # 단추를 듣던 자리
    R(""" const lights=[...document.querySelectorAll('[data-light]')]
 for(const b of lights)b.onclick=()=>{
  document.getElementById('driveView').dataset.light=b.dataset.light
  for(const o of lights)o.setAttribute('aria-pressed',String(o===b))
  globalThis.refreshDrive?.()
 }
""","")
    # 내비게이션 지도는 거리가 아니라 메뉴에 가깝다. 어두운 화면에서는 전처럼 어둡게 그린다
    R("night=covered||$('driveView').dataset.light==='night'","night=covered||document.documentElement.dataset.appearance==='dark'")
    # 준비하는 동안 보이는 바탕도 노을빛으로
    R("background:linear-gradient(180deg,#b9cbe0 0,#dfe6ee 42%,#c9ced4 43%,#b4b9c0 100%)!important","background:linear-gradient(180deg,#5d6a8c 0,#d9a27c 42%,#6b5f63 43%,#4b464e 100%)!important")
    R("[data-appearance=dark] .scene.warm96,[data-appearance=dark] .scene:has(#view3d:not(.road-ready)){background:linear-gradient(180deg,#0d1524 0,#1d2940 42%,#1a2130 43%,#11161f 100%)!important}","")
    return s
