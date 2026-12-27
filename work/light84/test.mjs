// 개발판 84: 되돌린 밝기가 색 보정을 거치면 원래 값으로 돌아오는지, 그늘을 못 쓰는 기기에서 예전 길로 그리는지 확인
import fs from 'node:fs';import assert from 'node:assert/strict';
const h=fs.readFileSync(process.argv[2],'utf8');
const undo=y=>{const a=2.51-2.43*y,b=.03-.59*y;return (-b+Math.sqrt(b*b+.56*a*y))/(2*a)/.86},film=c=>{c*=.86;return c*(2.51*c+.03)/(c*(2.43*c+.59)+.14)};
for(const y of [.02,.1,.3,.5,.7,.9])assert(Math.abs(film(undo(y))-y)<1e-6,'undo '+y);
for(const k of ['const post84=','undo84(pow(fogColor','if(post84)post84(scene,cam','else{r.render(scene,cam);solid77()}',"rich=!small&&pace77.level<2"])assert(h.includes(k),k);
console.log('light84: tone round trip and fallback ok');
