// 개발판 104: 모델과 그림은 코드 뒤에 차례로 실려 온다. 다 받기를 기다리지 않고, 온 것부터 꺼내 쓴다
globalThis.data104=(()=>{
 const box=new Map(),slot=k=>{let q=box.get(k);if(!q){q={};q.wait=new Promise((ok,no)=>{q.ok=ok;q.no=no});q.wait.catch(()=>{});box.set(k,q);if(over)q.no(Error('data104 '+k))}return q}
 const line=document.querySelector('#load96 s');let over=false,got=0,made=0
 // 준비 막대: 받은 만큼 6할, 셰이더를 준비한 만큼 4할
 const bar=n=>{made=n;return .6*got+.4*made}
 // 끝까지 못 받았으면 마냥 기다리지 않고 알린다(그러면 예전 2D 화면으로 넘어간다)
 document.addEventListener('DOMContentLoaded',()=>{over=true;for(const q of box.values())q.no(Error('data104'))})
 return {bar,take:k=>slot(k).wait,put(k,part){
  const me=document.currentScript,e=me.previousElementSibling;slot(k).ok(e.textContent);e.remove();me.remove()
  got=part;if(line)line.style.transform=`scaleX(${Math.max(.04,bar(made))})`}}
})()
