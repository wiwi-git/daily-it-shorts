# 01: 골격 + 대본 + 도입 + STEP 1 volatile로는 못 막아요

**What to build:** 27편에서 복사해 `java-concurrent-map-shorts`를 만들고 전체 대본을 쓴다. 도입(23·25편 카드)과 STEP 1(`static volatile int count` + `inc()`, 결과 예시 `14106`, 메모 volatile = 보이게 · 한 번에 X)을 완성한다.

자세한 결정은 [../spec.md](../spec.md).

**Blocked by:** 없음

**Status:** resolved

- [x] vol 예제 20회: 매번 ≤ 20000, 한 번 이상 < 20000
- [x] `volatile` 설명이 25편 표현과 맞고 과장 없음
- [x] 코드 33자 이하, 자막·하단 300px과 겹치지 않음

## Comments

- 구현·검증 완료. 독립 검토 반영 내용은 [../review.md](../review.md).
