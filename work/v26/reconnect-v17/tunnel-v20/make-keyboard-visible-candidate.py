from pathlib import Path
from hashlib import sha256
import subprocess, re
p=Path('tunnel-v20/keyboard-focus-candidate.html')
buf=p.read_bytes()
assert sha256(buf).hexdigest()=='df9aa44f17c4e77b0e2f98eec6019b42263916a296f94dbbf45be7ca40699d4b'
s=buf.decode()
a="""$('play').onclick = async (event) => {
  const toggle = $('play');
  const keyboardStart = event?.isTrusted && event.detail === 0 &&
    document.activeElement === toggle && toggle.matches(':focus-visible');"""
b="""const keyboardPlayClicks = new WeakSet();
$('play').addEventListener('click', event => {
  const toggle = $('play');
  if (event.isTrusted && event.detail === 0 &&
      document.activeElement === toggle && toggle.matches(':focus-visible'))
    keyboardPlayClicks.add(event);
}, { capture: true });
$('play').onclick = async (event) => {
  const toggle = $('play');
  const keyboardStart = keyboardPlayClicks.has(event);"""
c="""  $('play').addEventListener('click', () => {
    const sc = document.querySelector('.scene'), r = sc.getBoundingClientRect(), seen"""
d="""  $('play').addEventListener('click', event => {
    // Keyboard users keep the active Start/Pause control in view; pointer flow still previews the road.
    if (keyboardPlayClicks.has(event)) return;
    const sc = document.querySelector('.scene'), r = sc.getBoundingClientRect(), seen"""
assert s.count(a)==s.count(c)==1
n=s.replace(a,b,1).replace(c,d,1)
assert n.replace(d,c,1).replace(b,a,1)==s
assert n.split('<script type=module>',1)[1]==s.split('<script type=module>',1)[1]
for script in re.findall(r'<script(?:\s+type=(?:module|"module"))?>(.*?)</script>',n,re.S):
 subprocess.run(['node','--input-type=module','--check'],input=script.encode(),check=True,capture_output=True)
out=p.with_name('keyboard-visible-candidate.html')
bb=n.encode()
assert not out.exists() or out.read_bytes()==bb
out.write_bytes(bb)
digest=sha256(bb).hexdigest()
print('Isolated visible-focus alternative',digest,len(bb)-len(buf))
p=p.with_name('verify-keyboard-focus.cjs')
s=p.read_text().replace("candidate:'keyboard-focus-candidate.html'","candidate:'keyboard-visible-candidate.html'").replace("df9aa44f17c4e77b0e2f98eec6019b42263916a296f94dbbf45be7ca40699d4b",digest).replace("chrome-keyboard-guard-","chrome-keyboard-visible-")
s=s.replace("sy:scrollY,focusOrigins:","sy:scrollY,controlVisible:p.getBoundingClientRect().top>=0&&p.getBoundingClientRect().bottom<=innerHeight,focusOrigins:")
s=s.replace("   const bef=await read();","   await wait('(()=>{const r=document.querySelector(\"#play\").getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight;})()');\n   const bef=await read();")
s=s.replace("assert(x.focusVisible);assert.equal(x.restores,2);","assert(x.focusVisible&&x.controlVisible);assert.equal(x.restores,2);")
s=s.replace("await enter();await wait('document.querySelector(\"#play\").textContent===\"이어서\"');","await enter();await wait('document.querySelector(\"#play\").textContent===\"이어서\"');const paused=await read();assert(paused.controlVisible&&paused.active==='play');")
s=s.replace("['candidate',1440,'mouse']","['candidate',1440,'mouse'],['candidate',390,'mouse']")
s=s.replace("   if(mode==='other-focus'||mode==='reset')","   if(width===390&&(mode==='mouse'||mode==='touch')) {await wait('window.scrollY<=5');assert.equal((await read()).controlVisible,false,'pointer road autoscroll must be preserved');}\n   if(mode==='other-focus'||mode==='reset')")
s=s.replace("focus-held-","focus-visible-held-").replace("focus-dropped-","focus-visible-base-").replace("keyboard-focus-proof.json","keyboard-visible-proof.json")
p.with_name('verify-keyboard-visible.cjs').write_text(s)
