function draw(arr,tNow,span){
 const cv=$('tl'),w=cv.clientWidth,h=cv.clientHeight,dpr=Math.min(2,devicePixelRatio||1)
 if(!w||!h)return
 $('chartEmpty').hidden=!!arr.length
 if(cv.width!==Math.round(w*dpr)||cv.height!==Math.round(h*dpr)){
   cv.width=Math.round(w*dpr);cv.height=Math.round(h*dpr)
 }
 const g=cv.getContext('2d')
 g.setTransform(dpr,0,0,dpr,0,0)
 g.clearRect(0,0,w,h)
 const start=span?Math.max(0,tNow-span):0,end=span?Math.max(tNow,span):arr.length?Math.max(1,dur):40
 const x0=w<380?46:62,x1=w-15,y0=12,y1=h-30
 const X=t=>x0+(x1-x0)*(t-start)/(end-start)
 const Y=f=>y1-Math.log(f/250)/Math.log(2200/250)*(y1-y0)
 g.font='500 11px "Pretendard Variable",system-ui,sans-serif'
 g.textAlign='right';g.textBaseline='middle'
 g.fillStyle='#64748b';g.lineWidth=1;g.strokeStyle='#e3e9f2'
 for(const f of [250,500,1000,1500,2000]){
   const y=Y(f)
   g.fillText(f>=1000?(f/1000)+'kHz':f+'Hz',x0-8,y)
   g.beginPath();g.moveTo(x0,y);g.lineTo(x1,y);g.stroke()
 }
 const ticks=w<420?4:8
 g.setLineDash([3,4]);g.textAlign='center'
 for(let i=0;i<=ticks;i++){
   const t=start+(end-start)*i/ticks,x=X(t)
   g.fillText(Math.round(t)+'초',x,h-10)
   g.beginPath();g.moveTo(x,y0);g.lineTo(x,y1);g.stroke()
 }
 if(!arr.length)return
 g.setLineDash([]);g.save();g.beginPath();g.rect(x0,y0,x1-x0,y1-y0);g.clip()
 const vis=arr.filter(f=>f.t>=start&&f.t<=tNow)
 let lo=Infinity,hi=-Infinity,prev=0
 for(const f of vis){
   if(f.detected){g.fillStyle='#ef445217';g.fillRect(X(f.t),y0,Math.max(.5,(x1-x0)/(end-start)/86),y1-y0)}
   if(f.tonal){lo=Math.min(lo,f.L);hi=Math.max(hi,f.L)}
 }
 g.beginPath();g.strokeStyle='#377af0';g.lineWidth=1.6
 for(const f of vis)if(f.tonal){
   const y=y1-5-(f.L-lo)/Math.max(1,hi-lo)*(y1-y0-10)
   if(prev&&f.t-prev<.12)g.lineTo(X(f.t),y);else g.moveTo(X(f.t),y)
   prev=f.t
 }
 g.stroke()
 for(const f of vis)if(f.f){
   g.fillStyle=f.detected?'#df3956':'#697d98';g.fillRect(X(f.t)-1,Y(f.f)-1,2.4,2.4)
 }
 g.fillStyle='#1c2b43';g.fillRect(X(tNow)-.7,y0,1.4,y1-y0);g.restore()
}
