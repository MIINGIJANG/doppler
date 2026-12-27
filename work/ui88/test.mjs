// 개발판 88: 가로 화면 경고 카드가 화면 높이 안에 묶이는지, 새 잎 그림이 들어 있는지 확인
import fs from 'node:fs';import assert from 'node:assert/strict';
const h=fs.readFileSync(process.argv[2],'utf8'),img=fs.readFileSync(new URL('./maps/needle88.webp',import.meta.url)).toString('base64');
assert(h.includes('.card.live{height:calc(100svh - 62px)!important;min-height:0!important'));assert(h.includes(img.slice(0,400)));console.log('ui88: landscape card fits, cedar leaves ok');
