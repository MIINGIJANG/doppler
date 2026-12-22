from pathlib import Path
import csv,hashlib,json,math
d=Path('work/extract52')
plan=json.loads((d/'plan.json').read_text())
rows=plan['rows']
def digest(data):return hashlib.sha256(data).hexdigest()
for line in (d/'locked').read_text().splitlines():
 h,file=line.split()
 assert digest(Path(file).read_bytes())==h
old=[x for name in ('plan','extra') for x in json.loads(Path('work/hold51/'+name+'.json').read_text())['rows']]
assert len(set(x['seed'] for x in old+rows))==680
prev={json.loads(p.read_text())['sig'] for p in Path('work/hold51/rows').glob('*.json')}
hashes=[digest(Path(f).read_text().split('<script>\n{')[1].split('const $ = (id)')[0].encode()) for f in plan['versions']]
assert len(set(hashes))==2
finalhash=digest((d/'candidate.html').read_text().split('<script>\n{')[1].split('const $ = (id)')[0].encode())
for x in rows:
 y=json.loads((d/'rows'/f"{x['id']}.json").read_text())
 assert y['id']==x['id'] and y['hashes']==hashes and y['sig'] not in prev
 z=json.loads((d/'final'/f"{x['id']}.json").read_text())
 assert z['hashes']==[finalhash] and z['sig']==y['sig'] and z['dur']==y['dur']
 x.update(duration=y['dur'],before_s=y['times'][0],after_s=z['times'][0],sha256_LR=y['sig'])
assert len(set(x['sha256_LR'] for x in rows))==340
with open('outputs/Doppler-52.csv','w',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def ci(k,n):
 z=1.96;m=k/n;a=m+z*z/(2*n);b=z*math.sqrt(m*(1-m)/n+z*z/(4*n*n));c=1+z*z/n
 return f'{max(0,(a-b)/c)*100:.1f}~{min(1,(a+b)/c)*100:.1f}%'
out=['# 도플러 약한 사이렌 감지 검증','','기존 통합본과 새 분석기를 340개의 새 합성 주행에서 비교했다. 음향 시뮬레이터와 입력은 같게 유지했다. 이전 340개 주행과 난수 시드 및 스테레오 입력 해시가 모두 다르다.','','|조건|건수|기존|수정|수정 후 95% 구간|추가 / 소실|양측 p|','|---|---:|---:|---:|---:|---:|---:|']
for label,l,h in [('무작위 감지',0,120),('웨일',0,80),('옐프',80,100),('하이로',100,120),('무작위 오경보',120,240),('고가 사이렌 끔',120,180),('경적',180,210),('교통 소음',210,240),('기본 설정 웨일 별도',240,340)]:
 pairs=[(x['before_s']!=None,x['after_s']!=None) for x in rows[l:h]]
 n=len(pairs);a=sum(i for i,j in pairs);b=sum(j for i,j in pairs)
 up=pairs.count((False,True));down=pairs.count((True,False));k=up+down
 p=min(1,2*sum(math.comb(k,j) for j in range(min(up,down)+1))/2**k)
 out.append(f'|{label}|{n}|{a} ({100*a/n:.1f}%)|{b} ({100*b/n:.1f}%)|{ci(b,n)}|{up} / {down}|{p:.3g}|')
print('\n'.join(out[6:]))
out+=['','## 해석과 한계','',
'한 주행에서 한 번이라도 감지하면 양성으로 집계했다. 접근 전 경보 여부와 방향 정확도는 별도 지표다. 고가도로 방향 보류는 유지했다. 추가와 소실은 같은 입력에서 양성 판정이 새로 생기거나 사라진 횟수다. 양측 정확 McNemar 검정과 Wilson 근사 구간을 사용했다. 주 비교는 무작위 감지와 오경보이고 세부 유형은 탐색용이다.',
'',
'기본 설정은 60/80 km/h, 웨일, 트럭 없음, 기존 기본 음량과 주기로 시드만 바꿨다. 무작위 주행은 내 차 45~85 km/h, 긴급차량 60~105 km/h, 기준 음량 97~103 dB, 주파수 배율 0.94~1.06, 주기 속도 배율 0.9~1.1에 차체 움직임과 트럭 유무를 섞었다. 전부 창문 닫힘, 전후 마이크 2개, 22,050 Hz, 교통 켬, 음악 끔이다. 대조군 120개 중 고가도로 60개, 일반 도로 60개다.',
'',
'이전 데이터로 개발한 다중 시간창 분석기는 주변 주파수 대비 에너지를 음높이 경로별로 누적한다. 고정음 대비 차이, 변화 지속성, 두 음의 반복 전환을 검사한다. 판정에 시나리오 종류나 차량 위치를 넣지 않았다. 첫 후보는 과거 창문 열림 경적 시험 4946에서 오경보를 냈다. 이 때문에 새 표본의 결과를 읽기 전에 단방향 증거만으로 웨일을 판정하는 분기를 제거하고 최종 후보를 고정했다. 새 표본은 최종 후보와 기존 버전 비교에만 사용했다.',
'',
'별도 스트레스 시험에서 5초간 음높이가 일정하게 바뀌는 단일음 6개 중 5개가 두 버전 모두 오경보를 냈다. 변화율은 +100, +240, +350, +420, +500, −400 Hz/s였고 +100만 무경보였다. 합성 교통 대조군과 합산하지 않았다. 무음 등 기존 음향 대조군 9개에서는 수정 후 오경보가 없었다. 같은 합성기 내 결과이며 실차, 음악 혼합, 실제 마이크 일반화는 미검증이다.',
'',
'CSV의 pos는 사이렌 유무이며 before_s와 after_s는 첫 감지 초다. 빈칸은 미감지다. sha256_LR은 두 입력 채널 해시를 연결한 값이다.','','## 재현 기록','']+['- '+l for l in (d/'locked').read_text().splitlines()]
Path('outputs/Doppler-52.md').write_text('\n'.join(out)+'\n')
