from pathlib import Path
D=Path(__file__).resolve().parent
f=D/'upgrade.py'
s=f.read_text()
s=s.replace(" sub('const ego=pearl(),fleet=', 'const ego=pearl(),fleet=')\n","").replace(' sub("const glass", "const glass",s.count(\'const glass\'))\n','')
s=s.replace('color:0x2a2630,transparent:true','color:0x2a2630,opacity:.62,transparent:true').replace('shade(p,3.7,size*1.38);shade(p,2.94,size*1.23)','shade(p,3.66,size*1.29);shade(p,2.83,size*1.18)')
s=s.replace('const arm=1+portrait*.36','const arm=1+portrait*.32+Math.max(0,.62-a)*1.38').replace('3.32*arm,2.76*arm,5.04*arm','3.04*arm,3.36*arm,4.89*arm').replace('cameraAhead.set(-.48,.68,-.87)','cameraAhead.set(-.66,.68,-.84)').replace('5.42:16+bridgeFrame*5,13.8+portrait*3+bridgeFrame*6','5.42:21.6+bridgeFrame*4,15.9+portrait*3+bridgeFrame*5').replace('cameraAhead.set(0,.35,-9.3-bridgeFrame*3)','cameraAhead.set(0,.35,tun?-9:-10.7-bridgeFrame*3)')
s=s.replace(" sub(' const tone=.81+.19*n.y\\n','')\n","").replace(' const tone=.81+.19*n.y\n','')
idx=s.index(" return s\nif __name__")
s=s[:idx]+''' # A broad swept blade and a recessed graphite face read at small projected sizes.
 i=s.index(" function face(spoke,offset,")
 j=s.index(" rings([[.145,.078",i)
 s=s[:i]+"""
 function blade(a,offset,material){
   const start=positions.length/3
   for(let j=0;j<=6;j++){
    const t=j/6,r=.052+.199*t, angle=a+.32*t*t+.025*t
    const w=.37-.17*t+.033*Math.sin(t*Math.PI)
    for(const [s,x,c] of [[-1,.125,.62],[-.77,.146,.84],[.28,.152,1],[1,.134,.66]]){
     const q=angle+s*w+offset
     vertex(x+.012*(1-t),Math.cos(q)*r,Math.sin(q)*r,new T.Color(material).multiplyScalar(c))
    }
    if(j===0)continue
    for(let l=0;l<3;l++){
     const k=start+j*4+l
     indices.push(k-4,k,k+1,k-4,k+1,k-3)
    }
   }
 }
 for(let i=0;i<5;i++){
  const a=i*Math.PI*2/5
  blade(a,0,0xd1d8dd)
  blade(a,.56,0x56636e)
 }
"""+s[j:]
 sub(" rings([[.145,.078,0x666e75],[.171,.066,0x9ea6a8],[.174,.052,0xaeb6b6],[.174,.004,0x858e92]]);", " rings([[.145,.078,0x495863],[.171,.066,0xbcc7cc],[.174,.058,0x76828d],[.174,.001,0x44505b]]);")
 i=s.index("   for(const z of [sedan?-.81")
 j=s.index("  }\\n  const plate=",i)
 s=s[:i]+"""   // The clay study has uninterrupted sides. One subtle inset above the rocker.
   patch('lip',16,1,(u,v)=>strike('x',side,vMix(-1,1,u),.237+.038*(2*u-1)**2+.018*v,.008))
"""+s[j:]
 sub("patch('lip',14,1","patch('lip',26,1")
 sub("r=tire+.048+v*.024","r=tire+.039+v*.014")
 sub('const span=6.12+.92','const span=5.89+.88')
 sub("const span=5.89+.88","const span=5.89+.88")
 sub("const plate=sedan?.403:.5;","const plate=sedan?.403:.5;")
 sub("dy>3?(seed>0?0x7da840:0x509555):(seed>0?0x4f812e:0x286b45)", "seed>0?0x6f9b55:0x508561")
 sub("[[0,0,3.23,1.44],[-.55,.52,2.86,.9],[.66,-.59,3.06,1.02],[.14,.17,3.93,.85]]","[[0,0,3.3,1.51],[-.69,.42,3.06,.92],[.58,-.53,3.15,1.01]]")
 sub("new T.MeshStandardMaterial({color:c,roughness:.43})","new T.MeshStandardMaterial({color:c,roughness:g===foliage?.91:.47})")
 # Restrict the material change to the established foliage meshes.
 sub("roughness:g===foliage?.91:.47","roughness:(c===0x6f9b55||c===0x508561)?.91:.47")
''' +s[idx:]
s=s.replace(' sub("const span=5.89+.88","const span=5.89+.88")\n','').replace(' sub("const plate=sedan?.403:.5;","const plate=sedan?.403:.5;")\n','')
s=s.replace("roughness:g===foliage?.91:.47","roughness:(c===0x6f9b55||c===0x508561)?.91:.47").split(' # Restrict the material change')[0]+' return s\nif __name__'+s.split('if __name__')[-1]
f.write_text(s)
