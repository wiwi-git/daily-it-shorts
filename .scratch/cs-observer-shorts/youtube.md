# 유튜브 업로드: CS 옵저버 패턴

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈".

## 제목

```
CS: 옵저버 패턴 | 자바스크립트 · 자바 · 발행-구독과 다른 점 #shorts
```

## 설명

```
CS, 옵저버 패턴! 한 객체의 상태가 바뀌면 의존하는 객체들에게 자동으로 알리는 행위 패턴을, 유튜브 채널 예제와 자바스크립트·자바로 알아봐요. Node.js의 EventEmitter, 자바 Observable이 권장 중단된 이유, 발행-구독(펍섭)과의 차이도 정리해요.

📌 오늘 배우는 것
0. 옵저버 패턴(Observer) = 객체 사이에 일대다 의존 관계를 정의해, 한 객체의 상태가 바뀌면 의존하는 객체들이 자동으로 알림을 받게 하는 패턴. GoF(1994)의 행위 패턴
1. 문제: upload()가 앱 알림·메일·통계를 직접 하나하나 부르면, 알릴 곳이 바뀔 때마다 upload()를 고쳐야 함
2. 구현: 서브젝트(관찰 대상) Channel이 옵저버 목록을 쥐고 subscribe·unsubscribe, upload() 때 각 옵저버의 update()를 호출. 자바는 Observer 인터페이스 + 람다
3. 디스코드 추가·메일 해제에도 Channel은 0줄 수정 (개방-폐쇄 원칙)
4. Node.js EventEmitter: on으로 등록한 리스너가 옵저버, emit은 등록 순서대로 동기 호출. 한 이벤트에 리스너가 기본 10개를 넘으면 MaxListenersExceededWarning(막지는 않고 경고만) → 다 쓴 리스너는 off
5. 자바 java.util.Observable(과 Observer 인터페이스)은 Java 9부터 권장 중단(deprecated, 삭제는 아님). 대안: java.beans · java.util.concurrent · Flow API
   옵저버 vs 발행-구독: 옵저버는 서브젝트가 직접 부르고, 발행-구독은 중간 브로커가 토픽으로 이어 줘서 서로를 몰라요

✅ 영상 속 예제는 모두 실제로 실행해서 확인한 결과예요 (Node.js v24.11.1 · OpenJDK 25)
📚 근거: Node.js 공식 문서(events) · Java SE 21 API 문서(java.util.Observable) · Redis 공식 문서(Pub/Sub) · GoF 『Design Patterns』

#CS #디자인패턴 #옵저버패턴 #자바스크립트 #자바 #nodejs #shorts
```

## 썸네일

`output/cs-observer-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-observer-shorts-thumb.png" "file://$PWD/cs-observer-shorts/thumbnail.html"
```
