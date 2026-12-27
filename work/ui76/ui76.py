"""개발판 76 · 방향이 있는 경고 빛, 읽히는 속도판, 거울 자리, 어두운 화면과 함께 바뀌는 밤 장면."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(a[:80],s.count(a));s=s.replace(a,b)
    R('</style></head>','</style><style>'+(r/'ui76.css').read_text()+'</style></head>')
    i=s.index('<script type=module');j=s.rindex('</script>',0,i);s=s[:j]+'\n'+(r/'ui76.js').read_text()+s[j:]
    R(" const width=Math.min(W*.48,295,H*1.05),height=Math.min(width/3.75,H*.178)\n const left=(W-width)/2,top=W<620?64:18",""" const slot=globalThis.mirrorSlot76?.(),room=slot&&slot.right-slot.left,wide=room>420
 const width=slot?Math.min(room,wide?Math.min(340,H*.62):room):Math.min(W*.48,295,H*1.05),height=slot?Math.min(width/3.3,wide?96:58):Math.min(width/3.75,H*.178)
 const left=slot?(wide?(W-width)/2:slot.left+(room-width)/2):(W-width)/2,top=slot?slot.top:W<620?64:18""")
    R("g.strokeStyle='#1a2636';g.lineWidth=3;g.stroke()","g.strokeStyle='#101b2b';g.lineWidth=4;g.stroke();g.strokeStyle='#ffffff5c';g.lineWidth=1.25;g.stroke()")
    R("cam.fov=Math.min(55,43+Math.max(0,1-a)*14);cam.updateProjectionMatrix()}","cam.fov=Math.min(55,43+Math.max(0,1-a)*14);cam.updateProjectionMatrix()}\n{const lift=globalThis.sceneLift76?.()??0;if(lift!==(cam.userData.lift??0)||lift&&(cam.view?.fullWidth!==W||cam.view?.fullHeight!==H)){cam.userData.lift=lift;if(lift)cam.setViewOffset(W,H,0,lift,W,H);else cam.clearViewOffset()}}")
    return s
