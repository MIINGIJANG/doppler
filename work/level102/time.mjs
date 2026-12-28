// 단계마다 한 장을 그리는 데 걸리는 시간을 잰다. 소프트웨어 그리기라 휴대폰의 실제 속도가 아니라 LEVEL 0과의 비율만 본다.
//   node work/level102/time.mjs [--levels "0 9"] [--weather rain 같은 장면 설정]
import {openPage,shoot} from '../../screenshot.mjs'
const a=process.argv.slice(2),o={};for(let i=0;i<a.length;i+=2)o[a[i].slice(2)]=a[i+1]
const page=await openPage({scale:1,init:'globalThis.HOLD102=true'})
try{await shoot(page,{level:0,...o,at:Number(o.at??6)});let base
 for(const n of (o.levels||'0 1 2 3 4 5 6 7 8 9').split(' ').map(Number)){const ms=await page.run(n=>{LEVEL=n;const g=level102.tool.renderer.getContext(),t=[],px=new Uint8Array(4);for(let i=0;i<4;i++){const s=performance.now();refreshDrive();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px);if(i)t.push(performance.now()-s)}return t.sort((a,b)=>a-b)[1]},n);base??=ms;console.log(`LEVEL ${n}  ${ms.toFixed(0)}ms  LEVEL 0의 ${(ms/base).toFixed(2)}배`)}
}finally{await page.close()}
