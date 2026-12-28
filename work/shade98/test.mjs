// 개발판 98: 잎 그늘이 나무 폭의 절반을 넘고, 밤에는 보도 밝기를 건드리지 않는지
import fs from 'node:fs';import assert from 'node:assert/strict';
const h=fs.readFileSync(process.argv[2],'utf8'),m=h.match(/scale:cone\?\[([\d.]+)\*grow,([\d.]+)\*grow/);assert(+m[1]>=2&&+m[1]<=2.6&&+m[2]>=4);
const k=[...h.matchAll(/reflectedLight\.(direct|indirect)Diffuse\*=1\.([+-]\.\d+)\*\(1\.-night75\);/g)];assert.equal(k.length,2);assert(eval('1'+k[0][2])>1&&eval('1'+k[1][2])<1);console.log('shade98: pavement shade ok');
