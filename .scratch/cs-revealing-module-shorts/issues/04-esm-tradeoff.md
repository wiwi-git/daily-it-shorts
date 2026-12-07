# 04: STEP 4 ES 모듈 + STEP 5 장단점

**What to build:** esm과 tradeoff 장면을 대본 → 음성 → 화면까지 완성한다.

- esm: 파일 두 개(`account.js`, `main.js`)를 `jsfiles`로 ES 모듈로 실행한다. `account.js`가 `export { deposit, balance }`로 공개하고, `main.js`가 `import`한 뒤 1000원을 입금하면 `balance` → `1000`. `.note`: `export`는 실시간 바인딩이라 값 복사 함정이 없다. `export { deposit as add }`처럼 이름을 바꿔 공개할 수도 있다. "ES 모듈이 노출 모듈 패턴에서 나왔다"고 단정하지 않는다
- tradeoff: `.vs` 카드 두 장. 장점(공개 목록이 한곳에 모여 읽기 쉽다 / 안쪽에서 `this` 없이 서로 부른다 / 이름을 바꿔 공개할 수 있다), 단점(덮어써도 안쪽에 반영되지 않는다 / 비공개 함수는 따로 테스트하기 어렵다 / 즉시 실행 함수는 계좌를 하나만 만든다). 단정 표현 금지. 실행하지 않는다

**Blocked by:** 01

**Status:** resolved

- [x] esm 예제가 `jsfiles`로 실행·대조되고, 기대 결과를 일부러 틀리게 바꾸면 빌드가 멈춘다
- [x] 실시간 바인딩 설명이 MDN `import` 문서와 어긋나지 않는다
- [x] 화면에 없는 이름을 나레이션이 부르지 않는다
- [x] HyperFrames check에서 두 장면의 겹침·넘침이 없다
- [x] 코드 한 줄 33자 이하

## Comments
- 2026-12-07 구현·빌드 대조·검증 완료.
