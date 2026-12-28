"""개발판 99 · 비 오는 날 보도: 젖어 짙어지고, 고인 물에 하늘과 가게가 비친다."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(s.count(a),a[:90]);s=s.replace(a,b)
    R("const paving75=matte76(","const wet99={value:0}\nconst paving75=matte76(")
    R("p.uniforms.night75=night75;p.uniforms.meters76=street76.meters;p.fragmentShader='uniform float night75,meters76;varying vec3 at77;\\n'+p.fragmentShader","p.uniforms.night75=night75;p.uniforms.meters76=street76.meters;p.uniforms.wet99=wet99;share77(p);p.uniforms.lane77=u77.lane77;p.fragmentShader='uniform float night75,wet99;uniform sampler2D lane77;'+world77+'\\n'+p.fragmentShader")
    R("reflectedLight.directDiffuse*=1.+.42*(1.-night75);reflectedLight.indirectDiffuse*=1.-.40*(1.-night75);`)",
      "reflectedLight.directDiffuse*=1.+.42*(1.-night75);reflectedLight.indirectDiffuse*=1.-.40*(1.-night75);`).replace('#include <opaque_fragment>',`"+(r/'wet99.glsl').read_text()+"  #include <opaque_fragment>`)")
    R(" distance62.value=mx\n"," distance62.value=mx;wet99.value=rain&&!tun?1:0\n")
    return s
