    // Labels are anchored to the same virtual street blocks as the vehicle.
    g.save()
    const short=h<340
    const labels=['한빛공원','시청','약국','도서관','주차장','중앙역']
    const colors=['#25976d','#637baa','#de5865','#8065b7','#377ad7','#327cb2']
    for(let n=n0;n<=n1;n++){
      const x=n*70+35
      if(XI!=null&&Math.abs(x-XI)<32)continue
      const i=((n%6)+6)%6,side=i%2?1:-1
      const p=P(x,side>0?-15:23)
      if(!p)continue
      const y=p[1],alpha=Math.min(1,(y-(short?101:144))/27,(h-64-y)/26)
      if(alpha<=0)continue
      const px=side>0?w-39:39
      g.globalAlpha=alpha*.95
      g.fillStyle='#fff';g.beginPath();g.roundRect(px-32,y-10,64,20,7);g.fill()
      g.fillStyle=colors[i];g.beginPath();g.arc(px-22,y,4,0,2*Math.PI);g.fill()
      g.font='600 10.5px -apple-system, sans-serif';g.textAlign='center';g.textBaseline='middle'
      g.fillStyle='#374c66';g.fillText(labels[i],px+6,y,45)
    }
    g.globalAlpha=1
    if(XI!=null){
      const q=P(XI,0)
      if(q&&q[1]>120&&q[1]<h-70){
       g.font='700 11px -apple-system,sans-serif';g.textAlign='center';g.textBaseline='middle'
       g.lineWidth=3;g.strokeStyle='white';g.fillStyle='#485975'
       const name=ov?'동서고가로':'중앙사거리'
       g.strokeText(name,w*.22,q[1]);g.fillText(name,w*.22,q[1])
      }
    }
    if(G&&dur>0&&!(cr&&G.myX(dur)<XI)){
      const dest=G.myX(dur),pos=P(dest,0)
      if(pos&&dest-mx<170&&dest-mx>9&&pos[1]>(short?115:145)){
        const [x,y]=pos
        g.save();g.translate(x,y)
        g.strokeStyle='white';g.lineWidth=4;g.beginPath();g.moveTo(0,0);g.lineTo(0,-23);g.stroke()
        g.lineWidth=2;g.strokeStyle='#172f50';g.stroke()
        g.fillStyle='#172f50';g.fillRect(0,-23,17,12)
        g.fillStyle='#fff';for(let a=0;a<4;a++)for(let b=0;b<3;b++)if((a+b)%2===0)g.fillRect(a*4+1,b*4-23,4,4)
        g.restore()
      }
    }
    g.restore()
