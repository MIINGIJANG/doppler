// 그림 시계(개발판 102): 게임 그림에 쓰는 시간은 모두 여기서 1/60초 한 칸씩만 흐른다.
// 평소에는 실제 시간을 칸 단위로 따라가고, hold가 켜지면(사진 도구) step()을 부를 때만 흐른다.
const clock102=globalThis.clock102=(()=>{
 const queue=new Map();let id=0,asked=0,base=null,last=-1e9
 const c={rate:60,tick:0,hold:!!globalThis.HOLD102,quiet:false}
 // x칸 뒤처졌을 때 몇 칸 나아갈지. 바로 앞에서 나아간 만큼을 되도록 이어서, 화면 주기가 조금 흔들려도 멈칫하거나 건너뛰지 않는다
 c.follow=()=>{let same=1;return x=>{const n=Math.abs(x-same)<.75?same:Math.max(0,Math.round(x));same=Math.max(1,n);return n}}
 const lead=c.follow()
 const real=()=>{const t=performance.now();base??=t;last=t;return (t-base)*c.rate/1000}
 const run=()=>{for(const n of [...queue.keys()]){const f=queue.get(n);if(queue.delete(n))f(c.now())}}
 const turn=()=>{asked=0;const go=lead(real()-c.tick);if(go>0){c.tick+=go;run()}if(queue.size&&!asked)asked=requestAnimationFrame(turn)}
 // 지금 시각(밀리초). 한동안 아무것도 움직이지 않았으면 그사이 흐른 시간을 먼저 따라잡는다
 c.now=()=>{if(!c.hold&&performance.now()-last>100)c.tick=Math.max(c.tick,Math.floor(real()));return c.tick*1000/c.rate}
 c.next=f=>{queue.set(++id,f);if(!c.hold&&!asked)asked=requestAnimationFrame(turn);return id}
 c.cancel=n=>{queue.delete(n)}
 c.step=(n=1)=>{while(n-->0){c.tick++;run()}}
 c.waiting=()=>queue.size
 // 씨앗이 같으면 늘 같은 순서로 나오는 무작위 값. 단계 그림은 Math.random 대신 이것만 쓴다
 c.random=seed=>{let a=seed>>>0;return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
 return c
})()
