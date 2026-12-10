# 02: STEP 2·3 — sign · verify · exp

**What to build:** `b64` · `hmac` · `sign` 전체 코드로 토큰을 만들어 서명을 출력하는 장면(parts 화면의 서명과 같아야 함), 서명을 다시 계산해 맞춰 보는 `verify` 장면(원본 · 위조), `exp`가 지난 시점의 검증 장면.

**Blocked by:** 01

**Status:** resolved

- [x] sign: 서명 `SCypSM7tb1lk7LFbM_92XxVlbujPS-c6FVqgitMljQE` 대조, 결과 상자에서 넘치지 않는다
- [x] verify: `통과` / `서명 불일치` 대조
- [x] exp: `만료` 대조, 고정 시각 메모("실제로는 현재 시각")
- [x] 화면 코드만 보고 따라 칠 수 있다. 넘치면 장면을 나눈다
- [x] RS256 메모 한 줄

## Comments
- 2026-12-10 sign(21줄)과 verify(17줄)가 한 화면에서 너무 작아 장면을 나눴다: helpers(b64 · hmac, 헤더 출력) + sign, verify(원본 통과) + forge(위조). 코드는 기본 글자 크기로 보인다.
