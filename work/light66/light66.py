def apply(s):
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub(' tunnel.add(new T.Mesh(geo,new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide})))',''' const vault=new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide})
 // Preserve the baked ceiling lights and add the beacon in world coordinates.
 vault.onBeforeCompile=function(program,renderer){
  T.Material.prototype.onBeforeCompile.call(this,program,renderer)
  program.uniforms.beacon66={value:pulse62.position}
  program.uniforms.tint66={value:bounce66}
  program.vertexShader='varying vec3 ceiling66;\\n'+program.vertexShader.replace('world61=modelMatrix*world61;','world61=modelMatrix*world61;ceiling66=world61.xyz;')
  program.fragmentShader='varying vec3 ceiling66;uniform vec3 beacon66,tint66;\\n'+program.fragmentShader.replace('#include <opaque_fragment>',`
    vec3 delta66=(ceiling66-beacon66)*vec3(.92,1.,.73);
    outgoingLight+=tint66*exp(-dot(delta66,delta66)*.012);
    #include <opaque_fragment>
  `)
 }
 tunnel.add(new T.Mesh(geo,vault))''')
 sub('function lighting62(mx,t,night,dusk,tun,over,rx,rain,target,sir,vt,reduced,my,river){','''const bounce66=new T.Color(0)
 let previousTunnel66=null,start66=0,from66=0,level66=0
 function adapt66(tun,exit,reduced){
  const now=performance.now()
  if(previousTunnel66!==!!tun){
   from66=previousTunnel66===null?+!!tun:level66
   start66=now;previousTunnel66=!!tun
  }
  // The front portal is at local z=-255 and the exit animation starts at 176 + the tile phase.
  const portal=tun&&exit?79-exit.start%8-exit.d:Infinity
  const inside=tun?1-T.MathUtils.smoothstep(-portal,-14,20):0
  const mix=reduced||exit?1:T.MathUtils.smoothstep(now-start66,0,760)
  level66=T.MathUtils.lerp(from66,inside,mix)
  return level66
 }
function lighting62(mx,t,night,dusk,tun,over,rx,rain,target,sir,vt,reduced,my,river,warmth,portal){''')
 sub('const warmth60=tun?1-lift59:0','''const warmth60=adapt66(tun,exit,reduced)
const portal66=tun&&exit?79-exit.start%8-exit.d:Infinity''')
 sub('night47?.58:useDusk?2.12:1.72','night47?.47:useDusk?2.12:1.72')
 sub('night47?1.04:useDusk?1.7:1.94','night47?.81:useDusk?1.7:1.94')
 sub(' if(!tun&&night){ambient.intensity=.81;sun.intensity=.47}', ''' if(tun&&portal!==Infinity&&!reduced){
  const exposure=Math.exp(-((portal/12)**2))
  ambient.intensity*=1+exposure*(night?-.09:dusk?.04:.12)
 }''')
 sub('pulse62.intensity=(night||tun?86:54)*(reduced?.45:.08+.92*Math.pow(Math.abs(Math.sin(t*9)),2))','''const envelope=reduced?.45:.1+.9*Math.sin(t*9)**2
  pulse62.intensity=(night?86:54+32*warmth)*envelope*(1-T.MathUtils.smoothstep(Math.abs(target[0]),75,110))''')
 sub(' const strength=night?1:dusk?.53:rain?.24:0',''' bounce66.copy(pulse62.color).multiplyScalar(tun?pulse62.intensity*.0045:0)
 const strength=night?1:dusk?.53:rain?.24:0''')
 sub(' if(strength&&!tun&&!river){',''' if(tun){
  for(let z=tunnel.position.z%8+8;z>-115;z-=8){
   if(z>235+tunnel.position.z||z< -portal+2)continue
   for(const side of [-1,1]){
    const x=-5.25+side*8.45
    patch62(halos62,x,6.97,z,2.45,1.72,0xffab42,.5)
    patch62(pools62,x-side*.85,.051,z,9.2,12,0xff942a,.072)
   }
  }
 }
 if(strength&&(!tun||portal<150)&&!river){''')
 sub('if(rx!=null&&Math.abs(z+rx)<(over?12:17))continue','if(tun&&z> -portal-1||rx!=null&&Math.abs(z+rx)<(over?12:17))continue')
 sub('if(night||tun||dusk||rain){\n  const power=night?.105:tun?.057:.043','if(night||warmth>0||dusk||rain){\n  const power=T.MathUtils.lerp(night?.105:dusk||rain?.043:0,.057,warmth)')
 sub('0xe2edff,night?1.2:.53','0xe2edff,night?1.2:.53*(dusk||rain?1:warmth)')
 sub('VT,reduced,my,isRiver61)','VT,reduced,my,isRiver61,warmth60,portal66)')
 sub('curve61.value.set(rolling61?.00138*Math.cos(mx/132):0,rolling61?.00039*Math.sin(mx/94+.55):0','const bend66=rolling61?(tun?1-warmth60:1):0\n curve61.value.set(bend66*.00138*Math.cos(mx/132),bend66*.00039*Math.sin(mx/94+.55)')
 sub("&&(!tun||exit&&exit.d>79)","&&(!tun||!!exit)")
 sub('function weather61(wet,time,speed,night,dusk,reduced,bridge){','function weather61(wet,time,speed,night,dusk,reduced,bridge,portal,amount){')
 sub("weather61(settings61.weather==='rain'&&!tun,live?t:mx*.06,speed,night47,useDusk,reduced,over?rx:null)", """weather61(settings61.weather==='rain'&&(!tun||portal66<50),live?t:mx*.06,speed,night47,useDusk,reduced,over?rx:null,tun?portal66:-Infinity,tun?1-warmth60:1)""")
 sub(' wet61.roughness=night?.19:.29\n scene.fog.near=44;scene.fog.far=181\n if(!night&&!dusk){scene.fog.color.setHex(0xb8c6d1);sun.intensity=1.03}', ''' wet61.color.lerp(duskRoad.color,1-amount)
 wet61.roughness=T.MathUtils.lerp(duskRoad.roughness,night?.19:.29,amount)
 wet61.metalness=T.MathUtils.lerp(duskRoad.metalness,.19,amount)
 sprays61.material.opacity=.36*amount
 glints61.material.opacity=.57*amount
 scene.fog.near=T.MathUtils.lerp(scene.fog.near,44,amount)
 scene.fog.far=T.MathUtils.lerp(scene.fog.far,181,amount)
 if(!night&&!dusk){scene.fog.color.lerp(rainTint66,amount);sun.intensity=T.MathUtils.lerp(sun.intensity,1.03,amount)}''')
 sub('const bounce66=new T.Color(0)','const bounce66=new T.Color(0),rainTint66=new T.Color(0xb8c6d1)')
 sub('if(bridge!=null&&Math.abs(z+bridge)<6.1&&y<7.3)','if(z>=-portal-.22||bridge!=null&&Math.abs(z+bridge)<6.1&&y<7.3)')
 sub('return covered?0:bend61*a*a/(1+a/150)','return roadGain66*bend61*a*a/(1+a/150)')
 sub('const n=covered||!bend61?1:', 'const n=!roadGain66||!bend61?1:')
 sub('    const riverMode61=', '''    const progress66=G?.tunnel&&frame.exit?Math.max(0,Math.min(1,(frame.exit.d+frame.exit.start%8-65)/34)):0
    const roadGain66=G?.tunnel&&frame.exit?progress66*progress66*(3-2*progress66):covered?0:1
    const riverMode61=''')
 return s
if __name__=='__main__':
 from pathlib import Path
 d=Path(__file__).parent
 (d/'after.html').write_text(apply((d/'before.html').read_text()))
