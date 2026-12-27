// 기기가 버거워하면 해상도, 그림자, 번짐 순으로 스스로 낮춘다. 작은 화면도 실제 점 수가 줄도록 비율로 낮춘다.
// 아주 느린 기기도 몇 장 안에 알아채고, 낮춰도 빨라지지 않으면 멈춘다. 절전으로 30번만 그리는 화면이면 원래 화질로 되돌린다
const pace77={level:0,mean:16,n:0,sum:0,last:0,before:0,settled:false}
function shade77(){const w=pace77.level>=2?1024:2048;if(sun.shadow.mapSize.x===w)return;sun.shadow.mapSize.set(w,w/2);sun.shadow.map?.dispose?.();sun.shadow.map=null}
function pace77Tick(live){
 const now=performance.now(),d=now-pace77.last,p=pace77;p.last=now
 if(!live||d>6000||globalThis.fixedQuality77){p.n=p.sum=0;return}
 // 화질을 바꾼 뒤 처음 두 장은 준비하느라 느리므로 세지 않는다
 if(p.settled||++p.n<3)return
 p.sum+=d;const k=p.n-2;p.mean=p.sum/k
 if(k<(p.sum>1800?4:75))return
 const was=p.before;p.n=p.sum=0;p.before=0
 if(was&&p.mean>was*.92){p.settled=true;if(p.mean<45){p.level--;sz='';shade77()}return}
 if(p.mean>29&&p.level<3){p.level++;p.before=p.mean;sz='';shade77()}
}
const scale80=()=>[1,.80,.64,.52][pace77.level]
