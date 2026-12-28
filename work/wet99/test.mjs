// 개발판 99: 젖은 보도는 비 올 때만, 터널 밖에서만 켜진다
import fs from 'node:fs';import assert from 'node:assert/strict';
const h=fs.readFileSync(process.argv[2],'utf8');assert(h.includes(fs.readFileSync(new URL('./wet99.glsl',import.meta.url),'utf8')));
const m=h.match(/wet99\.value=([^\n;]+)/)[1],f=new Function('rain','tun','return '+m);assert.deepEqual([f(true,false),f(true,true),f(false,false)],[1,0,0]);
assert(/p\.uniforms\.wet99=wet99;share77\(p\);p\.uniforms\.lane77/.test(h));console.log('wet99: rain pavement ok');
