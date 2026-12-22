from pathlib import Path
s=Path('../yelp53/bank.js').read_text().split('// Veto')[0]
s=s.replace('s.chirp={co','s.chirp={noise:new Float64Array(2*stride),history:[],co')
s=s.replace('const row=rows.length', '''const {noise,history}=s.chirp
 const power=history.length===m?history.shift():new Float32Array(2*stride)
 const row=rows.length''')
s=s.replace('   total-=p[x-12]', '''   // Adapt slowly to each frequency's noise, without learning a loud outlier.
   const bg=noise[x]||peak
   const q=peak/Math.max(1e-20,bg)
   noise[x]=bg+.026*(Math.min(peak,4*bg)-bg)
   power[x]=Math.min(9,q)-1
   total-=p[x-12]''')
s=s.replace(' rows.push(row)',' history.push(power);rows.push(row)')
s=s.replace('let best=-10','let best=-10,extra=-10').replace('let up=0','let u=0,d=0,f=0,b=0,up=0')
s=s.replace('if(k>=stride)down','''const v=history[i][k]
   if(k>=stride)d+=v;else u+=v
   if(i<12)f+=v;else b+=v
   if(k>=stride)down''')
s=s.replace('  best=Math.max','  extra=Math.max(extra,(u+d-.24*Math.abs(u-d)-.24*Math.abs(f-b))/m)\n  best=Math.max')
s=s.replace(' return best',' s.extra=s.chirp.tick>30?extra:0\n return best')
Path('bank.js').write_text(s)
