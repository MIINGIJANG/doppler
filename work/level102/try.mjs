// (터널 안에서는 하늘과 거리가 보이지 않아 6, 7단계가 거의 그대로다)
// 아홉 단계를 실제 브라우저에서 시험한다: 하나씩 올릴 때마다 그림이 달라지는지, 내려오면 올라갈 때와 똑같은 그림으로 돌아오는지 본다.
//   node work/level102/try.mjs [사진을 둘 폴더] [--weather rain 같은 screenshot.mjs의 장면 설정]
import fs from 'node:fs';import path from 'node:path';import assert from 'node:assert/strict';import {openPage,shoot} from '../../screenshot.mjs';import {differ} from './compare.mjs'
const a=process.argv.slice(2),dir=a[0]&&!a[0].startsWith('--')?a.shift():null,o={};for(let i=0;i<a.length;i+=2)o[a[i].slice(2)]=a[i+1]
const page=await openPage({scale:1,init:'globalThis.HOLD102=true',...o})
try{
 const {png:first}=await shoot(page,{level:0,...o});const up=[first]
 const key=async n=>{await page.run(n=>{document.body.dispatchEvent(new KeyboardEvent('keydown',{code:'Digit'+n,key:String(n),bubbles:true,cancelable:true}))},n);assert.equal(await page.run(()=>LEVEL),n);return page.picture()}
 for(let n=1;n<=9;n++){up[n]=await key(n);if(dir)fs.writeFileSync(path.join(dir,`try-${n}.png`),up[n]);const d=differ(up[n-1],up[n]);console.log(`LEVEL ${n}에서 달라진 화소`,d.n);if(o.env!=='tunnel')assert(d.n>3000,'LEVEL '+n)}
 for(const n of [6,3,9,1,0]){const d=differ(up[n],await key(n));console.log(`LEVEL ${n}(으)로 돌아왔을 때 다른 화소`,d.n);assert.equal(d.n,0,'되돌리기 '+n)}
 const bad=page.errors.filter(e=>!/ERR_|Failed to load/.test(e));assert.deepEqual(bad,[])
 console.log('level102 try ok')
}finally{await page.close()}
