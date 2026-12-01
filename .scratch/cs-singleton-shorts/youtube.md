# 유튜브 업로드: CS 싱글톤 패턴

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈".

## 제목

```
CS: 싱글톤 패턴 | 자바스크립트 · getInstance · new 함정 · 모듈 · 장단점 #shorts
```

## 설명

```
CS, 싱글톤 패턴! GoF 디자인 패턴의 생성 패턴, 싱글톤을 자바스크립트로 만들고 장단점까지 정리해요.

📌 오늘 배우는 것
0. 정의(두 부분): 클래스의 객체가 오직 하나임을 보장 + 전역 접근점 제공 (GoF, 1994)
1. static #instance + getInstance() → 두 번 불러도 같은 객체 (a === b → true)
2. ⚠️ 함정: new로 직접 만들면 객체가 하나 더 (false) · 자바는 private 생성자로 컴파일 오류
   → 생성자에서 기존 객체를 return하면 new도 같은 객체
3. 모듈 방식: 같은 경로의 모듈은 처음 import될 때 한 번만 실행 → export한 객체도 하나
4. 장점: 어디서나 같은 객체 하나 · 비싼 자원(연결)을 한 번만 생성
5. 단점: 전역 상태 · 테스트가 어려움 · 서버에서는 모든 요청이 같은 객체를 공유

💡 자바는 처음 부를 때 만드는 방식이면, 여러 스레드가 동시에 getInstance()를 불러 객체가 2개 생길 수 있어 synchronized 같은 처리가 필요해요. 자바스크립트는 기본적으로 한 스레드라, getInstance() 안에 await가 없으면 해당 없어요.

✅ 영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1 · 자바 비교는 OpenJDK 25.0.4.1)

#CS #디자인패턴 #싱글톤 #자바스크립트 #javascript #shorts
```

## 썸네일

`output/cs-singleton-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-singleton-shorts-thumb.png" "file://$PWD/cs-singleton-shorts/thumbnail.html"
```
