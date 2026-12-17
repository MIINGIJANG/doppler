from pathlib import Path
from hashlib import sha256
r=Path.cwd()
p=r/'city-candidate.html'
s=p.read_text()
assert sha256(s.encode()).hexdigest()=='7836ce3f1ade27e98228517cb83cff8bdc81ae243b60f81f29b865c993879f8f'
anchor='</style><script>new MutationObserver'
style="""
/* Keep the full road and phone; guide narrow screens to the one existing drive control. */
#demo .jumpDrive{display:none}
#demo .phone #play{background:#2168cf;color:white}
#demo .phone #play:focus-visible{outline:3px solid #2168cf;outline-offset:2px}
@media(max-width:1023px){
 #demo .jumpDrive{display:inline-flex;align-items:center;justify-self:start;min-height:44px;padding:0 12px;border-radius:9px;background:#eef4fb;color:#174f9a;text-decoration:underline;text-underline-offset:3px;font-size:14px;font-weight:700}
 #demo .jumpDrive:focus-visible{outline:2px solid #2168cf;outline-offset:2px}
 #demo .phone .lvbar.inl #play{min-height:44px;scroll-margin-block-start:min(44svh,380px)}
}
@media(min-width:390px) and (max-width:1023px){
 #demo .jumpDrive{grid-column:1/-1;grid-row:2}
 #demo .stage:not(.focus)>.phone,#demo .card.live{grid-row:3}
}
"""
stage="    const st = document.createElement('div'); st.className = 'stage'; scn.parentNode.insertBefore(st, scn); st.appendChild(scn);"
add="\n    const jump=document.createElement('a');jump.className='jumpDrive';jump.href='#play';jump.textContent='주행 조작으로 이동';st.appendChild(jump);"
assert s.count(anchor)==1 and s.count(stage)==1
after=s.replace(anchor,style+anchor).replace(stage,stage+add)
assert s.split('<script type=module>',1)[1]==after.split('<script type=module>',1)[1]
(r/'first-screen-candidate.html').write_text(after)
print('First-screen candidate',sha256(after.encode()).hexdigest())

