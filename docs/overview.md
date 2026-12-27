# 도플러 프로젝트 개요

시뮬레이터의 동작, 구조, 다시 빌드하는 방법, 검증 범위를 정리한 문서예요. 처음 쓰는 방법은 [README](../README.md)를 보세요.

| 항목 | 내용 |
| --- | --- |
| Name | 장민기 |
| E-mail | min030415y11@icloud.com |

---

# Revision history

| Revision date <img width="10%"> | Version # <img width="10%"> | Description <img width="10%"> | Author <img width="10%"> |
| --- | --- | --- | --- |
| 2026년 12월 27일 일요일 <img height="50"> | v1.6 (개발판 79) | 대구 거리: 한국식 상가와 아파트, 히말라야시다, 모노레일, 산자락 불빛, 젖은 밤길 | 장민기 |
| 2026년 12월 27일 일요일 <img height="50"> | v1.5 (개발판 78) | 승용차 차체와 큰 차 실내, 길 끝까지 이어지는 도시, 산 능선, 터널·고가 재질 | 장민기 |
| 2026년 12월 27일 일요일 <img height="50"> | v1.4 (개발판 77) | 실제 하늘 사진과 구운 재질, 반사, 나무, 자동 화질 조절 | 장민기 |
| 2026년 12월 27일 일요일 <img height="50"> | v1.3 (개발판 76) | 낮은 시점, 차 실내와 유리, 밤 장면, 방향별 경고 빛, 가로 화면 | 장민기 |
| 2026년 12월 27일 일요일 <img height="50"> | v1.2 (개발판 75) | Blender 차량·거리 모델, 화면 구성 전면 개편 | 장민기 |
| 2026년 12월 21일 월요일 <img height="50"> | v1.1 (개발판 64) | 장면·조명·교통 움직임 개선 | 장민기 |
| 2026년 12월 17일 목요일 <img height="50"> | v1.0 | 소스코드 공개 · 문서 정리 | 장민기 |

---

## 1. 프로젝트 개요

도플러는 긴급차량 사이렌을 휴대폰 마이크 소리로 감지하고, 다가오는지와 어느 방향인지 알려 주는 앱 프로토타입을 시험하는 3D 브라우저 시뮬레이터입니다. 편도 3차선 도로에서 구급차 출발 차선, 속도, 사이렌 종류, 창문, 음악을 고르고 출발하면 감지 상태와 방향별 확률이 실시간으로 바뀝니다. 소리 분석 그래프와 160개 상황 성능 평가도 함께 있습니다.

| 항목 | 내용 |
|------|------|
| 실행본 | `Doppler-v24-3D.html` (HTML·CSS·JavaScript 한 파일, 약 11MB) |
| 3D | three.js (MIT)를 파일 안에 포함 |
| 하늘 사진 | Poly Haven의 Blouberg Sunrise 2, Venice Sunset (CC0) |
| 소리 분석 | FFT 기반 분석기와 차 안 마이크 2개 패턴 모델 (브라우저 안에서 실행) |
| 빌드 | Python 3 (`work/v26/build.py`), 검사는 `work/motion64/test.cjs` |
| 테스트 | 통합본 재빌드 일치 확인 + 구문·설정 검사 (GitHub Actions) |
| 서버 · 로그인 | 없음 |

---

## 2. 폴더 구조

| 경로 | 내용 |
|------|------|
| `Doppler-v24-3D.html` | 현재 실행본 |
| `outputs/` | 현재 모델 원본(Road-75), 이전 데모와 Clay, Pearl, Rescue 모델의 Blender 원본, GLB, 이미지 |
| `work/` | 초기 기획, HTML, UI·3D 변경 코드, 빌드·테스트 스크립트, 시뮬레이션 사례 |
| `docs/` | 소개 페이지와 이미지 |

---

## 3. 다시 빌드하기

저장소 루트에서 실행합니다. Node.js가 있으면 이어서 구문과 주요 설정 보존을 검사할 수 있습니다.

```sh
python3 work/v26/build.py
cmp work/v26/v26.html Doppler-v24-3D.html
node work/motion64/test.cjs Doppler-v24-3D.html
node work/motion64/brake.mjs Doppler-v24-3D.html
```

브라우저 프로필·캐시, 로그, 원시 음원·대용량 중간 데이터, 비공개 발표·배포 기록은 포함하지 않았습니다. 이전 자산·검증 스크립트 일부에는 별도 도구나 테스트 입력이 필요합니다.

---

## 4. 한계와 출처

- 실차 검증은 하지 않았고 시뮬레이션 결과입니다. 교육·실험용이며 실제 주행 판단에 사용하지 마세요.
- 차량, 건물, 나무, 가로 시설 모델은 Blender(Python 코드, `work/model75`)로 직접 만들었습니다. 이전 개발판의 구급차(`outputs/Rescue*`)는 Tripo H2.5로 만든 참고 모델을 재구성한 것입니다.
- 차량과 간판의 글자는 Pretendard (SIL Open Font License 1.1)입니다.
- 차내 합성 소음 레벨에는 CAVEMOVE (Nikolaos Stefanakis 외) 평균값을 반영했고, 해당 데이터는 CC BY 4.0입니다.
- 3D 렌더링에는 three.js (MIT License)를 포함합니다. 참고 자료와 크레딧은 HTML 안 "출처·라이선스"에도 있습니다.
