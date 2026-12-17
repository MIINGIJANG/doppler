    // Context cars use exactly the rendered transforms. The emergency estimate is audio only.
    for(const q of (traffic||[])){
      const rel=G?q.x-mx:q.x
      if(rel<=-7||rel>=120)continue
      const p=P(mx+rel,q.y)
      if(!p)continue
      const k=f/(rel+D0),ww=1.7*k,hh=4.5*camH*f/(rel+D0)**2
      g.save();g.globalAlpha=Math.min(1,(120-rel)/40,(rel+7)/4)*.87
      g.translate(p[0],p[1])
      g.fillStyle='#68798e';g.beginPath();g.roundRect(-ww/2,-hh/2,ww,hh,Math.min(ww,hh)*.25);g.fill()
      g.fillStyle='#a8b8c8';g.fillRect(-ww*.36,-hh*.24,ww*.72,hh*.48)
      g.restore()
    }
