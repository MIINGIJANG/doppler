from pathlib import Path
import math,hashlib,csv,json,re
d=Path('work/hold51')
plan=json.loads((d/'plan.json').read_text())
extra=json.loads((d/'extra.json').read_text())
assert hashlib.sha256((d/'extra.json').read_bytes()).hexdigest()=='a5d8294ee95ae426bd7bc8d82f2ce96d649e3db99f7cd2d10b9e1afb5eba3a49'
rows=plan['rows']+extra['rows']
assert hashlib.sha256((d/'plan.json').read_bytes()).hexdigest()=='82860b7fabbee1d45cb7f5900829a23995dcba885c5606225aaa74baccd8c07d'
known=set()
for p in [*Path('work/v26/data').glob('*.json'),Path('work/v26/overpass-holdout-cases.json')]:
 known.update(map(int,re.findall(r'"seed"\s*:\s*(\d+)',p.read_text())))
print('old seeds',len(known),'shared',sum(x['seed'] in known for x in rows))
hashes=[hashlib.sha256(Path(f).read_text().split('<script>\n{')[1].split('const $ = (id)')[0].encode()).hexdigest() for f in plan['versions']]
assert len(set(hashes))==3
assert len(rows)==len({r['seed'] for r in rows})==340
for x in rows:
 y=json.loads((d/'rows'/f"{x['id']}.json").read_text())
 assert x['id']==y['id'] and y['hashes']==hashes
 x.update(duration=y['dur'],**dict(zip(['original_s','previous_s','current_s'], y['times'])),input_sha256_LR=y['sig'])
assert len({r['input_sha256_LR'] for r in rows})==340
with open('outputs/Doppler-51.csv','w',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def interval(k,n):
 z=1.96;a=k/n+z*z/(2*n);b=z*math.sqrt(k/n*(1-k/n)/n+z*z/(4*n*n));c=1+z*z/n
 return f'{max(0,(a-b)/c)*100:.1f}~{min(1,(a+b)/c)*100:.1f}%'
def count(group,i):return sum(x[i]!=None for x in group)
keys=['original_s','previous_s','current_s']
def compare(group,i):
 a,b=keys[i],keys[-1]
 up=sum(x[a]==None and x[b]!=None for x in group)
 down=sum(x[a]!=None and x[b]==None for x in group)
 n=up+down
 p=min(1,2*sum(math.comb(n,j) for j in range(min(up,down)+1))/2**n)
 return f'{up} / {down} | {p:.5g}'
out=['# 창문을 닫은 고가도로에서의 감지 성능','',
'신규 합성 주행 240개를 실행했다. 한 주행에 한 번이라도 감지하면 양성으로 집계했다. 사이렌이 있는 주행에서는 감지율, 없는 주행에서는 오경보율이다. 접근 전 경보인지와 방향 정확도는 이 지표에 포함하지 않았다.','',
'|구분|주행 수|약한 신호 수정 전|직전 버전|현재 버전|현재 95% 구간|','|---|---:|---:|---:|---:|---:|']
for name,l,h in [('감지 전체',0,120),('웨일',0,80),('옐프',80,100),('하이로',100,120),('오경보 전체',120,240),('고가도로 사이렌 끔',120,180),('경적',180,210),('일반 교통 소음',210,240),('별도 기본 설정 웨일',240,340)]:
 g=rows[l:h];n=len(g);ks=[count(g,k) for k in keys]
 out.append(f'|{name}|{n}|'+''.join(f'{k} ({100*k/n:.1f}%)|' for k in ks)+interval(ks[-1],n)+'|')
out+=['','## 동일 음원에서 판정이 바뀐 수','','|비교|추가 감지 / 감지 소실|양측 정확 McNemar p값|','|---|---:|---:|']
for i,label in [(1,'직전 → 현재 (주 비교)'),(0,'최초 → 현재 (보조 비교)')]:
 for g,what in [(rows[:120],'감지'),(rows[120:240],'오경보')]:
  out.append(f'|{label} · {what}|{compare(g,i)}|')
out+=['','## 별도 탐색 검증','', '주 검증 도중 결과 차이를 확인해 기본 조건 100개를 별도 추가했다. CSV 241~340번에 해당한다. 내 차 60 km/h, 긴급차량 80 km/h, 웨일 100 dB, 기본 음높이와 속도, weave, 트럭 없음. 난수 시드만 새로 추출했고 알고리즘은 변경하지 않았다. 주 검증 240개와 합산하지 않았다.', '', '|비교|추가 감지 / 감지 소실|양측 정확 McNemar p값|','|---|---:|---:|']
for i,label in [(1,'직전 → 현재'),(0,'최초 → 현재')]:
 out.append(f'|{label}|{compare(rows[240:],i)}|')
print('\n'.join(line for line in out if line.startswith('|') and not line.startswith('|-')))
out+=['','95% 구간은 주행 단위 Wilson 근사치다. 층별 비율을 고정한 합성 표본이라 실제 도로의 발생률을 추정하지 않는다. 두 버전이 동일하게 판정한 경우 p값 1은 동등성의 증명이 아니다.','',
'## 재현 조건','','- 차량 속도 45~85 km/h, 긴급차량 속도 60~105 km/h, 기준 음량 97~103 dB, 음높이 배율 0.94~1.06, 주기 속도 배율 0.9~1.1. 차체 움직임과 트럭 유무도 무작위로 바꿨다.',
'- 창문 양쪽 닫힘, 전후 스테레오, 22,050 Hz, 교통 켬, 음악 끔. 각 주행의 입력을 한 번 생성하고 세 분석기에 각각 복사했다. 대조군 중 60개만 고가도로이며 나머지 60개는 일반 도로다.',
'- CSV에서 pos는 사이렌 유무, 시각 열은 첫 감지 초, 빈칸은 미감지다. 대조군의 siren 값은 비활성 설정이다. input_sha256_LR은 좌우 입력의 SHA-256을 순서대로 붙인 값이다.',
'- 무작위 목록은 실행 전에 고정했다. 이전에 조정한 6개 조건은 포함하지 않았다. 합성기 자체는 같으므로 실차 일반화는 별도로 확인해야 한다.','',
'분석 코드 SHA-256 순서','','\n'.join(f'- {k}  `{h}`' for k,h in zip(keys,hashes))]
Path('outputs/Doppler-51.md').write_text('\n'.join(out)+'\n')
