const fs=require('fs'),root='work/v25/'
const read=x=>fs.readFileSync(root+x,'utf8')
const [model,dir,lo,hi,save]=process.argv.slice(2)
const update=new Function(read('features.js')+read('track.js').replace('__MODEL__',read(model+'.json'))+';return updateTrack')()
const agg={}
function sample(k,row,f,after){
 const a=agg[k]??={n:0,det:0,labels:0,exact:0,fb:0,fbOK:0,lr:0,lrOK:0,m:0,move:0,mOK:0,said:0,good:0,switch:0,changes:0,weak:0}
 a.n++;a.det+=+row.alarm
 let prev=null,prevT=0
 for(let [t,th,v,range,alarm,mo,x,d,shown] of f){
 if(!alarm||!d)continue
 let s=(Math.round(th/(Math.PI/4))+8)%8
 const b=d.indexOf(Math.max(...d))
 a.labels++;a.exact+=+(b===s)
 let h=after?shown:b
 if(h!=null){
 a.said++;a.good+=+(h===s)
 if(t-prevT<.25&&prev!=null&&prev!==h)a.switch++
 prev=h;prevT=t
 }
 let xf=d[0]+d[1]+d[7]-d[3]-d[4]-d[5],xl=d[1]+d[2]+d[3]-d[5]-d[6]-d[7]
 for(const [key,y,dx] of [['fb',Math.cos(th),xf],['lr',Math.sin(th),xl]]){
 if(Math.abs(y)>.5){a[key]++;a[key+'OK']+=Math.abs(dx)<.02?.5:+(y*dx>0)}
 }
 if(Math.abs(v)>2){
 a.m++
 if(['approach','recede','pass'].includes(mo)){
 a.move++;a.mOK+=+((mo==='approach')===(v<0))
 }}
 }
}
let rows=[]
for(let i=+lo;i<+hi;i++){
 const file=root+dir+'/'+i+'.json';if(!fs.existsSync(file))continue
 let {row,frames}=JSON.parse(fs.readFileSync(file))
 let A={},zone=row.kind.startsWith('cross')?'cross':row.kind==='over'?'over':'straight'
 function add(key,after){
 for(const k of ['all',zone,row.place,row.siren])sample(k+key,row,frames,after)}
 add('0',false)
 for(let f of frames){
 const [t,th,v,range,alarm,mo,x,d]=f;update(A,t,x,alarm,d,mo)
 if(alarm&&d&&A.trackState.dir){
 f[5]=A.trackState.motion;f[7]=A.trackState.dir;f[8]=A.trackState.shown
 }}
 add('1',true)
 rows.push({i,...row})
}
for(let [k,a] of Object.entries(agg)){
 let p=(n,d)=>Math.round(1000*n/d)/10
 console.log(k,a.det+'/'+a.n,[p(a.exact,a.labels),p(a.fbOK,a.fb),p(a.lrOK,a.lr),p(a.mOK,a.move),p(a.move,a.m),p(a.good,a.said),p(a.said,a.labels),a.switch].join(' '))
}
if(save)fs.writeFileSync(root+save+'.json',JSON.stringify({agg,rows}))
