// 개발판 86: 휠 안쪽 면이 바깥(-x)을 보는지, 노면 무늬가 교차로에서는 꺼지는지 확인
import fs from 'node:fs';import assert from 'node:assert/strict';import zlib from 'node:zlib';
const u=n=>new URL('../model75/'+n,import.meta.url),kit=JSON.parse(fs.readFileSync(u('kit.json'),'utf8')).models;
for(const n of ['wheel','wheel_far','wheel_hd'])assert(kit[n].parts.wheel.lo[0]<-.09,n+' 안쪽 면');
const h=fs.readFileSync(process.argv[2],'utf8'),glsl=fs.readFileSync(new URL('./road86.glsl',import.meta.url),'utf8');
assert(glsl.includes('if(open86>.5&&v<6.)'));assert(h.includes('노면 화살표, 급제동 자국'));assert.equal((glsl.match(/{/g)||[]).length,(glsl.match(/}/g)||[]).length);
console.log('scene86: wheels closed, road marks ok');
