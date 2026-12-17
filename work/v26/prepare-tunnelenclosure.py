from pathlib import Path
r=Path("work/v26")
src=(r/"build-fallbackroof.py").read_text()
marker="(r/'v26.html').write_text(s)"
assert src.count(marker)==1
patch=r'''
# 3D visual only: the concrete wall penetrates the 7.06 m ceiling underside
# slightly, so only the real far opening shows sunset. No outdoor posts or
# acoustic sound-barrier mesh is composited into the closed tunnel preview.
sub("box(tunnel,0x778798,-5.25,7.32,-10,22,.52,490)", """const tunnelUnderside=7.06,tunnelWallTop=tunnelUnderside+.06;
box(tunnel,0x778798,-5.25,tunnelUnderside+.26,-10,22,.52,490)""")
sub(" box(tunnel,0x63788d,-5.25+side*10.76,3,-8*j,.21,6.8,.17)\n","")
sub("box(tunnel,0x8697ab,x,3,-10,.35,6,490)","box(tunnel,0x8697ab,x,tunnelWallTop/2,-10,.35,tunnelWallTop,490)")
sub("const ws=(live&&G.scene)||(wall?(sceneIdle.k===String(wall)?sceneIdle.s:(sceneIdle={k:String(wall),s:buildScene({wall})}).s):null);",
    "const ws=(live&&G.scene)||(!tun&&wall?(sceneIdle.k===String(wall)?sceneIdle.s:(sceneIdle={k:String(wall),s:buildScene({wall})}).s):null);")
'''
full=src.replace(marker,patch+'\n'+marker)
(r/'build-tunnelenclosure.py').write_text(full)
exec(full.replace(marker,"(r/'candidate-tunnelenclosure.html').write_text(s)"),{})

