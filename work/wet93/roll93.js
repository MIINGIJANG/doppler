// 개발판 93: 장면 위에서 조금이라도 내리면 머리말 뒤를 흐리게 깔아, 카드 글자와 겹쳐 보이지 않게 한다
;(()=>{const root=document.documentElement,set=()=>{const on=root.dataset.im&&scrollY>18;if(on)root.dataset.roll='1';else delete root.dataset.roll};addEventListener('scroll',set,{passive:true});set()})();
