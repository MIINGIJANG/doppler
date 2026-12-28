// 단계 스위치를 실제 브라우저에서 시험한다: 시험용 효과 셋을 1~3에 끼우고, 숫자 키로 켜고 끈 뒤 LEVEL 0으로 돌아온 그림이 처음과 같은지 본다.
//   node work/level102/try.mjs [사진을 둘 폴더]
import fs from 'node:fs';import path from 'node:path';import assert from 'node:assert/strict';import {openPage,shoot} from '../../screenshot.mjs';import {differ} from './compare.mjs'
const dir=process.argv[2],page=await openPage({scale:1,init:'globalThis.HOLD102=true'})
try{
 const {png:first}=await shoot(page,{level:0});const shots=[first]
 await page.run(()=>{
  const tint={map:{value:null}},red=level102.tool.pass('uniform sampler2D map;void main(){gl_FragColor=vec4(texture2D(map,at).rgb*vec3(1.6,.8,.8),1.);}',tint),uni={map:{value:null},deep:{value:null}}
  const near=level102.tool.pass('uniform sampler2D map,deep;void main(){float z=.15*1000./(1000.-texture2D(deep,at).x*(1000.-.15));gl_FragColor=vec4(texture2D(map,at).rgb*(z<14.?vec3(.4,.4,2.):vec3(1.)),1.);}',uni)
  // 1: HDR 그림에 색을 곱한다 / 2: 깊이로 가까운 곳만 고른다 / 3: 화면에 붙은 상자를 앞에 둔다
  level102.add(1,{hdr:(t,o)=>{tint.map.value=o.input;red(o.output)}})
  level102.add(2,{hdr:(t,o)=>{uni.map.value=o.input;uni.deep.value=o.depth;near(o.output)}})
  level102.add(3,{on(t){this.box??=(()=>{const m=new t.T.Mesh(new t.T.BoxGeometry(.5,.5,30),new t.T.MeshBasicMaterial({color:0x33ff66}));m.position.set(.35,-.2,-17);t.pinned.scene.add(m);return m})();this.box.visible=true},off(){this.box.visible=false}})})
 const key=async n=>{await page.run(n=>{document.body.dispatchEvent(new KeyboardEvent('keydown',{code:'Digit'+n,key:String(n),bubbles:true,cancelable:true}))},n);assert.equal(await page.run(()=>LEVEL),n);const p=await page.picture();shots.push(p);return p}
 const one=await key(1),two=await key(2),three=await key(3),five=await key(5),back=await key(0)
 if(dir)shots.forEach((b,i)=>fs.writeFileSync(path.join(dir,'try-'+[0,1,2,3,5,'0다시'][i]+'.png'),b))
 for(const [a,b,name] of [[first,one,'0과 1'],[one,two,'1과 2'],[two,three,'2와 3']]){const d=differ(a,b);console.log(name,'다른 화소',d.n);assert(d.n>2000,name)}
 assert.equal(differ(three,five).n,0);const d=differ(first,back);console.log('0으로 돌아온 뒤 처음과 다른 화소',d.n);assert.equal(d.n,0)
 const bad=page.errors.filter(e=>!/ERR_|Failed to load/.test(e));assert.deepEqual(bad,[])
 console.log('level102 try ok')
}finally{await page.close()}
