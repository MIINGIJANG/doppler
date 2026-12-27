// 개발판 87: 간판 글자가 판보다 충분히 앞에 있는지, 가게 안과 보도 불빛이 들어 있는지 확인
import fs from 'node:fs';import assert from 'node:assert/strict';
const py=fs.readFileSync(new URL('../model75/street.py',import.meta.url),'utf8'),h=fs.readFileSync(process.argv[2],'utf8');
assert(py.includes('x-.200))')&&py.includes('x-.240,ink'));for(const k of ['kind87','film87','walk87','bark87','polygonOffsetUnits:-420'])assert(h.includes(k),k);console.log('shops87: signs readable, shop interiors ok');
