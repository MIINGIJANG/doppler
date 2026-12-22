    // One orientation for the navigation cue and the banner, relative to the driver.
    const active=G&&r?.detected,sector=active&&!r.limited?r.displayDir:null
    g.save();g.translate(...P(mx,0))
    if(short)g.scale(.88,.88)
    const ring=(radius,color,width)=>{
      g.beginPath();g.arc(0,0,radius,0,2*Math.PI)
      if(width){g.strokeStyle=color;g.lineWidth=width;g.stroke()}
      else{g.fillStyle=color;g.fill()}
    }
    g.save();g.shadowBlur=9;g.shadowColor='#0d274c66';g.shadowOffsetY=3
    ring(17,'#fff');g.restore()
    const blue=g.createLinearGradient(0,-14,0,15)
    blue.addColorStop(0,'#429dff');blue.addColorStop(1,'#1057df')
    ring(14.7,blue)
    g.fillStyle='white';g.beginPath();g.moveTo(0,-10);g.lineTo(8.4,8.5);g.lineTo(0,4.5);g.lineTo(-8.4,8.5);g.closePath();g.fill()
    if(active){
      ring(19.5,night?'#ff8e97':'#dc2548',2.4)
      if(sector!=null){
        g.rotate(-sector*Math.PI/4)
        g.beginPath();g.arc(0,0,26,-2.18,-.96);g.strokeStyle='#fff';g.lineWidth=8;g.lineCap='round';g.stroke()
        g.strokeStyle='#da1740';g.lineWidth=5;g.stroke()
        g.beginPath();g.moveTo(0,-37);g.lineTo(7,-27);g.lineTo(-7,-27);g.closePath()
        g.strokeStyle='#fff';g.lineWidth=2;g.lineJoin='round';g.stroke();g.fillStyle='#da1740';g.fill()
      }
    }
    g.restore()
  }
