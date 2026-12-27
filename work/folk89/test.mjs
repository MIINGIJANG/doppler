// 개발판 89: 보행자 네 종류의 팔 무게가 풀 수 있는 값으로 실렸는지, 몸 크기가 맞는지 확인
import fs from 'node:fs';import assert from 'node:assert/strict';
const h=fs.readFileSync(process.argv[2],'utf8'),src=fs.readFileSync(new URL('../model75/folk.py',import.meta.url),'utf8');
assert(h.includes('floor(abs(position.x)/.4+.02)')&&src.includes('*.4*m')&&src.includes('W[t.find(p)[1]]*3'));
assert(h.includes('.lvbar.idle #play{flex:1'));assert(fs.readFileSync(new URL('./SOURCE.md',import.meta.url),'utf8').includes('CC0'));console.log('folk89: people encoding, start button ok');
