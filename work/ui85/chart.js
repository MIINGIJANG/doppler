 // 개발판 85: 주파수와 세기를 두 칸으로 나누고, 경고 구간은 한 덩어리로 옅게 깐다
 const ink=darkChart85=>darkChart85?{text:'#a9bbd3',grid:'#ffffff12',pane:'#ffffff08',tone:'#ff7f95',calm:'#8ea3bf',peak:'#86b4ff',now:'#e6f0ff',hot:'255,95,125'}:{text:'#66738a',grid:'#0f17260d',pane:'#f4f6fa',tone:'#d31f42',calm:'#7e8fa8',peak:'#1d5ff0',now:'#0f1726',hot:'224,40,75'}
 const C=ink(document.documentElement.dataset.appearance==='dark'),gapY=split+12
 const pane=(a,b)=>{g.beginPath();g.roundRect?g.roundRect(x0,a,x1-x0,b-a,10):g.rect(x0,a,x1-x0,b-a)}
 g.font='500 11px "Pretendard Variable",system-ui,sans-serif';g.textBaseline='middle'
 for(const [a,b] of [[y0,split+3],[gapY,y1]]){pane(a,b);g.fillStyle=C.pane;g.fill()}
 g.textAlign='right';g.fillStyle=C.text;g.lineWidth=1;g.strokeStyle=C.grid
 const rule=(y,label)=>{g.fillText(label,x0-7,y);g.beginPath();g.moveTo(x0,y);g.lineTo(x1,y);g.stroke()}
 for(const v of [-60,0,60])if(DB(v)>gapY-2)rule(DB(v),(v>0?'+':'')+v+' dB')
 for(const f of [250,500,1000,2000])rule(Y(f),f>=1000?(f/1000)+' kHz':f+' Hz')
 const ticks=w<420?4:8;g.textAlign='center'
 for(let i=0;i<=ticks;i++){const t=start+(end-start)*i/ticks;g.fillText(Math.round(t)+'초',X(t),h-10)}
 if(!arr.length)return
 const vis=arr.filter(f=>f.t>=start&&f.t<=tNow)
 cv.measure59={arr,vis,start,end,x0,x1,now:tNow}
 const spans=[];let open=null
 vis.forEach((f,i)=>{if(f.detected){if(!open)spans.push(open=[f.t,f.t]);open[1]=vis[i+1]?.t??tNow}else open=null})
 for(const [a,b] of [[y0,split+3],[gapY,y1]]){
  g.save();pane(a,b);g.clip()
  for(const [s,e] of spans){const l=X(s),r_=Math.max(1.5,X(e)-l),q=g.createLinearGradient(0,a,0,b);q.addColorStop(0,`rgba(${C.hot},.20)`);q.addColorStop(1,`rgba(${C.hot},.05)`);g.fillStyle=q;g.fillRect(l,a,r_,b-a);if(a===y0){g.fillStyle=`rgb(${C.hot})`;g.fillRect(l,a,r_,3)}}
  g.restore()
 }
 g.save();g.beginPath();g.rect(x0,y0,x1-x0,y1-y0);g.clip();g.lineCap=g.lineJoin='round'
 // 이어진 음은 선으로, 끊긴 곳은 비워 둔다
 const line=(pick,y,style,width)=>{let prev=null,tint=null;for(const f of vis){const v=pick(f);if(v==null){if(prev)g.stroke();prev=null;continue}const c=style(f),yy=y(v),x=X(f.t);if(prev&&f.t-prev.t<.16&&Math.abs(yy-prev.y)<16&&c===tint)g.lineTo(x,yy);else{if(prev)g.stroke();g.beginPath();g.strokeStyle=tint=c;g.lineWidth=width;g.moveTo(x-.01,yy);g.lineTo(x,yy)}prev={t:f.t,y:yy}}if(prev)g.stroke()}
 line(f=>f.f||null,Y,f=>f.detected?C.tone:C.calm,2.8)
 g.globalAlpha=.10;g.fillStyle=C.peak;for(let i=0;i<vis.length;i++){const f=vis[i];if(f.tonal){const y=DB(f.L);g.fillRect(X(f.t),y,Math.max(.6,X(vis[i+1]?.t??tNow)-X(f.t)),Math.max(0,y1-y))}}g.globalAlpha=1
 line(f=>f.tonal?f.L:null,DB,()=>C.peak,1.8)
 g.restore()
 g.fillStyle=C.now;g.fillRect(X(tNow)-.75,y0,1.5,y1-y0);g.beginPath();g.arc(X(tNow),y0+1,3.6,0,7);g.fill()
}
