"""개발판 87 · 1층 가게와 밤 보도: 가게마다 다른 안쪽, 보도에 번지는 불빛, 켜진 간판, 나무껍질."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(a[:110],s.count(a));s=s.replace(a,b)
    a=s.index("  // 가게 안: 어두운 선반 줄과 사람 키만 한 그림자");b=s.index("  float desk76=(1.-shop75)*",a);s=s[:a]+(r/'shop.glsl').read_text()+s[b:]
    R("in76=mix(in76,vec3(.07,.07,.08),max(desk76*.8,man76*.9));","in76=mix(in76,vec3(.07,.07,.08),max(desk76*.8,man76*.9));in76=mix(in76,film87.rgb,film87.a);")
    R("vec3(1.,.78,.54),shop75);\n  float on76","mix(vec3(1.,.74,.48),vec3(.93,.95,1.),step(.62,kind87)),shop75);\n  float on76")
    R("totalEmissiveRadiance+=vColor.rgb*(.10+1.25*night75);","totalEmissiveRadiance+=vColor.rgb*(.10+2.3*night75);")
    R("*mix(1.,.80,shop75);","*mix(1.,.66,shop75)*mix(1.,.35+1.0*step(.12,r76(vec2(bay87,8.))),shop75);")
    # 보도: 가게와 가로등 불빛이 바닥에 번진다
    R("paving75.normalScale.set(.8,.8);paving75.customProgramCacheKey=()=>'walk77'","""paving75.normalScale.set(.8,.8);paving75.customProgramCacheKey=()=>'walk87'
{const base=paving75.onBeforeCompile;paving75.onBeforeCompile=function(p,q){base.call(this,p,q);AT77(p);p.uniforms.night75=night75;p.uniforms.meters76=street76.meters;p.fragmentShader='uniform float night75,meters76;varying vec3 at77;\\n'+p.fragmentShader.replace('#include <lights_fragment_maps>',`#include <lights_fragment_maps>
  if(night75>.01){float away=abs(at77.x+5.25),z=at77.z-meters76,lot=floor(z/16.+.5),hue=fract(sin(lot*12.9898+step(at77.x,-5.25)*4.1)*43758.5),open=.35+.65*smoothstep(8.,6.2,abs(z-lot*16.));
   irradiance+=night75*mix(vec3(1.,.70,.42),vec3(.80,.90,1.),step(.68,hue))*(.45+.8*hue)*open*2.6*exp(-max(0.,18.4-away)*.62);
   float lamp=(fract(z/16.)-.5)*16.;irradiance+=night75*vec3(1.,.72,.42)*2.1*exp(-(lamp*lamp+(away-10.6)*(away-10.6))*.075);}`)}}""")
    # 나무껍질: 세로로 갈라진 회갈색
    R("const metal75=matte76({color:0xe4e4e4,vertexColors:true})","""const metal75=matte76({color:0xe4e4e4,vertexColors:true}),bark87=matte76({color:0xb9b4ac,vertexColors:true});bark87.customProgramCacheKey=()=>'bark87'
{const base=bark87.onBeforeCompile;bark87.onBeforeCompile=function(p,q){base.call(this,p,q);p.vertexShader='varying vec3 bark87;\\n'+p.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nbark87=position;');p.fragmentShader='varying vec3 bark87;float b87(vec2 p){p=fract(p*vec2(.1031,.1130));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.y*31.);}\\n'+p.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
  {float a=atan(bark87.z,bark87.x)*4.5,w=a+.35*sin(bark87.y*3.1)+.18*sin(bark87.y*9.7+a),c=floor(w),y=bark87.y*2.4+b87(vec2(c,1.))*5.,g=b87(vec2(c,floor(y)));
   float crack=smoothstep(.0,.22,abs(fract(w)-.5)*-1.+.5)*smoothstep(.0,.10,.5-abs(fract(y)-.5));diffuseColor.rgb*=(.42+.58*crack)*(.72+.45*g);}`)}}""")
    R("core:core75,bark:metal75","core:core75,bark:bark87")
    # 길이 굽으면 넓은 간판은 곧게, 작은 글자는 굽은 대로 놓여 글자가 판에 묻힌다. 글자를 조금 앞으로 당겨 그린다
    R("const metal75=matte76(","for(const m of [sign75,neon76])Object.assign(m,{polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-420});\nconst metal75=matte76(")
    return s
