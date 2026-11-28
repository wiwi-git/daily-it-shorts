# 01: 공용 헬퍼 stderr 검사

**What to build:** `tools/javashorts.py`에 `jmulti(err=)`와 `eterm(lines)`를 추가한다. 스레드의 잡지 않은 예외는 stderr로 나오고 종료 코드는 0이라서, 지금 헬퍼로는 그 주장을 검증할 수 없다. 기본값은 지금과 같아야 한다.

자세한 결정은 [../spec.md](../spec.md).

**Blocked by:** 없음

**Status:** resolved

- [x] `err=`를 주면 매 실행 stderr를 검사하고, 종료 코드가 0이 아니면 기존처럼 빌드가 멈춘다
- [x] `eterm`이 화면 줄바꿈과 stderr 첫 줄이 다르면 빌드를 멈춘다
- [x] `java-pool-shorts`·`java-stop-shorts` 다시 빌드 후 `git status` 차이 없음
- [x] `docs/java-helpers.md`에 두 헬퍼 설명 추가

## Comments

- 구현·검증 완료. 독립 검토 반영 내용은 [../review.md](../review.md).
- 24·25·26편 다시 빌드: 결과물 차이 없음(26편 `examples.txt`의 `jhang` 출력 줄 순서만 실행마다 달라 되돌림 — 기존 동작).
