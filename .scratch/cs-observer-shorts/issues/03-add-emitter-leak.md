# 03: STEP 3 추가·해제 + STEP 4 EventEmitter·리스너 누수

**What to build:** add, emitter, leak 세 장면을 대본 → 음성 → 화면까지 완성한다.

- add: 02의 `Channel`과 옵저버 객체를 보이지 않는 앞 코드로 넣고, 디스코드 알림을 `subscribe`, 메일을 `unsubscribe`한 뒤 `upload`. `Channel`은 0줄 수정임을 보여 준다(개방-폐쇄 원칙, 풀이 한 번 더). 디스코드는 새로 들어온 대상으로 주황 강조
- emitter: `new EventEmitter()`, `on('upload', …)` 두 개, `emit('upload', '옵저버 패턴')`, 이어서 `console.log('끝')`. 메모 "등록한 순서대로, 동기로 호출"(Node 공식 문서 `emitter.emit`). `on`에 넘긴 함수가 리스너 = 옵저버 역할
- leak: `openPage()`가 `on`만 하고 `off`를 안 하는 코드를 11번 호출 → 리스너 수 `11`과 `MaxListenersExceededWarning`. 이어서 `off`로 고친 버전 → `1`. 경고는 stderr로 나가므로 보이지 않는 앞 코드에 `process.on('warning', w => console.log(w.name))`를 넣는다(경고는 카운트 줄 다음에 출력된다). 나레이션은 "기본 10개를 넘으면 막지는 않고 경고만 낸다"(공식 문서 `events.defaultMaxListeners`)

**Blocked by:** 02

**Status:** resolved

- [x] add가 `앱 알림: 옵저버 패턴` / `통계: 옵저버 패턴` / `디스코드: 옵저버 패턴`으로 실행·대조된다(메일 없음)
- [x] emitter가 `앱 알림: 옵저버 패턴` / `메일: 옵저버 패턴` / `끝`으로 실행·대조된다
- [x] leak 누수 버전이 `11` / `MaxListenersExceededWarning`, 고친 버전이 `0`으로(아래 Comments) 실행·대조된다
- [x] 나레이션이 "11개부터 막힌다"처럼 문서와 다른 말을 하지 않는다
- [x] 화면의 코드를 따라 치면(보이지 않는 앞 코드 포함) 같은 결과가 나오고, 예제 기록에 앞 코드까지 남는다
- [x] 코드 한 줄 33자 이하

## Comments

- 2026-12-03 구현·빌드 대조 완료. 누수 고친 버전은 열고 닫기를 11번 반복해 리스너 0개(스펙 초안의 1개 대신)로 바꿨다 — 경고 없음을 더 분명히 보여 주기 위해.
