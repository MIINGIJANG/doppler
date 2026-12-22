const reduced=mildLights.matches
const braking=live&&(speed<.5||(paths?.key&&paths.key.myX(t+.16)-paths.key.myX(t)<speed*.16/3.6-.012))
tailBlade.material.emissiveIntensity=braking?5:1.38
brakingGlow.visible=!!braking;brakingGlow.material.opacity=.45
for(const {sign,lamp,glow} of indicators39){
 lamp.visible=glow.visible=signal===sign&&(reduced||((live?t:mx/16.667)% .82)<.44)
 glow.material.opacity=.92
}
for(const {sign,splash} of spill39){
 splash.visible=!!(sir&&target&&target[0]>-7&&target[0]<65&&Math.abs(target[1])<55)
 if(!splash.visible)continue
 splash.position.set(-(target[1]+my)+sign*1.45,target[2]+.08,-target[0])
 splash.material.color.setHex(VT==='police'&&sign===1?0x246fff:0xff1644)
 splash.material.opacity=reduced?.23:.12+.56*Math.max(0,sign*Math.sin(t*9))
}
