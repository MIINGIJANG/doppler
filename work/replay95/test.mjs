// 개발판 95: 경고 구간을 다시보기 길이에 맞춰 옮기는 계산 확인
import fs from 'node:fs';import assert from 'node:assert/strict';
const src=fs.readFileSync(new URL('./replay95.js',import.meta.url),'utf8'),h=fs.readFileSync(process.argv[2],'utf8');assert(h.includes(src.trim()));assert(!h.includes('복기 종료'));
const props={},seen=[],seek={max:'20',min:'0',value:'5',style:{setProperty:(k,v)=>props[k]=v},addEventListener(){}},marks={children:[{style:{left:'25%',width:'10%'}},{style:{left:'60%',width:'20%'}}]},clock={textContent:'0:20 / 0:40'},ids={reviewSeek:seek,marks83:marks,runClock:clock,reviewClock:{}};
class MutationObserver{constructor(f){this.f=f}observe(n){seen.push([n,this.f])}}
const bar={};new Function('document','MutationObserver',src)({getElementById:k=>ids[k],querySelector:()=>bar},MutationObserver);seen.find(([n])=>n===bar)[1]();
assert.equal(props['--marks95'],'linear-gradient(90deg,transparent 0% 50%,var(--hot95) 50% 70%,transparent 70% 100%)');assert.equal(props['--at95'],'25%');console.log('replay95: alert spans on replay slider ok');
