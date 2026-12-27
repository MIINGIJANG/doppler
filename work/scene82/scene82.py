"""개발판 82 · 거리: 네 종류의 보행자와 걸음, 두 가지 히말라야시다, 아스팔트 색."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(a[:110],s.count(a));s=s.replace(a,b)
    # 보행자: 예전 모델과 걸음을 통째로 바꾼다
    a=s.index("const cloth78=");b=s.index("// 가까운 것부터 그려 가려진 먼 건물과");s=s[:a]+(r/'folk.js').read_text()+s[b:]
    # 가로수: 나이 든 히말라야시다를 섞고 크기 차이를 키운다
    R("kind=cone?'cedar':","kind=cone?(rnd(24)<.5?'cedar_old':'cedar'):")
    R("grow=(cone?.86:.92)+rnd(25)*.20","grow=cone?.74+rnd(25)*.34:.84+rnd(25)*.30")
    R("scale:[grow,grow*(.95+.12*rnd(6)),grow]","scale:[grow*(.92+.16*rnd(7)),grow*(.92+.18*rnd(6)),grow*(.92+.16*rnd(8))]")
    s=s.replace("name==='cedar'&&g==='leaf'","name.startsWith('cedar')&&g==='leaf'")
    # 아스팔트: 누런 기를 덜어 낸다
    R("  float tone77=mix(1.,l77.r*l77.r*4.,.42);","  c77=mix(vec3(dot(c77,vec3(.3,.5,.2))),c77,.40)*vec3(.95,.985,1.03);\n  float tone77=mix(1.,l77.r*l77.r*4.,.42);")
    # 길 안내 띠: 길 바닥이 비치게 옅게 하고 가장자리만 또렷하게 둔다
    R("  diffuseColor.a=fade76*(.34+.40*edge76+.38*arrow76)*mix(1.,.82,night76);","  diffuseColor.a=fade76*(.20+.44*edge76+.42*arrow76)*mix(1.,.82,night76);")
    # 색 보정: 이미 짙은 색은 더 짙어지지 않게 한다
    R("color=max(mix(vec3(l),color,1.20),0.);","float hi82=max(color.r,max(color.g,color.b)),lo82=min(color.r,min(color.g,color.b));color=max(mix(vec3(l),color,mix(1.13,.93,smoothstep(.40,.97,(hi82-lo82)/max(hi82,1e-4)))),0.);")
    return s
