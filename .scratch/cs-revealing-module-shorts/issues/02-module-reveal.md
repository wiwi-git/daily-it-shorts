# 02: STEP 2 모듈 패턴·노출 모듈

**What to build:** module과 reveal 장면을 대본 → 음성 → 화면까지 완성한다.

- module: 즉시 실행 함수 안의 `let balance`를 클로저가 붙잡는다. 공개 메서드는 반환 객체 안에 직접 정의하고, `withdraw`는 `this.deposit(-n)`으로 부른다. 결과 `700` / `undefined`. 처음 한 번 "즉시 실행 함수(IIFE)"로 풀어 쓴다. `.note`: 공개 메서드가 반환 객체 안에 흩어져 있고, 서로 부를 때 `this`가 필요하다
- reveal: 세 함수를 모두 비공개로 정의하고 `return { deposit, withdraw, balance: getBalance }`로 공개한다. `withdraw`는 `this` 없이 `deposit(-n)`을 부른다. `account.balance()` → `700`. 핵심: 공개 목록이 한곳에 모이고, 이름을 바꿔 공개할 수 있다
- reveal은 20줄로 가장 빽빽하다. `sm`으로 넣고, 넘치면 스펙의 대안(함수 본문 한 줄로)을 쓴다. 장면 수는 그대로

**Blocked by:** 01

**Status:** resolved

- [x] module·reveal 예제가 `jsrun`으로 실행·대조되고, 기대 결과를 일부러 틀리게 바꾸면 빌드가 멈춘다
- [x] 금액 색(1000 k1 · 300 k2 · 700 k3)이 01과 같다
- [x] 화면에 없는 함수·이름을 나레이션이 부르지 않는다
- [x] reveal 장면을 390px 폭으로 줄여 모바일에서 읽히는지 확인했다
- [x] HyperFrames check에서 두 장면의 겹침·넘침이 없다
- [x] 코드 한 줄 33자 이하

## Comments
- 2026-12-07 구현·빌드 대조·검증 완료.
