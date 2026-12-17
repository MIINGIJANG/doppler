from pathlib import Path
r=Path("work/v26")
source=(r/"build-fallbackroof.py").read_text()
marker="(r/'v26.html').write_text(s)"
assert source.count(marker)==1
patch=r'''
# Preview animation need not redraw the canvas and phone when both are
# outside the viewport. Actual driving/audio/analysis continue as before.
sub("let idleX = 0, idleT = null, idleRaf = 0, idleS = 0;", "let idleX = 0, idleT = null, idleRaf = 0, idleS = 0;\n  let roadInView = true, phoneInView = !!PH?.cv;\n  const idleInView = () => roadInView || phoneInView;")
sub("idleRaf = 0; if (raf || liveRun || livePaused) return;", "idleRaf = 0; if (raf || liveRun || livePaused || !idleInView()) return;")
sub("if (!idleRaf && !raf && !liveRun) { idleT = null;", "if (!idleRaf && !raf && !liveRun && idleInView()) { idleT = null;")
sub("  function setVM(v) { VM = v;", """  if (typeof IntersectionObserver === 'function') {
    const observePreview = new IntersectionObserver(entries => {
      for (const e of entries) {
        if (e.target === cv) roadInView = e.isIntersecting;
        else if (e.target === PH?.cv) phoneInView = e.isIntersecting;
      }
      if (idleInView()) kick();
      else if (idleRaf) { cancelAnimationFrame(idleRaf); idleRaf = 0; idleT = null; }
    });
    observePreview.observe(cv);
    if (PH?.cv) observePreview.observe(PH.cv);
    document.addEventListener('visibilitychange', () => { if (!document.hidden && !livePaused) kick(); });
  }
  function setVM(v) { VM = v;""")
'''
full=source.replace(marker,patch+'\n'+marker)
(r/'build-idle.py').write_text(full)
exec(full.replace(marker,"(r/'candidate-idle.html').write_text(s)"),{})

