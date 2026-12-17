from pathlib import Path
import hashlib,re,sys
p,out=map(Path,sys.argv[1:])
raw=p.read_bytes()
H=lambda a:hashlib.sha256(a).hexdigest()
assert H(raw)=="ed541398655ea7eac08a09b79560ba195d38ed2585115d89b8b87f3fee8c31d7"
s=raw.decode()
info='<p>창문과 음악은 휴대폰 아래에서 주행 중에도 바꿀 수 있어요.</p>'
assert s.count(info)==1
s=s.replace(info,'',1)
m=re.findall(r'<footer>(.*?)</footer>\n',s)
assert len(m)==1
parts=m[0].split('<br>')
assert len(parts)==3 and parts[0]=='도플러 주행 시뮬레이터 · 실차 미검증'
assert 'Tripo H2.5' in parts[1] and 'Blender' in parts[1] and 'CC BY 4.0' in parts[2]
s=s.replace('<footer>'+m[0]+'</footer>\n','',1)
last='<p class="help">판단에 쓰인 소리를 저장해요. ZIP 안의 WAV를 다른 기기에서 틀고 마이크로 비교할 수 있어요.</p></div>'
assert s.count(last)==1
credits='''\n      <details class="sourceCredits" id="sourceCredits">
        <summary>출처·라이선스</summary>
        <ul>
          <li>'''+parts[1]+'''</li>
          <li>'''+parts[2]+'''</li>
        </ul>
      </details>'''
s=s.replace(last,last+credits,1)
a='</style><script>new MutationObserver'
css='''
/* Attributions remain accessible without a persistent footer. */
.sourceCredits{margin:8px 0 0;color:var(--sub);font-size:13px;line-height:1.55}
.sourceCredits>summary{width:fit-content;min-block-size:44px;padding-block:11px;cursor:pointer;font-weight:640}
.sourceCredits>ul{margin:1px 0 4px;padding-inline-start:21px;overflow-wrap:anywhere}
.sourceCredits li+li{margin-block-start:4px}
.sourceCredits a{color:#174f9a;text-decoration:underline;text-underline-offset:2px}
.sourceCredits>summary:focus-visible,.sourceCredits a:focus-visible{outline:2px solid #174f9a;outline-offset:2px;border-radius:3px}
'''
assert s.count(a)==1
s=s.replace(a,css+a,1)
res=s.encode()
js=lambda x:re.findall(rb'<script\b[^>]*>[\s\S]*?</script>',x)
assert js(res)==js(raw)
assert '<p class="panelCaution">실차 미검증 · 주행 판단에 사용하지 마세요.</p>' in s
assert '<footer>' not in s and s.count('https://doi.org/10.5281/zenodo.13594242')==1 and s.count('https://creativecommons.org/licenses/by/4.0/')==1
assert not out.exists() or out.read_bytes()==res
out.write_bytes(res)
print(H(res),len(res)-len(raw))
