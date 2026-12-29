"""개발판 104 · 여는 시간 줄이기. 그림과 주행은 그대로 두고, 준비하는 순서와 파일에 싣는 모양만 바꾼다.

apply(s)  첫 그림에 필요한 셰이더부터 준비하고, 같은 셰이더를 두 벌 만들던 것을 없앤다. 검사는 이 단계의 글(plain.html)로 돌린다.
pack(s)   큰 자료(three, 모델, 그림)를 코드에서 떼어 뒤쪽에 차례로 싣는다. 받는 동안 이미 온 것으로 준비를 시작한다.
"""
from pathlib import Path
import base64,hashlib,json,re
r=Path(__file__).parent
T=lambda n:(r/n).read_text()

def apply(s):
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(s.count(a),a[:110]);s=s.replace(a,b)
    # 1. 차에 비칠 거리를 구울 때 사이렌 불빛(점광원)을 숨기면 불빛 수가 달라져 셰이더 22종을 따로 만든다.
    #    숨기지 않고 세기만 0으로 두면 더해지는 값이 0이라 그림은 같고, 본 장면의 셰이더를 그대로 쓴다
    R("keep=new Set([ground,ambient,sun,sun.target])","keep=new Set([ground,ambient,sun,sun.target,pulse62]),glow104=pulse62.intensity")
    R(" u77.strip77.value=blank77;city.visible=true;"," pulse62.intensity=0;u77.strip77.value=blank77;city.visible=true;")
    R(" r.setRenderTarget(null);r.shadowMap.autoUpdate=auto;city.position.z=z;"," r.setRenderTarget(null);pulse62.intensity=glow104;r.shadowMap.autoUpdate=auto;city.position.z=z;")
    # 2. 그림은 뒤에서 풀고 그동안 다음 일을 한다
    R("if(typeof Image==='function')await Promise.all(Object.entries(src77).map(async([k,u])=>{const i=new Image();i.src=u;await i.decode();pics77[k]=i;if(maps77[k]){maps77[k].image=i;maps77[k].needsUpdate=true}}))\n",T('pics.js'))
    R(" if(pics77[k]){const c=document.createElement('canvas');c.width=n;c.height=n*4;"," const fill=()=>{if(!pics77[k])return;const c=document.createElement('canvas');c.width=n;c.height=n*4;")
    R("t.image.data.set(x.getImageData(0,0,n,n*4).data)}\n t.needsUpdate=true;return t\n","t.image.data.set(x.getImageData(0,0,n,n*4).data);t.needsUpdate=true}\n if(pics104.ready)fill();else fills104.push(fill);t.needsUpdate=true;return t\n")
    R(" if(envs77.has(kind))return envs77.get(kind)\n"," if(!pics104.ready)return sky104\n if(envs77.has(kind))return envs77.get(kind)\n")
    # 3. 첫 그림에 보이는 것부터
    R("const post84=(()=>{\n","let later104=null,dark104=null\nconst post84=(()=>{\n")
    R(" // w, h는 화면 점. 뒤쪽 거울처럼 작은 그림은 그늘 없이 그린다\n",T('first.js')+" // w, h는 화면 점. 뒤쪽 거울처럼 작은 그림은 그늘 없이 그린다\n")
    R("warm96.job=r.compileAsync(scene,cam)","warm96.job=first104(cam)")
    # 4. 차에 비칠 거리 그림은 첫 그림을 내보낸 바로 다음에 굽는다. 그 한두 장 동안은 차에 하늘만 비친다(달리기 시작했으면 바로 굽는다)
    R("if(warm96.step!==1&&!tun&&city.visible){const q=clock102.quiet;","if(warm96.step!==1&&!tun&&city.visible&&(pics104.shown||live||clock102.hold)){const q=clock102.quiet;")
    #    단계를 처음 켜면 단계용 거리 그림도 새로 굽는다. 그 장에서는 앞 그림을 그대로 두고 다음 장에 장면을 그려, 한 번에 길게 멈추지 않게 한다
    #    준비만 하는 첫 장에서 겹친 잎을 그리는 차례를 구울 때와 같게 맞춰 둔다
    R("strip77(look77);clock102.quiet=q;}\n","const had104=strips77.size;strip77(look77);clock102.quiet=q;if(level102.now&&strips77.size>had104&&!clock102.hold){requestAnimationFrame(()=>globalThis.refreshDrive?.());return}}else if(warm96.step===1&&!tun&&city.visible)order104()\n")
    a=s.index(" for(const {batch,records} of streetTiles){if(batch.userData.lite)batch.userData.lite.count=0;");b=s.index("\n",a);assert s[a:b].strip()+"}\n" in T('order.js');s=s[:a]+" fill104()"+s[b:]
    R("let look77=''\n",T('order.js')+"let look77=''\n")
    #    그림자 지도는 처음 굽는 때와 똑같이 거리만 두고 새로 만든다. 앞 장의 것을 쓰면 비치는 그늘이 조금 달라진다
    R("clock102.quiet=false;const had104=strips77.size;strip77(look77);","clock102.quiet=false;const had104=strips77.size;if(!had104)r.shadowMap.needsUpdate=true;strip77(look77);")
    R("// 개발판 96: 그림 준비를 뒤에서 하고",T('wait.js')+"// 개발판 96: 그림 준비를 뒤에서 하고")
    return s

