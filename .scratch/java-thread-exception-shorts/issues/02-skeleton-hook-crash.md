# 02: 골격 + 대본 + 도입 + STEP 1 그 스레드만 끝나요

**What to build:** 26편에서 복사해 `java-thread-exception-shorts`를 만들고 전체 대본을 쓴다. 도입(`checkScore` 코드 + 경고)과 STEP 1(민수 85·서준 120 스레드 두 개, stdout 상자 + 빨간 stderr 상자 + 종료 코드 0 메모)을 완성한다.

자세한 결정은 [../spec.md](../spec.md).

**Blocked by:** 01

**Status:** resolved

- [x] crash 예제가 `jmulti(err=)` 20회 통과(stdout `민수 85`/`main 끝`, stderr 첫 줄 `Exception in thread "Thread-1" …`)
- [x] 종료 코드 0을 "이 프로그램은"으로 한정해 말한다
- [x] 코드 33자 이하, 자막·하단 300px과 겹치지 않음

## Comments

- 구현·검증 완료. 독립 검토 반영 내용은 [../review.md](../review.md).
