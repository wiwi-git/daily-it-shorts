# 04: STEP 4 상태와 start 두 번

**What to build:** `getState()` NEW → TERMINATED, 다시 `start()` → `IllegalThreadStateException`. 그 사이 상태 이름 메모.

자세한 결정은 [../spec.md](../spec.md).

**Blocked by:** 01

**Status:** resolved

- [x] state 예제: 출력 `NEW`/`TERMINATED` 뒤 실행 오류 `IllegalThreadStateException`
- [x] GLOSSARY에 스레드 상태 등록
- [x] 가장 빽빽한 장면 390px 확인

## Comments

- 구현·검증 완료. 독립 검토 반영 내용은 [../review.md](../review.md).
- 오류 상자가 오른쪽으로 넘쳐 아래 전체 폭으로 옮김.