def pack(s):
    def cut(a,b,new):
        nonlocal s
        assert s.count(a)==1,(s.count(a),a[:90]);i=s.index(a);j=s.index(b,i)+len(b);old=s[i:j];s=s[:i]+new+s[j:];return old
    b64=lambda b:base64.b64encode(b).decode()
    data={}
    # three: 줄인 판(three.deflate)을 싣는다. 원본이 바뀌면 make-three.sh로 다시 만들어야 한다
    old=cut("const core=blob(decode('","replaceAll('./three.core.js',core)))","const T=await import(blob(new TextDecoder().decode(await unzip104(await data104.take('three'),__SIZE__))))")
    meta=json.loads(T('three.json'));m=re.findall(r"decode\('([A-Za-z0-9+/=]+)'\)",old)
    assert [hashlib.sha256(base64.b64decode(x)).hexdigest() for x in m]==meta['from'],'three 원본이 바뀌었어요. work/load104/make-three.sh를 다시 돌려 주세요'
    data['three']=b64((r/'three.deflate').read_bytes());s=s.replace('__SIZE__',str(meta['size']))
    # 모델: 브라우저에 든 기능으로 풀고, 직접 푸는 코드는 옛 브라우저용으로 남긴다
    m=re.search(r",src=Uint8Array\.from\(atob\('([A-Za-z0-9+/=]+)'\),c=>c\.charCodeAt\(0\)\),raw=new Uint8Array\(head\.size\)",s);assert m
    data['kit']=m[1];size=int(re.search(r'const head=\{"size":(\d+),',s)[1]);s=s[:m.start()]+',raw=raw104'+s[m.end():]
    a=s.index(' // RFC 1951. 오래된 Safari에도 있는 기능만 쓴다.\n');b=s.index(' const lin=new Float32Array(256);for(let i=0;i<256;i++)',a);inflate=s[a:b];s=s[:a]+s[b:]
    a='/* 개발판 75 · Blender에서 만든 모델 묶음을 풀어 쓰는 부분 (work/model75) */\n';assert s.count(a)==1;s=s.replace(a,f'const raw104=await kit104\n'+a)
    # 그림: 먼저 쓰는 것부터
    i=s.index('src77={')+6;j=s.index('}\nfor(const [k,o] of Object.entries({day:',i)+1;pics=dict(re.findall(r'"?(\w+)"?:"(data:image/\w+;base64,[A-Za-z0-9+/=]+)"',s[i:j]))
    assert len(pics)==s[i:j].count('data:image/')>8
    first=['dusk','road','road_n','lane','walk','walk_n','wall','wall_n','leaf','needle','far81'];head={}
    for k in [k for k in first if k in pics]+[k for k in pics if k not in first]:
        u=pics[k];n=u.index(',')+1;head[k]=u[:n]+'@';data[k]=u[n:]
    s=s[:i]+json.dumps(head,separators=(',',':'))+s[j:]
    # 개발판 105의 소리 묶음은 출발할 때 처음 쓰므로 그림 뒤에
    m=re.search(r"const data105=\(\)=>'([A-Za-z0-9+/=]+)'",s);assert m;data['sound']=m[1];s=s[:m.start()]+"const data105=()=>data104.take('sound')"+s[m.end():]
    # 단계용 하늘 그림은 첫 그림에 쓰지 않으므로 맨 뒤에
    i=s.index('const sky102={')+13;j=s.index('}\n',i)+1;head={}
    for k,t,v in re.findall(r'(\w+):"(data:image/\w+;base64,)([A-Za-z0-9+/=]+)"',s[i:j]):assert k not in data;head[k]=t+'@';data[k]=v
    assert len(head)==s[i:j].count('data:image/')>0;s=s[:i]+json.dumps(head,separators=(',',':'))+s[j:]
    # 자리: 받는 도구와 three는 3D 코드 앞, 모델과 그림은 뒤. async라서 뒤쪽을 받는 동안 먼저 달린다
    total=sum(len(v) for v in data.values());sent=0;block={}
    for k,v in data.items():
        sent+=len(v);block[k]=f'<script type="text/plain">{v}</script><script>data104.put({json.dumps(k)},{sent/total:.3f})</script>\n'
    a='<script type=module>\n';assert s.count(a)==1
    s=s.replace(a,'<script>\n'+T('data.js')+'</script>\n'+block.pop('three')+'<script type=module async>\nconst inflate104=(src,raw)=>{\n'+inflate+' return raw}\n'+T('unzip.js')+f"globalThis.unzip104=unzip104\nconst kit104=data104.take('kit').then(s=>unzip104(s,{size}));kit104.catch(()=>{{}})\n")
    a='</script></body>\n</html>';assert s.count(a)==1,s[-60:]
    return s.replace(a,'</script>\n'+''.join(block.values())+'</body>\n</html>')
