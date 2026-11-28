# 03: STEP 3 ConcurrentHashMap

**What to build:** `new ConcurrentHashMap<>()`만 바꿔 20회 모두 `20000`. 바뀐 줄 강조, 메모 merge 한 번은 원자적.

자세한 결정은 [../spec.md](../spec.md).

**Blocked by:** 02

**Status:** resolved

- [x] chm 예제 20회 모두 20000
- [x] 나머지 코드가 STEP 2와 같음

## Comments

- 구현·검증 완료. 독립 검토 반영 내용은 [../review.md](../review.md).
