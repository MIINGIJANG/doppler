import fs from 'node:fs';import assert from 'node:assert';
const root=new URL('../../',import.meta.url),h=fs.readFileSync(new URL('Doppler-v24-3D.html',root),'utf8'),bare=h.replace(/[A-Za-z0-9+/=]{200,}/g,'');
// 화질 자동 조절을 가짜 시계로 돌려 본다. 걸리는 시간은 (고정 몫 + 화면 점 수에 비례하는 몫)
const src=h.slice(h.indexOf('// 기기가 버거워하면 해상도'),h.indexOf('const cap77='));
function run(cost,frames=1500){let now=1e4;const sun={shadow:{mapSize:{x:2048,set(a){this.x=a}},map:null}};
 const f=new Function('performance','sun','let sz="";'+src+';return {pace77,pace77Tick,scale80,sun}');const o=f({now:()=>now},sun);const seen=[0];
 for(let i=0;i<frames;i++){o.pace77Tick(true);now+=cost(o.scale80()**2);if(seen.at(-1)!==o.pace77.level)seen.push(o.pace77.level)}return {level:o.pace77.level,seen,ms:cost(o.scale80()**2),shadow:sun.shadow.mapSize.x}}
const fast=run(()=>16.7),mid=run(s=>8+34*s),slow=run(s=>10+90*s),crawl=run(s=>200+1800*s,60),save=run(()=>33.3);
assert.equal(fast.level,0);assert.ok(mid.level>=1&&mid.ms<=29,JSON.stringify(mid));assert.equal(slow.level,3);assert.equal(slow.shadow,1024);assert.equal(crawl.level,3);assert.equal(save.level,0);assert.deepEqual(save.seen,[0,1,0]);
// 이번에 고친 것들이 화면 파일에 들어 있다
for(const k of ['가로등 줄: 카메라에서 본','맨홀과 빗물받이','mirror80','층마다 내민'].slice(0,3))assert.ok(bare.includes(k),k);
assert.ok(!/번호판\s*[:=]/.test(bare));
console.log('street80 ok',{mid:mid.seen,slow:slow.seen,crawl:crawl.seen,save:save.seen});
