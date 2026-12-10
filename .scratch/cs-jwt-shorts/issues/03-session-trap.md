# 03: STEP 4·5 — session · trap

**What to build:** 세션 ID / JWT `.vs` 카드, `alg:none` 토큰이 거부되는 실행 장면과 라이브러리 알고리즘 고정 메모, localStorage 보관 경고(XSS 한 줄 설명 포함).

**Blocked by:** 02

**Status:** resolved

- [x] trap: `알고리즘 거부` 대조, verify의 alg 검사 줄 강조
- [x] 세션 비교를 단정하지 않는다("기본적으로")
- [x] XSS · HttpOnly를 다른 편 없이 이해되게 한 줄로 설명한다

## Comments
- 2026-12-10 trap이 실행 코드 · 라이브러리 메모 · 보관 경고로 넘쳐 trap(alg none)과 store(보관 위치)로 나눴다. store는 OWASP 권장(HttpOnly 쿠키)과 CSRF 문구를 research.md에 맞췄다.
