// 개발판 93: 비칠 거리 그림을 구울 때 그림자 지도를 먼저 만드는지(없으면 벽이 통째로 빠진다), 비 온 낮 반사, 머리말 확인
import fs from 'node:fs';import assert from 'node:assert/strict';
const h=fs.readFileSync(process.argv[2],'utf8');assert(h.includes('if(!sun.shadow.map)r.shadowMap.needsUpdate=true'));assert(h.includes('if(night76<.5&&tun76<.5&&wet77>.02)'));assert(h.includes("root.dataset.roll='1'")&&h.includes('[data-roll]:not([data-past]) .top{background'));console.log('wet93: reflections, wet road, header ok');
