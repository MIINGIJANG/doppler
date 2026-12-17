import fs from 'node:fs';
import assert from 'node:assert/strict';
const [base,after,threePath]=process.argv.slice(2);
const source=await import(threePath);
const noOp=()=>{},matrix=new source.Matrix4();
const fakeDocument={createElement(){const gradient={addColorStop:noOp};return {width:0,height:0,getContext:()=>({createRadialGradient:()=>gradient,createLinearGradient:()=>gradient,fillRect:noOp,translate:noOp,scale:noOp,save:noOp,restore:noOp,putImageData:noOp,createImageData:(w,h)=>({data:new Uint8ClampedArray(w*h*4)})})}}};
class MockGL {
 constructor(){this.isWebGLRenderer=true;this.shadowMap={};this.capabilities={getMaxAnisotropy:()=>8};this.domElement={};}
 getContext(){return {isContextLost:()=>false}}
 setPixelRatio(){}setSize(){}
 render(scene,cam){scene.updateMatrixWorld(true);cam.updateMatrixWorld(true);}
}
const T={...source,WebGLRenderer:MockGL};
const g={drawImage(){}};
function load(path){
 const html=fs.readFileSync(path,'utf8'), code=html.split('<script type=module>')[1].split('</script>')[0], engine=html.split('<script>\n{')[1].split('const $ = (id)')[0];
 const inline=code.slice(code.indexOf('const scene=new T.Scene()'),code.lastIndexOf('globalThis.refreshDrive?.()'));
 const refs=new Function('T','document',inline+'\nreturn {scene,cam,ego,amb,city,tunnel,streetTiles,junction,blocks};')(T,fakeDocument);
 return {...refs,draw:globalThis.dopplerGL,build:new Function(engine+';return buildScene')()};
}
function frame(P,c,t=0,w=1280,h=680){
 const cros=c==='cross'||c==='over',over=c==='over',tun=c==='tunnel',wall=c==='tunnel'?'both':c.startsWith('wall_')?c.slice(5):false,mx=t*22;
 const rx=cros?185-mx:null,ws=P.build({cross:cros,XI:185,z:over?7:0,tunnel:tun,wall});
 P.draw({g,W:w,H:h,dpr:1,behind:false,mx,my:0,t,live:true,rx,over,tun,ws,target:[rx===null?28:rx+2,4,over?7:0],h:[1,0],list:[{x:mx+20,y:-3.5,h:[1,0],travel:mx},{x:mx+40,y:7,h:[-1,0],travel:mx}],truck:null,VT:'amb',psi:0,sir:true});
 return {rx,ws};
}
const cases=['open','wall_L','wall_R','wall_both','cross','over','tunnel'], resolved={};
for(const [name,path] of [['base',base],['candidate',after]]){
 const P=load(path);
 let probes=0,omits=0,clearance=0,outside=0;
 const geomIssues=[];
 for(const {batch,records} of P.streetTiles){
   if(!batch.geometry.boundingBox)batch.geometry.computeBoundingBox();
   for(const row of records){
     const b=batch.geometry.boundingBox.clone().applyMatrix4(row.m);
     if(Math.max(row.z-b.min.z,b.max.z-row.z)>row.half+1e-4)geomIssues.push({z:row.z,half:row.half,min:b.min.z,max:b.max.z});
   }
 }
 for(const k of cases)for(const w of [390,768,1366])for(const t of [0,5.25,8.41,10.2,16.7]){
   const {rx,ws}=frame(P,k,t,w,w===390?540:668);
   assert.equal(P.tunnel.visible,k==='tunnel');
   assert.equal(P.city.visible,k!=='tunnel');
   assert.equal(P.junction.visible,k==='cross');
   const gap=k==='cross'?Math.round((-rx-P.city.position.z)*20)/20:Infinity;
   for(const {batch,records} of P.streetTiles){
    const here=gap-batch.position.z;
    for(let i=0;i<records.length;i++){
     const row=records[i], omitted=Math.abs(row.z-here)<8.35+row.half;
     batch.getMatrixAt(i,matrix);
     assert.equal(matrix.elements[13]<-999,omitted);
     if(omitted)omits++;
     const bound=ws.boxes.find(b=>b.kind==='wall'&&b.side===(row.tree?.side===1?'R':'L'));
     if(!omitted&&row.tree&&bound){
       const edge=bound.side==='R'?-bound.y1:bound.y2;
       const dx=row.tree.side*(matrix.elements[12]-row.m.elements[12]);
       assert.ok(row.tree.inner+dx>=edge+.44-2e-5,'tree canopies outside wall');
       clearance++;
     }
     if(k==='tunnel')assert.ok(!ws.boxes.some(b=>b.kind==='wall'));
    }
   }
   probes++;
 }
 assert.ok(omits>0&&clearance>0);
 const t0=performance.now();for(let i=0;i<120;i++)frame(P,'cross',i*.15);
 resolved[name]={scenes:probes,geometryCoverWarnings:geomIssues.length,exampleExtent:geomIssues[0]??null,crossingOmissions:omits,wallCanopySamples:clearance,timingMeanMs:(performance.now()-t0)/120};
}
console.log(JSON.stringify(resolved,null,2));
