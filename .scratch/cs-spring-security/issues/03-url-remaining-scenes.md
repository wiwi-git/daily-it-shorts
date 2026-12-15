# 03: URL 쪽 나머지 장면

**What to build:** URL 단위 인가를 마저 설명한다. default(스타터만 넣으면 전부 잠김, 공식 문서 근거)·chain(요청 → 보안 필터 → `AuthorizationFilter` → 컨트롤러 흐름) 장면과, 실제 실행으로 대조하는 order(첫 매치 함정 ✗·✓)·role(`hasRole`은 `ROLE_`을 찾음)·status(같은 `/admin/users`에 익명 401, 민지 403) 장면을 넣는다. 스펙: [../spec.md](../spec.md)

**Blocked by:** 02 (영상 뼈대 + URL 인가 장면)

**Status:** resolved

- [x] default: 실행하지 않고 Getting Started 문서의 동작·`Using generated security password` 로그를 출처와 함께
- [x] order: `anyRequest().authenticated()`를 맨 위에 둔 ✗ 설정에서 `/posts/1`이 401, ✓ 설정에서 200 — 둘 다 실행 대조
- [x] role: `hasAuthority("ADMIN")`으로 바꾸면 admin도 403 — 실행 대조
- [x] status 대본 작성 전 `ExceptionTranslationFilter` 문단 원문을 다시 읽고 research.md에 반영
- [x] 나레이션 문장의 결과("민지는 403이에요")가 실제 출력과 같은지 직접 확인

## Comments

- 2026-12-15: **스펙과 달라짐**: `anyRequest()`를 맨 위에 두면 Spring Security 7.2는 시작할 때 `IllegalStateException: Can't configure requestMatchers after anyRequest`를 낸다(실행 확인). 그래서 order 장면은 `/**` authenticated를 `/admin/**` 위에 둔 ✗ 설정 → minji /admin/users 200, ✓(앞 순서) → 403으로 바꾸고, anyRequest 뒤 오류는 한 줄 메모로. status의 401/403은 문단 재독 대신 실제 필터 체인 실행으로 확인(익명 401, minji 403).
