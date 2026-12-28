// 개발판 103: 거리는 언제나 노을이고, 조명을 고르는 단추와 저장된 선택을 읽는 자리가 남아 있지 않은지 본다
import fs from 'node:fs';import assert from 'node:assert/strict'
const h=fs.readFileSync(process.argv[2],'utf8')
assert(!/data-light\b|dataset\.light\b|도시 조명|야간|주간<\/button>/.test(h));assert(h.includes("const light47='dusk'\nconst night47=false,useDusk=true"))
assert(h.includes("night=covered||document.documentElement.dataset.appearance==='dark'"));assert(h.includes('data-weather="rain"'))
const sky=h.slice(h.indexOf('const sky102={'),h.indexOf('const sky102={')+20000000).match(/[{,](\w+):"data:image\/webp/g).slice(0,4).map(q=>q.match(/\w+/)[0]);assert.deepEqual(sky,['dusk_all','dusk_front','rain_all','rain_front'])
console.log('dusk103 ok')
