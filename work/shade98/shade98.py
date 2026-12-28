"""개발판 98 · 보도 그늘: 나무 크기에 맞는 그늘, 가로등 그림자, 햇빛과 그늘의 대비."""
def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(s.count(a),a[:90]);s=s.replace(a,b)
    # 보도는 햇빛을 조금 더, 하늘빛을 조금 덜 받게 해 그늘이 또렷하다. 밤에는 그대로 둔다
    R("   float lamp=(fract(z/16.)-.5)*16.;irradiance+=night75*vec3(1.,.72,.42)*2.1*exp(-(lamp*lamp+(away-10.6)*(away-10.6))*.075);}`)}}",
      "   float lamp=(fract(z/16.)-.5)*16.;irradiance+=night75*vec3(1.,.72,.42)*2.1*exp(-(lamp*lamp+(away-10.6)*(away-10.6))*.075);}`).replace('#include <lights_fragment_end>',`#include <lights_fragment_end>\n  reflectedLight.directDiffuse*=1.+.42*(1.-night75);reflectedLight.indirectDiffuse*=1.-.40*(1.-night75);`)}}")
    # 잎 그늘은 보이는 나무 폭에 맞춘다
    R("scale:cone?[1.3*grow,3.6*grow,1.3*grow]:tall?[1.15*grow,2.4*grow,1.15*grow]:[1.85*grow,1.6*grow,1.85*grow],cast:true","scale:cone?[2.1*grow,4.4*grow,2.1*grow]:tall?[1.45*grow,2.6*grow,1.45*grow]:[2.15*grow,1.75*grow,2.15*grow],cast:true")
    return s
