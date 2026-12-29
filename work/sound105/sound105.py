"""개발판 105 · 사운드. 환경음과 방해음을 감지기가 듣는 신호에 섞고, 감지 규칙을 고치고, 소리별 단추를 넣는다."""
from pathlib import Path
import base64,json,zlib
r=Path(__file__).parent
T=lambda n:(r/n).read_text()

def mix(s):
    """소리 섞기만. 환경음을 모두 끄면 신호가 개발판 104와 비트까지 같다"""
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(s.count(a),a[:110]);s=s.replace(a,b)
    a=s.index('// ---- live mixing: the outside sound at each window was rendered once');s=s[:a]+T('mix.js')+s[a:]
    i=s.index('function liveMix(L, ctl) {');j=s.index('// the music canceller, one block at a time',i);m=s[i:j]
    def M(a,b):
        nonlocal m
        assert m.count(a)==1,(m.count(a),a);m=m.replace(a,b)
    M('function liveMix(L, ctl) {','function liveMix(L, ctl, amb = null) {')
    M("  let done = 0;\n","""  // 운전자의 두 귀에 들리는 소리. 감지기는 읽지 않고 듣기에만 쓴다. 창문마다 두 귀까지의 거리와 머리 그늘
  const EAR = amb ? [new Float32Array(n), new Float32Array(n)] : null, head = [0, .37, 1.15];
  const heads = [1, -1].map(q => PAN.map(pn => { const d = pn.p.map((v, a) => v - head[a]), r = Math.hypot(...d); return [Math.round((r - .09 * q * d[1] / r) / C_SOUND * sr), .6 / Math.max(r, .3) * (.55 + .45 * q * d[1] / r)]; }));
  let done = 0;
""")
    M('CH = micG.map(() => new Float32Array(n)), MIC','CH = amb && amb.music === false ? null : micG.map(() => new Float32Array(n)), MIC')
    M('CH[k][i] = clip(hpRun(hcf, hsC[k], v));','if (CH) CH[k][i] = clip(hpRun(hcf, hsC[k], v));')
    M('CH, MIC, RP, ref: refG,','CH, MIC, RP, EAR, ref: refG,')
    M('rv0 = 0.55 - 0.25 * w;\n','rv0 = 0.55 - 0.25 * w;\n        if (amb) amb.step(i0, i1 - i0, c, speed, nDb - 9.3);\n')
    M('(PS.t ? c.gT * PS.t[p][i] : 0);','(PS.t ? c.gT * PS.t[p][i] : 0) + (amb ? amb.win[p][i - i0] : 0);')
    M('dry[k] = v; mono','if (amb) v += amb.cab[k][i - i0]; dry[k] = v; mono')
    M('          for (let k = 0; k < K; k++) {\n            bb[k]','          let eL = 0, eR = 0;\n          for (let k = 0; k < K; k++) {\n            bb[k]')
    M('            const nz = nLow','            let nz = nLow')
    M('            let rv = 0;','            if (amb) nz = amb.keep * nz + amb.bed[k][i - i0];\n            let rv = 0;')
    M('            const v = G * micG[k]','            if (k === 0) eL = eR = nz + rv0 * rv * 0.25; else if (k === 1) eR = nz + rv0 * rv * 0.25;\n            const v = G * micG[k]')
    M('v + c.gM * m));','v + c.gM * m + (amb ? G * amb.app[k][i - i0] : 0)));')
    M('          RP[i] = c.gM * refG[i];','''          RP[i] = c.gM * refG[i] + (amb ? G * amb.ref[i - i0] : 0);
          if (EAR) {
            for (let p = 0; p < NP; p++) { const a = P[p], [dl, gl] = heads[0][p], [dr, gr] = heads[1][p]; if (i >= dl) eL += gl * a[i - dl]; if (i >= dr) eR += gr * a[i - dr]; }
            const mu = amb.music === false ? 0 : 0.8 * c.gM * refG[i]; EAR[0][i] = clip(G * (eL + amb.ear[0][i - i0]) + mu); EAR[1][i] = clip(G * (eR + amb.ear[1][i - i0]) + mu);
          }''')
    return s[:i]+m+s[j:]
def hear(s):
    """감지 규칙. 두 마이크와 차 속도를 아는 주행에서만 바뀐다. 마이크 입력은 104와 같다"""
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(s.count(a),a[:110]);s=s.replace(a,b)
    R('class SirenAnalyzer {\n',T('hear.js').replace('__NET__',base64.b64encode((r/'net.bin').read_bytes()).decode())+'class SirenAnalyzer {\n')
    # 이번 칸에 새로 나온 증거. 0.36초 붙들어 둔 것이 아니라 실제로 맞은 것만 센다
    R("  if(match>1.85&&s.previousMatch>1.85&&Math.max(match,s.previousMatch)>2.25)s.yelpUntil=t+.38\n","  if(match>1.85&&s.previousMatch>1.85&&Math.max(match,s.previousMatch)>2.25){s.yelpUntil=t+.38;s.yelp++}\n  if(match>2.25)s.yelp++\n")
    R(" const match=yelp53(a,s)\n"," s.hit=s.pair=s.yelp=0\n const match=yelp53(a,s)\n")
    R(" if(reason){s.until=t+.36;s.reason=reason}\n"," if(reason){s.until=t+.36;s.reason=reason}\n s.hit=reason||integrated?1:0;s.pair=reason==='pair'||integrated==='pair'?1:0\n")
    R("    if (!this.detected && (this.onT >= 1 || this.ridgeT>=.29)) this.detected = true;\n","""    if (this.ridges) { if (confirm105(this, t, { acoustic, hilo, glide, frac, cont: cont ?? 1, span: span || 1, veto: veto53 })) this.detected = true; else if (!this.detected) score = Math.min(score, .59);
      if (this.detected && this.ear105.z >= NET105.over) { this.offT = 0; score = Math.max(score, .62); } } // 모델이 사이렌답다고 하는 동안은 놓지 않는다
    else if (!this.detected && this.onT >= 1) this.detected = true;
""")
    return s
