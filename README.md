# 도플러 · 주행 시뮬레이터

긴급차량 사이렌 감지를 살펴보는 3D 브라우저 시뮬레이터입니다. 현재 Codex 통합본의 HTML·CSS·JavaScript를 한 파일에 담았습니다.

`Doppler-v24-3D.html`을 브라우저에서 엽니다. 마이크 기능을 시험할 때는 이 디렉터리에서 `python3 -m http.server 8000`을 실행한 뒤 localhost에서 엽니다.

교육·실험용이며 실제 주행 판단에 사용하지 마세요.

## 개발 원본과 다시 빌드하기

- `outputs/`: 실행본·이전 데모와 Clay, Pearl, Rescue 모델의 Blender 원본, GLB 및 이미지.
- `work/`: 초기 기획과 HTML, UI·3D 변경 코드, 빌드·테스트 스크립트 및 시뮬레이션 사례.

저장소 루트에서 Python 3으로 통합본을 빌드합니다. Node.js가 있으면 이어서 구문과 주요 설정 보존을 검사할 수 있습니다.

```sh
python3 work/v26/build.py
cmp work/v26/v26.html Doppler-v24-3D.html
python3 work/polish37/check.py Doppler-v24-3D.html
```

브라우저 프로필·캐시, 로그, 원시 음원·대용량 중간 데이터, 비공개 발표·배포 기록은 포함하지 않았습니다. 이전 자산·검증 스크립트 일부에는 별도 도구나 테스트 입력이 필요합니다. 현재 시뮬레이터의 참고 자료와 크레딧은 HTML 안에 있습니다.
