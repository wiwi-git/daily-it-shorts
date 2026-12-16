# 03: STEP 3·4 — ring · mesh · compare

**What to build:** 한 방향 링(A→B→C→D→E→A, C 고장 → B→D `false`)과 양방향(이중) 링 우회 `.note`, 메시형(C 고장이어도 B→D `true`, `mesh.length` = 10 = n(n−1)/2) 장면. 다섯 토폴로지 비교 표(`토폴로지 | 링크 수(노드 5개) | 고장 영향 | 장점`) 장면.

**Blocked by:** 02

**Status:** resolved

- [x] ring `true`/`false`, mesh `true` · `10` 대조
- [x] 링형 고장은 "기본적으로 한 방향으로 도는 링에서는"으로 완화해 말한다
- [x] compare의 링크 수 4 · 5 · 4 · 5 · 10을 손으로 적지 않고 실행 결과에서 가져온다
- [x] compare 표가 390px 폭에서도 읽힌다

## Comments
- 2026-12-16 메시형은 장면이 자막에 닿아 고장 실험을 C 고장 한 줄(`true`)과 `mesh.length`(10)만 남겼다. 링형 화살표는 SVG marker가 그려지지 않아 다각형으로 직접 그렸다
