    // The same 3.5 m lane and world origin as the driving view.
    const to=G&&dur>0?Math.min(xF,mx+frame.remaining):xF
    const ink=g.createLinearGradient(0,hz,0,h*.72)
    ink.addColorStop(0,night?'#74c7ff':'#54afff')
    ink.addColorStop(1,night?'#2489ff':'#1265ef')
    quad(xN,mx,-1.32,1.32,night?'#586d88':'#b6c3d5')
    quad(mx,to,-1.68,1.68,night?'#98d6ff':'#f4faff')
    quad(mx,to,-1.51,1.51,night?'#1769cb':'#1351bf')
    quad(mx,to,-1.27,1.27,ink)
    g.save()
    g.strokeStyle='white';g.lineJoin='round';g.lineCap='round'
    for(let x=Math.ceil((mx+6)/22)*22;x<Math.min(mx+145,to-1);x+=22){
      const m=x-mx,p=P(x,0),u=Math.min(5,.68*f/(m+D0))
      g.globalAlpha=Math.min(1,(m-6)/10,(145-m)/65,(to-x-1)/6)
      g.lineWidth=Math.max(1,u*.52)
      g.beginPath();g.moveTo(p[0]-u,p[1]+u*.45);g.lineTo(p[0],p[1]-u*.45);g.lineTo(p[0]+u,p[1]+u*.45);g.stroke()
    }
    g.restore()
