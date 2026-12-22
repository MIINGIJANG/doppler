from pathlib import Path
import json,csv,math,hashlib
p=Path('work/yelp54')
def load(f):return json.loads(f.read_text())
def digest(data):return hashlib.sha256(data).hexdigest()
for line in (p/'locked').read_text().splitlines():
 h,name=line.split()
 assert digest((p/name).read_bytes())==h
prev=[Path('work/hold51'),Path('work/extract52'),Path('work/yelp53')]
known=set()
for f in [d/'plan.json' for d in prev]+[prev[0]/'extra.json']:
 known.update(x['seed'] for x in load(f)['rows'])
sigs={load(f)['sig'] for d in prev for f in (d/'rows').glob('*.json')}
hashes=[digest((p/f).read_text().split('<script>\n{')[1].split('const $ = (id)')[0].encode()) for f in ['before.html','ready.html']]
rows=load(p/'plan.json')['rows']
assert len({x['seed'] for x in rows}-known)==300
for x in rows:
 a=load(p/'rows'/f"{x['id']}.json")
 assert a['id']==x['id'] and a['hashes']==hashes and a['sig'] not in sigs
 x.update(duration=a['dur'],before_s=a['times'][0],after_s=a['times'][1],sha256_LR=a['sig'])
assert len(set(x['sha256_LR'] for x in rows))==300
with open('outputs/Doppler-54.csv','w',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for x in rows for k in x)))
 w.writeheader();w.writerows(rows)
def ci(k,n):
 z=1.96;m=k/n;a=m+z*z/(2*n);b=z*math.sqrt(m*(1-m)/n+z*z/(4*n*n));c=1+z*z/n
 return f'{max(0,(a-b)/c)*100:.1f}~{min(1,(a+b)/c)*100:.1f}%'
out=['# 도플러 옐프 감지와 단일음 오경보 검증','','새 조건 300개에서 같은 입력 복사본으로 두 버전을 비교했다. 이전 세 검증의 980개 시드 및 입력 해시와 중복되지 않았다. 아래 합계 행은 세부 행을 포함한다.','','|조건|건수|기존|후보|후보 95% 구간|추가 / 소실|양측 p|','|---|---:|---:|---:|---:|---:|---:|']
for label,l,h in [('옐프',0,80),('웨일',80,100),('하이로',100,120),('사이렌 합계',0,120),('고가도로 사이렌 끔',120,160),('경적',160,180),('교통 소음',180,200),('교통 대조군 합계',120,200),('고정 단일음',200,220),('변화 단일음',220,300),('단일음 합계',200,300)]:
 pairs=[(x['before_s']!=None,x['after_s']!=None) for x in rows[l:h]]
 n=len(pairs);a=sum(i for i,j in pairs);b=sum(j for i,j in pairs)
 up=pairs.count((False,True));down=pairs.count((True,False));k=up+down
 pv=min(1,2*sum(math.comb(k,j) for j in range(min(up,down)+1))/2**k)
 out.append(f'|{label}|{n}|{a} ({100*a/n:.1f}%)|{b} ({100*b/n:.1f}%)|{ci(b,n)}|{up} / {down}|{pv:.3g}|')
out.append('|오경보 합계|180|'+str(sum(x['before_s']!=None for x in rows[120:]))+'|'+str(sum(x['after_s']!=None for x in rows[120:]))+'|'+ci(sum(x['after_s']!=None for x in rows[120:]),180)+'|–|–|')
print('\n'.join(out[6:]))
out+=['','## 해석과 한계','',
'한 번이라도 감지하면 양성이다. 사이렌 조건에서는 감지율, 나머지 조건에서는 오경보율이다. 감지 시점과 방향 정확도는 이 비율로 판단할 수 없다. 추가와 소실은 동일 입력에서 양성으로 바뀐 횟수와 음성으로 바뀐 횟수다. 주 비교는 옐프의 양측 정확 McNemar 검정과 대조군 180건의 추가 오경보 여부다. 추가 오경보가 없더라도 실제 오경보율이 같다는 증명은 아니다. 나머지는 탐색용이다. 구간은 Wilson 95% 근사치다.',
'',
'창문 닫힘, 22,050 Hz, 전후 두 마이크, 음악 끔, 교통 켬. 고가도로에서 내 차 45~85 km/h, 긴급차량 60~105 km/h, 기준 음량 97~103 dB, 음높이 배율 0.94~1.06, 주기 속도 배율 0.9~1.1을 썼다. 경적과 일반 소음은 일반 도로다. 단일음은 2.35~5초, 신호대잡음비 12·24·36·60 dB, 고정음 또는 370~640 Hz와 1550~1980 Hz 사이를 선형으로 오르내리는 단방향 시험 신호다. 실제 도로나 음악 혼합 조건으로 일반화할 수 없다.',
'',
'기존 경로에 주파수별 배경 에너지를 추정하는 보조 경로를 추가했다. 직전 분석 시점과 위상이 이어지는 경로를 가중하고 연속된 두 시점에서 강한 경우만 인정한다. 옐프는 각 채널의 빠른 주파수 변화를 보정한 뒤 상승과 하강의 반복을 비교했다. 단일음은 한 주파수 대역에 에너지가 집중되고 일정하거나 직선으로 변하는 경우 추가 검사를 적용했다. 판정에 시나리오명이나 차량 위치는 쓰지 않았다. 새 목록과 코드는 결과 집계 전에 고정했다.',
'',
'CSV의 pos는 사이렌 유무, before_s와 after_s는 첫 감지 초이며 빈칸은 미감지다. sha256_LR은 두 채널 해시다. 대조군의 사이렌 설정은 비활성이다.','','## 재현 기록','']+['- '+l for l in (p/'locked').read_text().splitlines()]
Path('outputs/Doppler-54.md').write_text('\n'.join(out)+'\n')
