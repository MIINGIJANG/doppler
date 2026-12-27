"""개발판 91 · 거리의 밀도. 보행자를 늘리고, 자세한 몸은 가까운 곳에만 쓴다."""
def apply(s):
    def R(a,b):
        nonlocal s
        assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
    R("for(let i=0;i<46;i++){const s=i%2?1:-1","for(let i=0;i<86;i++){const s=i%2?1:-1")
    R("lod=w<-46?1:0","lod=w<-38?1:0")
    # 광역: 더 높이 올라가 뒤에서 오는 긴급차까지 한눈에 본다
    R("eyeOffset.set(0,tun?5.42+16.18*lift59:21.6+bridgeFrame*4,15.9+portrait*3+bridgeFrame*5)","eyeOffset.set(0,tun?5.42+16.18*lift59:33+bridgeFrame*4,tun?15.9+portrait*3:25+portrait*3+bridgeFrame*5)")
    R("cameraAhead.set(0,.35,tun?-9-1.7*lift59:-10.7-bridgeFrame*3)","cameraAhead.set(0,.35,tun?-9-1.7*lift59:-3.2-bridgeFrame*6)")
    return s
