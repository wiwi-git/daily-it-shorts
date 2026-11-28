# 04: STEP 4 꺼내고 넣기는 따로

**What to build:** `ConcurrentHashMap`에서 `put("민수", getOrDefault("민수", 0) + 1)` → 예시 `10894`, 경고 + `merge` 권장.

자세한 결정은 [../spec.md](../spec.md).

**Blocked by:** 03

**Status:** resolved

- [x] trap 예제 20회: 매번 ≤ 20000, 한 번 이상 < 20000
- [x] 가장 빽빽한 장면 390px 확인

## Comments

- 구현·검증 완료. 독립 검토 반영 내용은 [../review.md](../review.md).
