# 03: STEP 3 함정 — 값 복사·덮어쓰기

**What to build:** copy와 patch 장면을 대본 → 음성 → 화면까지 완성한다.

- copy: `return { deposit, balance }`처럼 원시값을 공개하면 반환하는 순간 0이 복사된다. 1000원을 입금해도 `account.balance` → `0`. `.note`: 바뀌는 값은 함수로 공개한다(`balance: getBalance`)
- patch: reveal의 `account` 정의를 출력 없는 `pre`로 넣는다. 바깥에서 `account.deposit`을 기록을 남기는 함수로 덮어쓴다. `account.deposit(1000)` → `기록: 1000원`, `account.withdraw(300)` 안의 `deposit(-300)`은 비공개 원본이라 기록이 없다. 잔액 `700`. `.warn`: 공개 함수를 덮어써도 모듈 안쪽에는 반영되지 않는다(Osmani 책이 꼽은 단점)

**Blocked by:** 02

**Status:** resolved

- [x] copy·patch 예제가 `jsrun`으로 실행·대조되고, 기대 결과를 일부러 틀리게 바꾸면 빌드가 멈춘다
- [x] patch의 `pre`가 reveal 장면의 `account` 정의와 글자 하나 다르지 않다
- [x] `pre`에 출력하는 코드가 없다
- [x] patch 장면을 390px 폭으로 줄여 모바일에서 읽히는지 확인했다
- [x] HyperFrames check에서 두 장면의 겹침·넘침이 없다
- [x] 코드 한 줄 33자 이하

## Comments
- 2026-12-07 구현·빌드 대조·검증 완료.
