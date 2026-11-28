# 05: 썸네일

**What to build:** 25편과 같은 방식으로 26편 썸네일을 만든다. 빌드 스크립트가 `thumbnail.html`을 만들고 headless Chrome으로 `output/java-deadlock-shorts-thumb.png`(git 제외)를 만든다.

- 구성: "JAVA 입문 · 26편" → 큰 "<em>데드락</em>" → "서로 기다리다 멈춤" → 칩 `synchronized · 잠금 순서 · tryLock`
- 하단 300px 비움

**Blocked by:** 01

**Status:** resolved

- [x] PNG 1080×1920, `output/`에만 있음
- [x] 글자가 하단 300px 밖
- [x] 390px 폭에서 큰 제목이 읽힌다

## Comments

- 렌더링 명령(저장소 루트): `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/java-deadlock-shorts-thumb.png" "file://$PWD/java-deadlock-shorts/thumbnail.html"`
- PNG 1080×1920, 하단 300px 비어 있음 확인.
