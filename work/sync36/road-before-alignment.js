    // The WebGL city repeats every 256 m, with shopfronts at 16 m intervals.
    const covered=!!(G?G.tunnel:opt.tunnel&&!/^cross|^over/.test(scenario))
    const n0=Math.floor(xN/16)-1,n1=Math.ceil(xF/16)
    const gap=ov?7:8.35
    for(let n=n0;n<=n1;n++){
      const x=n*16
      if(covered||XI!=null&&Math.abs(x-XI)<gap+7.63)continue
      for(const sign of [-1,1]){
        const edge=sign>0?RD.yL:RD.yR
        const a=edge+sign*7.8,b=a+sign*(9+hash((n&15)+sign)*5)
        const lot=(a,b,dx,fill)=>quad(x-dx,x+dx,Math.min(a,b),Math.max(a,b),fill)
        lot(a,b,7.6,'#c7d1df')
        lot(a+sign*.45,b-sign*.45,7.1,hash((n&15)+sign)>.5?'#dae2ed':'#e4e9f2')
      }
    }
    quad(xN,xF,RD.yR-.5,RD.yL+.5,'#bac7d7')
    quad(xN,xF,RD.yR,RD.yL,covered?'#cbd4e2':'#fdfdff')
    for(let x=Math.floor(xN/8)*8;x<Math.min(xF,mx+225);x+=8){
      if(cr&&Math.abs(x-XI)<=10)continue
      for(const y of RD.lanes)quad(x-1.825,x+1.825,y-.115,y+.115,'#bdc9d9')
    }
    for(const dy of [-.14,.14])quad(xN,xF,RD.yC+dy-.09,RD.yC+dy+.09,'#efb448')
    if(cr){
      quad(XI-7.5,XI+7.5,-130,140,'#fdfdff')
      for(const s of [-1,1]){
        for(let i=0;i<19;i++){
          const y=-4.7+i*1.1
          quad(XI+s*9-1.15,XI+s*9+1.15,y-.28,y+.28,'#b4c0d0')
        }
        const y=5.25+s*12.35
        for(let j=-6;j<=6;j++)quad(XI+j*1.05-.24,XI+j*1.05+.24,y-1.175,y+1.175,'#b4c0d0')
        const lane=5.25+s*5
        quad(XI+s*10.76-.15,XI+s*10.76+.15,lane-5,lane+5,'#77879a')
      }
    }
