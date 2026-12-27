// 개발판 90: 크게 보기 막대가 장면 위에 뜨고 시점이 함께 올라가는지, 해질녘 노면 반사가 줄었는지 확인
import fs from 'node:fs';import assert from 'node:assert/strict';
const h=fs.readFileSync(process.argv[2],'utf8');assert(h.includes('.focusDrive #driveView:not([hidden]){position:absolute;inset:0'));assert(h.includes("classList.contains('focusDrive')?34:0"));assert(h.includes('duskRoad.envMapIntensity=useDusk?.55:1'));console.log('dusk90: focus overlay, dusk road ok');
