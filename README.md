# 도플러 (Doppler)

[![Docs](https://img.shields.io/badge/Docs-GitHub_Pages-1d1d1f?style=flat-square&logo=github&logoColor=white)](https://miingijang.github.io/doppler/)
[![Tests](https://img.shields.io/github/actions/workflow/status/MIINGIJANG/doppler/test.yml?style=flat-square&label=tests)](https://github.com/MIINGIJANG/doppler/actions/workflows/test.yml)

도플러는 긴급차량 사이렌을 소리로 감지하는 앱을 시험해 보는 3D 브라우저 주행 시뮬레이터예요. 편도 3차선 도로에서 구급차가 출발하는 차선과 속도, 사이렌 종류, 창문, 음악을 고르고 출발하면 다가오는지와 어느 방향인지가 실시간으로 바뀌어요. 소리 분석 그래프와 160개 상황 성능 평가도 함께 볼 수 있어요. 교육·실험용이며 실제 주행 판단에 사용하면 안 돼요.

**자세한 내용은 [프로젝트 개요 문서](docs/overview.md)를 참고하세요.**

<img src="docs/assets/demo-iphone.webp" width="560">

## 2026-12-27 개발 브랜치

[인수인계와 빌드 방법](CLAUDE.md) · [주행 화면](work/qa101/drive.jpg) · [통합 검사](work/qa73/verify.sh)

주행 소리를 넣었어요. 엔진, 노면, 바람, 비, 옆 차 소리가 속도와 창문, 차의 위치에 맞춰 나오고, 그 소리가 감지기가 듣는 신호에도 섞여요. 환경 설정의 '주행 소리'에서 하나씩 켜고 끄거나 음량을 바꿀 수 있어요. [만든 방법](work/sound105/METHODS.md) · [감지 비교 결과](outputs/Doppler-105.md)

배경을 대구 거리로 바꿨어요. 히말라야시다가 늘어선 큰길, 층마다 간판이 달린 상가, 길 위를 지나는 모노레일, 분지를 두른 산이 있고, 밤에는 젖은 길에 가게 불빛이 비쳐요.

승용차를 다시 만들고 구급차와 버스 같은 큰 차에 실내를 넣었어요. 도로와 건물이 산 능선까지 이어지고, 밤에는 길 끝까지 불빛이 보여요.

주행 장면을 실사에 가깝게 바꿨어요. 실제 하늘 사진의 빛을 쓰고, 차 도장과 유리에 거리가 비치며, 도로에는 금과 닳은 차선이, 나무에는 가지와 잎이 있어요. 기기가 버거워하면 화질을 스스로 낮춰요.

낮은 시점에서 거리와 차 실내가 보이도록 장면을 다시 만들었고, 경고 빛은 사이렌이 들리는 쪽에만 켜져요. 어두운 화면을 켜면 거리도 밤이 되고, 휴대폰을 가로로 눕히면 장면과 결과가 나란히 보여요.

차량 8종과 건물, 나무, 가로 시설을 Blender로 새로 만들고 하늘과 빛을 바꿨어요. 휴대폰 첫 화면에서 도로 장면, 감지 결과, 재생 버튼이 함께 보이도록 화면을 다시 짰어요.

<img src="work/qa101/start.jpg" width="240"> <img src="work/qa101/drive.jpg" width="240"> <img src="work/qa101/dark.jpg" width="240">

카메라와 터널 조명, 내비게이션, 교통 흐름, 구급차 양보, 경고 재확인도 함께 업데이트했어요.

## 이전 개발 기록 (2026-12-21)

고가도로·터널·교차로 장면, 조명, 경로 표현과 차량 감속·재출발 및 브레이크등을 개선했어요. 실행본과 개발 소스, 검증 기록을 함께 갱신했습니다.

## 시작하기

> [!NOTE]
> 설치가 필요 없어요. `Doppler-v24-3D.html` 파일 하나로 돌아가서 브라우저로 열기만 하면 돼요.

1. 저장소를 내려받으세요:

```bash
git clone --branch codex/doppler-claude-20261227 https://github.com/MIINGIJANG/doppler.git
```

2. 브라우저로 여세요:

**MacOS:**

```bash
open doppler/Doppler-v24-3D.html
```

**Windows:**

```bash
start doppler\Doppler-v24-3D.html
```

3. **주행 시작**을 누르세요. 마이크 기능을 시험하려면 이 폴더에서 `python3 -m http.server 8000`을 실행한 뒤 localhost로 여세요.

개발 원본으로 다시 빌드하는 방법은 [다시 빌드하기](docs/overview.md#3-다시-빌드하기)를 참고하세요.

## 문서

시뮬레이터 구성, 폴더 구조, 다시 빌드하는 방법, 한계와 출처는 [프로젝트 개요](docs/overview.md)에 정리돼 있어요.

## 버그 제보

문제를 발견하면 [GitHub 이슈](https://github.com/MIINGIJANG/doppler/issues)로 알려주세요. 어떤 시나리오에서 무엇을 했는지와 사용한 브라우저, 기기를 함께 적어주시면 빨리 고칠 수 있어요.

## 데이터 수집, 사용, 보관

도플러는 사용자의 정보를 모으지 않아요.

### 데이터를 쓰는 방식

로그인도, 서버도 없어요. 소리 분석은 모두 브라우저 안에서 일어나고, 마이크는 사용자가 마이크 기능을 켜고 허용했을 때만 써요. 화면 설정만 브라우저 저장소(localStorage)에 남겨요.

### 개인정보 보호

시뮬레이터가 소리나 설정을 외부로 보내지 않아요. 글꼴(Pretendard)만 CDN에서 불러오기 때문에 페이지를 열 때 해당 서버에 글꼴 요청이 가요. 브라우저 저장소의 설정은 사이트 데이터를 지우면 함께 지워져요.

## 소개

긴급차량 사이렌을 소리로 감지하는 앱을 시험하는 3D 브라우저 주행 시뮬레이터. HTML, CSS, JavaScript(three.js, Web Audio)로 만들었어요.

- 문서: [프로젝트 개요](docs/overview.md)
- 개발: 장민기 (min030415y11@icloud.com)