def play(s):
    """주행 재생에 잇기: 소리 묶음 받기, 두 귀로 듣기, 주행 중 바꾸기, 앱 알림음"""
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(s.count(a),a[:110]);s=s.replace(a,b)
    raw=(r/'bank.bin').read_bytes();z=zlib.compressobj(9,zlib.DEFLATED,-15);d=z.compress(raw)+z.flush()
    R("// Live presentation only. No scenario position participates in direction selection.\n","const data105=()=>'"+base64.b64encode(d).decode()+"'\n"+T('play.js').replace('__SIZE__',str(len(raw))).replace('__HEAD__',json.dumps(json.loads(T('bank.json')),separators=(',',':')))+"// Live presentation only. No scenario position participates in direction selection.\n")
    # 소리 묶음이 아직이면 길을 준비하는 동안 받는다. 끝내 못 받으면 환경음 없이 출발한다
    R("  try{\n    const iter=simulateSteps(scenario,srNow,place,","  const got105=sound105.load()\n  try{\n    const iter=simulateSteps(scenario,srNow,place,")
    R("        simObj=step.value;simObj.kind=key;","        await (clock102.hold?got105:Promise.race([got105,new Promise(z=>setTimeout(z,4000))]));if(id!==prepID)return false\n        simObj=step.value;simObj.kind=key;")
    R("mix = liveMix(L, ctl);\n","canc = $('optCancel').checked, amb = sound105.start(L, !canc), mix = liveMix(L, ctl, amb), cue105 = sound105.cues();\n  let rung105 = 0; // 앞 알림음이 끝나는 때. 겹치면 감지음만 울린다\n")
    R("  const canc = $('optCancel').checked, nl = [","  const nl = [")
    R("    const S = canc ? CL : mix.MIC; heardSig = S;\n","    const S = amb && sound105.S.ear ? mix.EAR : canc ? CL : mix.MIC; heardSig = S;\n")
    R("      const tE = mix.done / sr; ctl.set(","      if (amb && (k === 'aL' || k === 'aR')) amb.move(mix.done, k);\n      const tE = mix.done / sr; ctl.set(")
    R("    // pause: keep everything made so far and remember the point now being heard\n","""    sound(k) { amb && amb.set(k, sound105.level(k)); },
    // pause: keep everything made so far and remember the point now being heard
""")
    # 알림음은 아직 만들지 않은 다음 묶음부터 들어간다. 스피커로 나가는 때와 마이크에 다시 들어오는 때가 같다
    R("    if(cur)setDuck(cur.detected,cur);\n","""    if(cur)setDuck(cur.detected,cur);
    const cue=amb?cue105(cur,tNow):null;
    if(cue&&(cue==='detect'||mix.done>=rung105)){const i=mix.done+1,z=sound105.bank(cue);rung105=i+(z?z.n:0);amb.alert(cue,i,sound105.gain);if(useAudio&&z)try{const b=a.createBuffer(1,z.n,sr),q=a.createBufferSource(),v=a.createGain();b.copyToChannel(z.x,0);q.buffer=b;v.gain.value=sound105.gain*10*Math.pow(10,(ALERT105[cue]-120)/20)/z.a;q.connect(v);v.connect(speaker);q.start(t0+i/sr);srcs.push(q)}catch(e){}}
""")
    return s
def panel(s):
    """환경 설정에 소리 칸을 더한다"""
    def R(a,b,k=1):
        nonlocal s
        assert s.count(a)==k,(s.count(a),a[:110]);s=s.replace(a,b)
    R('<button aria-controls="road43">도로 환경</button></div>','<button aria-controls="road43">도로 환경</button><button aria-controls="sound43">주행 소리</button></div>')
    R('<p class="help">터널은 직선 도로에서만 적용됩니다.</p></div></section>\n','<p class="help">터널은 직선 도로에서만 적용됩니다.</p></div></section>\n'+T('panel.html'))
    R("scroll43.scrollHeight-2)active=2\n","scroll43.scrollHeight-2)active=shortcuts43.length-1\n")
    R('        </ul>\n      </details>\n','          <li>주행 소리, 방해음, 알림음, 라디오 음악 · 소리가 나는 원리를 계산해 직접 합성. 실제 녹음이 아니며, 크기는 견주기 위해 정한 값</li>\n          <li>동승자, 내비게이션, 라디오의 말소리 · 음성 합성 모델 Supertonic 3(Supertone, OpenRAIL-M)로 만든 기계 음성</li>\n          <li>사이렌 감지 모델이 배운 녹음 · ESC-10(K. J. Piczak, CC BY 3.0), Speech Commands(Google, CC BY 4.0), Navod-Lowe의 사이렌 분류 저장소(MIT). 녹음은 들어 있지 않음</li>\n        </ul>\n      </details>\n')
    i=s.rindex('</style>',0,s.index('<body'));s=s[:i]+T('panel.css')+s[i:]
    R("// ---- v11: road conditions (tunnel, a lorry in the next lane), drawn on the road too ----\n",T('panel.js')+"// ---- v11: road conditions (tunnel, a lorry in the next lane), drawn on the road too ----\n")
    return s
def apply(s):
    return panel(play(hear(mix(s))))
