from pathlib import Path
r=Path("work/v26")
src=(r/"build-tunnelambience.py").read_text()
marker="(r/'v26.html').write_text(s)"
assert src.count(marker)==1
patch=r'''
# Canvas fallback only: close the tunnel above the existing sidewalls.
# The WebGL branch returns before this block; acoustics are not affected.
sub("""    if (tun) { sideWall(RD.yR - 0.6, 6.5, 'rgba(120,130,142,.92)'); sideWall(RD.yL + 0.6, 6.5, 'rgba(120,130,142,.92)');""",
"""    if (tun) {
      const tunnelRoof = TUN.h + .06;
      sideWall(RD.yR - 0.6, tunnelRoof, 'rgba(108,117,132,.97)');
      sideWall(RD.yL + 0.6, tunnelRoof, 'rgba(108,117,132,.97)');
      if (!TOP) {
        const lo=Y(RD.yR-1.2), hi=Y(RD.yL+1.2);
        poly([[X0,lo,tunnelRoof],[X1,lo,tunnelRoof],[X1,hi,tunnelRoof],[X0,hi,tunnelRoof]],'rgba(72,75,89,1)');
        for (let x=X0-ph;x<X1;x+=14) for (const y of [RD.yR+3.7,RD.yL-3.7]) {
          const len=Math.min(x+5.8,X1),z=tunnelRoof-.035;
          poly([[x,Y(y-.115),z],[len,Y(y-.115),z],[len,Y(y+.115),z],[x,Y(y+.115),z]],'rgba(247,233,198,.95)');
        }
      }""")
'''
full=src.replace(marker,patch+'\n'+marker)
(r/'build-fallbackroof.py').write_text(full)
exec(full.replace(marker,"(r/'candidate-fallbackroof.html').write_text(s)"),{})

