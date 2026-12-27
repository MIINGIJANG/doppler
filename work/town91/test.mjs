// 개발판 91: 광역 시점이 내 차 앞뒤를 함께 담는지(위로 33m, 거의 내 차를 내려다봄), 보행자 수 확인
import fs from 'node:fs';import assert from 'node:assert/strict';
const h=fs.readFileSync(process.argv[2],'utf8');assert(h.includes('for(let i=0;i<86;i++)')&&h.includes('lod=w<-38?1:0'));assert(h.includes(':33+bridgeFrame*4')&&h.includes(':-3.2-bridgeFrame*6'));console.log('town91: wide view, denser street ok');
