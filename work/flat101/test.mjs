// 개발판 101: 가로 화면의 거울 자리가 두 단추 사이에 들어가고 다른 화면은 그대로다
import fs from 'node:fs';import assert from 'node:assert/strict';
const d=f=>fs.readFileSync(new URL(f,import.meta.url),'utf8').trim(),src=d('./flat101.js'),h=fs.readFileSync(process.argv[2],'utf8');assert(h.includes(src)&&h.includes(d('./flat101.css')));assert(h.indexOf(src)>h.indexOf('globalThis.mirrorSlot76=()=>{\n  const v=view'));
const at=(im,focus=522)=>{const g={mirrorSlot76:()=>'old'},B={driveView:{left:0,width:844,top:0},roadPicker:{width:138,right:149},focusView:{width:40,left:focus,top:52,height:38}};new Function('globalThis','document',src)(g,{documentElement:{dataset:{im}},getElementById:k=>({getBoundingClientRect:()=>B[k]})});return g.mirrorSlot76()};
assert.equal(at('phone'),'old');assert.deepEqual(at('flat'),{left:157,right:514,top:52,row:38});assert.equal(at('flat',250),null);console.log('flat101: landscape mirror slot ok');
