// node work/level102/sky/bake.mjs <저장할 폴더> [배율] [하늘 이름…]   구름 그림을 png로 굽는다. pack.py가 webp로 줄여 이 폴더에 넣고, 게임에는 level102.py가 담는다
import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url';import {openPage} from '../../../screenshot.mjs'
const here=path.dirname(fileURLToPath(import.meta.url)),[out='.',size='1',...only]=process.argv.slice(2),k=Number(size)
const unit=(x,y,z)=>{const l=Math.hypot(x,y,z);return [x/l,y/l,z/l]}
export const SKIES={
 dusk:{sun:unit(-15,21,-58),lamp:unit(-40,14,-30),sunInk:[2.4,1.25,.55],zen:[.10,.17,.42],hor:[.92,.56,.34],amb:[.24,.22,.34],under:[.42,.18,.12],set:[.78,5,1.3,3.8],set2:[.45,.8,1.5,3.6],set3:[15,0,0,0]},
 // 비 오는 노을: 해는 두꺼운 구름 뒤에 있고, 지평선 가까이만 붉게 물든다
 rain:{sun:unit(-15,21,-58),lamp:unit(-15,21,-58),sunInk:[.66,.38,.23],zen:[.17,.18,.25],hor:[.70,.45,.33],amb:[.20,.19,.25],under:[.17,.09,.07],set:[.60,2.4,.75,1.4],set2:[.72,0,.2,4],set3:[9,1,0,0]}}
const page=await openPage({file:path.join(here,'clouds.html'),width:800,height:600,scale:1});await page.until(()=>!!globalThis.ready,20000,'열기');await page.run(()=>ready())
for(const [name,s] of Object.entries(SKIES)){if(only.length&&!only.includes(name))continue
 for(const [part,w,h,box] of [['front',2048,768,[-56,112,0,42]],['all',2048,512,[-237.6,360,0,72]]]){
  const W=Math.round(w*k),H=Math.round(h*k);await page.run(o=>start(o),{w:W,h:H,u:{box,...s}});for(let y=0;y<H;y+=16)await page.run((y,h)=>band(y,h),y,16)
  fs.writeFileSync(path.join(out,`${name}-${part}.png`),Buffer.from((await page.run(()=>take())).split(',')[1],'base64'));console.log(name,part)}}
if(page.errors.length)console.log(page.errors.join('\n').slice(0,2000));await page.close()
