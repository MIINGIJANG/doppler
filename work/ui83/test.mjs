// 개발판 83: 유리판 배치가 화면에 표시된 값만 읽는지, 지켜야 할 표기가 남아 있는지 확인
import fs from 'node:fs';import assert from 'node:assert/strict';
const h=fs.readFileSync(process.argv[2],'utf8'),js=fs.readFileSync(new URL('./ui83.js',import.meta.url),'utf8'),css=fs.readFileSync(new URL('./ui83.css',import.meta.url),'utf8');
assert(!/simulate|carsAt|liveRun|SirenAnalyzer/.test(js),'정답이나 분석기를 직접 읽지 않는다');
for(const k of ['확률 아님','설정 기준','실차 미검증'])assert(h.includes(k),k);
for(const k of ['prefers-reduced-motion','prefers-reduced-transparency','safe-area-inset-bottom'])assert(css.includes(k),k);
assert(h.includes('marks83')&&h.includes('sceneShift83'));console.log('ui83: immersive layout ok');
// 끝난 뒤 제목: 감지 문장(say75)은 쓰지 않는다. 두 곳에서 번갈아 고쳐 쓰면 글자가 사라진다
{const {readFileSync}=await import('node:fs'),src=readFileSync(new URL('./ui83.js',import.meta.url),'utf8');if(/say75'\),'textContent'|put\(say/.test(src)||!src.includes("over.id='done83'"))throw Error('done title must not write say75')}
