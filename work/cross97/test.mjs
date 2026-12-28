// 개발판 97: 교차로 바닥이 거리와 같은 재질이고, 민무늬 상자와 원판이 남아 있지 않은지
import fs from 'node:fs';import assert from 'node:assert/strict';
const h=fs.readFileSync(process.argv[2],'utf8'),d=f=>fs.readFileSync(new URL(f,import.meta.url),'utf8');
assert(h.includes(d('./cross97.js')));assert(h.includes(d('./wall97.glsl')));assert(!/box\(junction,0x(9d9a93|a09a8f|e1c482|899599)/.test(h));assert(!h.includes('0x9ca398'));
assert.equal(h.split(' pave97(corner').length-1,2);assert.equal(h.split('tactile97(corner').length-1,2);
// 보도블록 무늬는 크기와 상관없이 7.52m, 8m마다 한 번 되풀이한다
class A{constructor(a,n){this.a=a;this.n=n;this.count=a.length/n}getX(i){return this.a[i*this.n]}getY(i){return this.a[i*this.n+1]}getZ(i){return this.a[i*this.n+2]}setXY(i,x,y){this.a[i*2]=x;this.a[i*2+1]=y}}
const src=d('./cross97.js'),body=src.slice(src.indexOf('function pave97'),src.indexOf('const walk97')),uv=[];
const cube={clone:()=>({attributes:{position:new A([-.5,.5,-.5,.5,.5,.5],3),normal:new A([0,1,0,0,1,0],3),uv:new A(uv,2)}})};const v=()=>({set(){}});
new Function('cube','T','walk97','junction',body+';pave97(0,0,0,75.2,1,16)')(cube,{Mesh:class{constructor(){this.position=v();this.scale=v()}}},{},{add(){}});
assert(Math.abs(uv[2]-uv[0]-10)<1e-9&&Math.abs(uv[3]-uv[1]-2)<1e-9);console.log('cross97: corner paving, tactile strips, back row walls ok');
