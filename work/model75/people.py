"""보행자 네 종류. 앞은 +y, 키 약 1.72m. 겉옷(wall)만 사람마다 색이 바뀌고, 팔다리는 화면에서 흔든다.
화면 쪽 규칙: |x|>0.20이고 허리 위면 팔, 높이 0.9m 아래면 다리"""
from kit import *
SKIN=hexc(0xb0937f);HAIR=hexc(0x17120f);SOLE=hexc(0xd9d7d0)
def loft(name,R,n=10,cap=True):
    """고리 (중심 x,y,z, 반지름 x,y)를 이어 만든 닫힌 몸"""
    V=[];F=[]
    for x,y,z,a,b in R:
        for i in range(n):t=2*math.pi*i/n;V.append((x+a*math.cos(t),y+b*math.sin(t),z))
    for j in range(len(R)-1):
        for i in range(n):F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    F+=[tuple(range(n)),tuple(range(len(R)*n-1,(len(R)-1)*n-1,-1))]
    return obj(name,V,F)
def person(kind='man'):
    P=[];add=lambda g,o,c=(1,1,1),a=60:P.append(Part(g,o,c,angle=a))
    female=kind=='woman';pant=hexc(dict(man=0x2f3d55,woman=0x20232a,student=0x3b3f45,office=0x23272f)[kind]);shoe=hexc(dict(man=0xe4e2dc,woman=0x43352c,student=0x1c1e22,office=0x14120f)[kind]);w=.93 if female else 1
    # 다리: 바지 주름이 지는 발목까지. 왼발이 앞, 오른발이 뒤로 조금 벌어진 자세
    for q in (-1,1):
        x=.088*w*q;f=.02*q
        if not female:add('trim',loft('leg',[(x*.80,-.005,.94,.074,.090),(x*.98,.0,.80,.084,.098),(x*1.02,.012,.62,.074,.084),(x,.018,.50,.066,.076),(x,.0,.34,.066,.072),(x,-.012,.18,.058,.062),(x,-.008,.095,.064,.072),(x,-.004,.075,.060,.070)],10),pant)
        else:add('trim',loft('leg',[(x*.9,-.005,.90,.070,.085),(x,.0,.72,.072,.082),(x*.95,.012,.50,.052,.060),(x*.95,-.012,.34,.054,.062),(x*.95,-.012,.16,.036,.042),(x*.95,-.004,.075,.036,.044)],10),pant if kind!='woman' else hexc(0x2a2523))
        add('trim',rbox('shoe',4,5,3,lambda a,b,c,x=x:(x+a*.044*(1-.18*np.clip(b,0,1)),.045+b*.135,.048+c*.043*(1-.30*np.clip(b,-.2,1))),r=.55,edge=2),shoe);add('trim',rbox('sole',3,4,2,lambda a,b,c,x=x:(x+a*.047*(1-.18*np.clip(b,0,1)),.045+b*.140,.012+c*.012),r=.4,edge=1),SOLE if kind in('man','student') else hexc(0x17130f))
    # 윗옷: 어깨에서 허리로 좁아지고 밑단이 살짝 뜬다
    sh=.195*w
    if kind=='woman':body=[(0,-.005,.60,.185,.165),(0,0,.74,.174,.150),(0,.0,.92,.160,.128),(0,.004,1.06,.126,.100),(0,.012,1.22,.150,.118),(0,.004,1.34,.160,.098),(0,-.008,1.405,.130,.076),(0,-.010,1.44,.066,.056)]
    elif kind=='office':body=[(0,.0,.80,.176,.136),(0,.0,.90,.172,.130),(0,.006,1.06,.152,.116),(0,.010,1.24,.170,.128),(0,.0,1.37,.174,.104),(0,-.010,1.43,.140,.078),(0,-.012,1.465,.070,.060)]
    else:body=[(0,.002,.85,.168,.138),(0,.004,.89,.176,.146),(0,.008,1.04,.166,.130),(0,.012,1.22,.170,.132),(0,.0,1.36,.174,.106),(0,-.010,1.425,.140,.080),(0,-.012,1.46,.072,.062)]
    add('wall',loft('top',body,14),(1,1,1),70)
    if kind in('man','office'):   # 열린 겉옷 안의 셔츠. 가슴 겉면을 따라 붙인다
        B=sorted(body,key=lambda r:r[2]);Z=[r[2] for r in B]
        def strip(name,zs,ws,lift,c):
            V=[];F=[];n=len(zs)
            for back in (0,1):
                for z,w_ in zip(zs,ws):
                    y=float(np.interp(z,Z,[r[1]+r[4] for r in B]));rx=float(np.interp(z,Z,[r[3] for r in B]));ry=float(np.interp(z,Z,[r[4] for r in B]))
                    for t in (-1,0,1):V.append((t*w_,y-ry*(1-math.sqrt(1-min(.9,(w_*abs(t)/rx)**2)))+lift-.02*back,z))
            for a in range(n-1):
                for b in (0,1):q=a*3+b;F+=[(q+1,q,q+3,q+4),(3*n+q,3*n+q+1,3*n+q+4,3*n+q+3)]
                F+=[(a*3,a*3+3*n,a*3+3+3*n,a*3+3),(a*3+2,a*3+5,a*3+5+3*n,a*3+2+3*n)]
            e=3*(n-1);F+=[(0,1,3*n+1,3*n),(1,2,3*n+2,3*n+1),(e+1,e,3*n+e,3*n+e+1),(e+2,e+1,3*n+e+1,3*n+e+2)]
            add('trim',obj(name,V,F),c)
        strip('shirt',[.90,1.0,1.1,1.22,1.32,1.40,1.45],[.018,.024,.030,.040,.048,.050,.040],.004,hexc(0xcfcdc7 if kind=='office' else 0xa9adb0))
        if kind=='office':strip('tie',[1.0,1.05,1.2,1.32,1.40,1.435],[.004,.022,.018,.014,.011,.014],.010,hexc(0x4a2026))
    for q in (-1,1):
        k=q*(.94 if female else 1)
        add('wall',loft('arm',[(k*.158,-.006,1.425,.034,.050),(k*.192,-.004,1.392,.052,.062),(k*.216,-.004,1.33,.052,.062),(k*.232,-.012,1.22,.046,.054),(k*.240,-.010,1.10,.041,.048),(k*.244,.022,.98,.036,.041),(k*.243,.050,.905,.035,.039)],8))
        add('trim',rbox('hand',3,3,3,lambda a,b,c,q=k:(q*.243+a*.020,.066+b*.036,.853+c*.056),r=.6,edge=1),SKIN)
    # 목과 머리: 턱이 좁고 뒤통수가 나온 모양, 코와 귀
    add('trim',loft('neck',[(0,-.010,1.41,.058,.056),(0,-.004,1.50,.048,.050),(0,.004,1.56,.050,.056)],9),SKIN)
    hz=1.625
    add('trim',rbox('head',7,7,8,lambda a,b,c:(a*.076*(1-.22*np.clip(-c,0,1)**1.4),.014+b*(.094-.006*c)+.006*np.clip(-c,0,1),hz+c*.118),r=.92),SKIN,80)
    add('trim',prism('nose',[(.095,hz-.026),(.124,hz-.028),(.100,hz+.022)],'x',-.010,.010),SKIN)
    for q in (-1,1):
        add('trim',box('eye',(q*.031,.098,hz+.014),(.020,.010,.008)),hexc(0x2a1f1b));add('trim',box('brow',(q*.032,.100,hz+.034),(.030,.010,.005)),hexc(0x3a2b23))
    add('trim',box('lip',(0,.094,hz-.058),(.040,.012,.010)),hexc(0x916a60))
    for q in (-1,1):add('trim',box('ear',(q*.079,.006,hz-.004),(.012,.030,.050)),SKIN)
    if kind=='woman':
        add('trim',rbox('hair',7,7,7,lambda a,b,c:(a*(.090+.012*np.clip(-c,0,1)),-.026+b*.092-.012*np.clip(-c,0,1)+.046*np.clip((c-.35)/.3,0,1)*np.clip(b,0,1),hz-.045+c*.180*(1-.12*(c>0))),r=.85),HAIR,80)
        add('trim',rbox('hair2',7,7,5,lambda a,b,c:(a*.088,-.004+b*.108-.012*(1-c),hz+.066+c*.070-.030*np.clip(-b,0,1)*(1-c)*.5),r=.85),HAIR,80)
        add('trim',rbox('bag',4,3,4,lambda a,b,c:(.285+a*.040,-.02+b*.135,.86+c*.105),r=.35,edge=1),hexc(0x54402f));add('trim',sweep('strap',[(.285,-.10,.95),(.245,-.05,1.25),(.150,-.02,1.425),(.215,.03,1.26),(.285,.07,.95)],.009,4),hexc(0x40302a))
    else:
        add('trim',rbox('hair',7,7,6,lambda a,b,c:(a*.085,-.010+b*.102-.010*(1-c),hz+.058+c*.074-.045*np.clip(-b,0,1)*(1-c)*.5),r=.85),HAIR if kind!='office' else hexc(0x2a2724),80)
    if kind=='student':
        add('trim',rbox('pack',6,5,6,lambda a,b,c:(a*(.145-.012*c),-.205+b*.075,1.18+c*.205),r=.4),hexc(0x33443f),70);add('trim',rbox('pocket',4,3,3,lambda a,b,c:(a*.105,-.285+b*.022,1.08+c*.075),r=.4,edge=1),hexc(0x223b37))
        for q in (-1,1):add('trim',sweep('st',[(q*.10,-.13,1.36),(q*.105,-.02,1.455),(q*.115,.10,1.36),(q*.12,.10,1.16),(q*.13,-.11,1.00)],.016,5),hexc(0x1b302c))
        add('trim',rbox('cap',6,6,4,lambda a,b,c:(a*.090,-.004+b*.104,hz+.082+c*.050),r=.8),hexc(0x1f2a44),80);add('trim',rbox('peak',5,4,2,lambda a,b,c:(a*.070,.130+b*.058,hz+.050+c*.007-.02*a*a),r=.4,edge=1),hexc(0x1a2339))
    if kind=='man':add('trim',rbox('cup',3,3,3,lambda a,b,c:(.243+a*.030,.108+b*.030,.905+c*.055),r=.5,edge=1),hexc(0xeee9df))
    if kind=='office':add('trim',rbox('case',4,6,4,lambda a,b,c:(-.246+a*.036,.05+b*.185,.665+c*.125),r=.2,edge=1),hexc(0x25201c))
    return P
