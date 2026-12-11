# 03: STEP 4·5 — higher · compose · trap

**What to build:** 판정 함수를 돌려주는 `over`와 함수를 받는 `filter`로 고차 함수·일급 함수를 보여 주는 장면, 이름 붙인 작은 함수(`isBig` · `discount` · `sum`)를 이어 붙이는 함수 조합 장면, `sort` ✗ / `toSorted` ✓ 비교 장면과 체인 비용 메모.

**Blocked by:** 02

**Status:** resolved

- [x] higher: `true` / `[ 12000, 15000 ]` 대조, `prices`만 `pre`
- [x] compose: `24300` 대조, 색이 declarative 장면과 같은 단계에 맞는다
- [x] trap ✗: `[ 15000, 12000, 8000, 3000 ]`, ✓: `[ 3000, 12000, 8000, 15000 ]` / `[ 15000, 12000, 8000, 3000 ]` 대조(블록마다 독립 실행)
- [x] 체인 비용 `.note`를 단정하지 않는다("기본적으로")
- [x] trap이 자막과 겹치면 장면을 나눈다(trap-sort · trap-tosorted)
