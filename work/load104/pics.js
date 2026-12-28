// 개발판 104: 그림이 오는 동안 거리를 세우고 셰이더를 준비한다. 그림이 있어야 채울 수 있는 것은 fills104에 모아 두었다가 한 번에 채운다.
// decode()로 미리 풀지 않는다. 텍스처로 올릴 때 브라우저가 처음부터 다시 풀기 때문에 기다리기만 하는 일이었다
const open104=async(k,u)=>{const url=u.endsWith('@')?u.slice(0,-1)+await data104.take(k):u;return new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=()=>no(Error('pics104 '+k));i.src=url})}
const fills104=[],pics104={ready:typeof Image!=='function',wait:null};pics104.shown=pics104.ready
pics104.wait=pics104.ready?Promise.resolve():Promise.all(Object.entries(src77).map(async([k,u])=>{const i=await open104(k,u);pics77[k]=i;if(maps77[k]){maps77[k].image=i;maps77[k].needsUpdate=true}})).then(()=>{for(const f of fills104)f();pics104.ready=true})
pics104.wait.catch(()=>{})
// 하늘 빛은 하늘 그림에서 나온다. 셰이더를 준비할 때는 크기만 같은 빈 자리를 쓰고 그리지는 않는다
const sky104=new T.Texture({width:336,height:256});sky104.mapping=T.CubeUVReflectionMapping
