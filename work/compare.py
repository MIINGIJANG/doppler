from pathlib import Path as P
from base64 import b64encode
s="""<!DOCTYPE html><html lang=ko><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>도플러 · 모델링 비교</title>
<style>*{box-sizing:border-box}body{font:15px/1.6 -apple-system,sans-serif;color:#132435;background:#f1f4f7;margin:4vh auto;padding:0 18px;max-width:980px}
small{font-size:12px;color:#366fbc;font-weight:750;letter-spacing:2px}h1{font-size:28px;letter-spacing:-1.2px;margin:0 0 14px}button{background:white;border:none;font:inherit;font-weight:600;margin-right:5px;border-radius:22px;padding:8px 16px;cursor:pointer}button[aria-pressed=true]{background:#172a41;color:white}section{position:relative;overflow:hidden;border-radius:18px;margin:18px 0 6px}img{width:100%;display:block}img+img{position:absolute;inset:0;clip-path:inset(0 0 0 var(--pct))}section:last-of-type img{transform:scaleX(-1)}section:last-of-type img+img{clip-path:inset(0 var(--pct) 0 0)}i{position:absolute;top:0;bottom:0;left:var(--pct);border-left:2px solid white;box-shadow:0 0 5px #0004}label{display:flex;align-items:center;gap:14px;font-weight:bold}input{flex:1;min-width:60px;accent-color:#236ed3}footer{color:#536a7c;border-top:1px solid #d1dbe5;padding-top:12px;font-size:13px}</style>
<small>DOPPLER　/　3D</small><h1>주행 화면 모델링 비교</h1><nav>"""
for i,name in enumerate(['일반 도로','교차로','백미러']):s+=f'<button onclick="go({i})">{name}</button>'
s+='</nav>'
for i in range(3):
 s+='<section>'
 for key,alt in [('before','이전'),('final','개선')]:
  data=b64encode(P(f'work/round/{key}{i}.png').read_bytes()).decode()
  s+=f'<img alt="{alt}" src="data:image/png;base64,{data}">'
 s+='<i></i></section>'
s+='''<label>이전<input type=range min=0 max=100 value=50 aria-label="비교 위치" oninput="split(this.value)">개선</label><p id=caption></p>
<footer>동일한 위치와 시점으로 도플러의 3D 장면을 Blender에서 렌더링했습니다. 웹 화면의 조명과 반사, 경고 표시, 방향 안내는 다르게 보일 수 있습니다.</footer>
<script>
function split(x){document.body.style.setProperty('--pct',x+'%')}
function go(i){document.querySelectorAll('section').forEach((el,j)=>el.hidden=i!==j);document.querySelectorAll('button').forEach((el,j)=>el.setAttribute('aria-pressed',i===j));document.querySelector('input').value=50;split(50);document.getElementById('caption').textContent=['구급차의 뒷문과 경광등, SUV의 지붕선과 보도 쪽 건물 외벽을 비교해 보세요.','정지선 앞에서 끝나는 파란 경로와 신호등 옆 직진 표지, 모퉁이의 보도 경계를 확인해 보세요.','구급차 앞쪽의 조명과 그릴, 옆 차선 승용차의 헤드램프를 비교해 보세요.'][i]}go(0)
</script></html>'''
P('outputs/Doppler-Compare.html').write_text(s)
