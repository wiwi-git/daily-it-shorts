# 03: STEP 2 main에서는 못 잡아요 + STEP 3 스레드 안에서 잡기

**What to build:** `start`·`join`을 `main`의 `try-catch`로 감싸도 `main이 잡음`이 안 나오는 것, 람다 안 `try-catch`로 고치면 `서준 점수 오류: 120`이 나오고 stderr가 비는 것을 보여 준다. `setUncaughtExceptionHandler`는 메모만.

자세한 결정은 [../spec.md](../spec.md).

**Blocked by:** 02

**Status:** resolved

- [x] trap: stdout에 `main이 잡음` 없음, stderr 같은 오류
- [x] inside: stderr 비어 있음, 출력 순서는 앞 두 줄 무관
- [x] 이유 문장이 정확하다(try-catch는 자기 스레드에서 난 예외만)

## Comments

- 구현·검증 완료. 독립 검토 반영 내용은 [../review.md](../review.md).
