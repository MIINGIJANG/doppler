from hashlib import sha256
from pathlib import Path
import subprocess, re
root=Path('tunnel-v20')
source=(root/'tunnel-lined.html').read_bytes()
assert sha256(source).hexdigest()=='38017910fafb39ad266193018f32928d96cb15665a14e9e173fe2409fa813e8e'
a="""$('play').onclick = async () => {
  if (placeMode === 'auto') askTilt();
  ctx(); // create inside the click so audio may play
  stopAll(); mode = 'sim';
  if (!simObj || !simObj.live || simKey !== simK()) {if(!await prepareSim())return;}"""
b="""$('play').onclick = async (event) => {
  const toggle = $('play');
  const keyboardStart = event?.isTrusted && event.detail === 0 &&
    document.activeElement === toggle && toggle.matches(':focus-visible');
  if (placeMode === 'auto') askTilt();
  ctx(); // create inside the click so audio may play
  stopAll(); mode = 'sim';
  if (!simObj || !simObj.live || simKey !== simK()) {
    let prepared;
    if (!keyboardStart) prepared = await prepareSim();
    else {
      // Native disabling during preparation can blur a keyboard user's focused Start.
      const watch = new AbortController();
      const cancel = () => watch.abort();
      const capture = { capture: true, signal: watch.signal };
      document.addEventListener('pointerdown', cancel, capture);
      document.addEventListener('keydown', e => { if (e.key === 'Tab' || e.key === 'Escape') cancel(); }, capture);
      document.addEventListener('focusin', e => {
        if (e.target !== toggle && e.target !== document.body && e.target !== document.documentElement) cancel();
      }, capture);
      window.addEventListener('blur', cancel, { signal: watch.signal });
      try {
        prepared = await prepareSim();
        const active = document.activeElement;
        if (prepared && !watch.signal.aborted && document.hasFocus() && !toggle.disabled &&
            (active === document.body || active === document.documentElement))
          toggle.focus({ preventScroll: true });
      } finally { cancel(); }
    }
    if (!prepared) return;
  }"""
orig=source.decode();assert orig.count(a)==1
result=orig.replace(a,b,1)
assert result.replace(b,a,1)==orig
for js in re.findall(r'<script(?:\s+type=(?:module|"module"))?>(.*?)</script>',result,re.S):
 subprocess.run(['node','--input-type=module','--check'],input=js.encode(),check=True,capture_output=True)
assert result.split('<script type=module>',1)[1]==orig.split('<script type=module>',1)[1]
path=root/'keyboard-focus-candidate.html'
blob=result.encode()
assert not path.exists() or path.read_bytes()==blob
path.write_bytes(blob)
print('isolated candidate only',sha256(blob).hexdigest(),len(blob)-len(source))
