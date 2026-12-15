# 04: 선언적 인가 장면

**What to build:** 메서드 단위의 선언적 인가를 보여 준다. manual(서비스 메서드 안 `if` 권한 검사 — 업무 코드와 섞이는 문제) → declare(`@EnableMethodSecurity` + `@PreAuthorize("hasRole('ADMIN')")`로 `deletePost`: 민지 거부, admin 허용) → self(`#username == authentication.name`으로 `updateProfile`: 민지 자기 프로필 허용, admin 프로필 거부) → caution(부트는 메서드 인가 기본 꺼짐, 애너테이션 없는 메서드는 보호 안 됨). 메서드 호출은 실제 스프링 프록시를 거쳐 대조한다. 스펙: [../spec.md](../spec.md)

**Blocked by:** 02 (영상 뼈대 + URL 인가 장면). 같은 build.py를 고치므로 진행 순서는 03 다음

**Status:** resolved

- [x] manual·declare·self: 화면의 서비스·설정 코드를 그대로 컴파일하고, 보안 컨텍스트에 민지/admin을 넣어 프록시된 메서드를 호출한 결과(허용 / 거부 `AccessDeniedException`)가 대본 기대와 같아야 빌드 통과
- [x] "선언적 인가"는 설명용 표현으로만 쓰고 출처 줄에는 공식 문서 이름만
- [x] caution: 실행하지 않음, Method Security 문서 근거
- [x] 화면 조각은 클래스·메서드 소속이 보이게(넘치면 장면 분할)

## Comments

- 2026-12-15: manual·declare·self를 실제 `@EnableMethodSecurity` 프록시로 대조. 거부 예외는 `AuthorizationDeniedException`(AccessDeniedException의 하위 클래스) — 화면은 "거부 = AccessDeniedException". 파라미터는 `#id`(33자 제한), `#id`를 쓰려면 `-parameters` 컴파일이 필요해 javashorts가 CLASSPATH 설정 때 붙인다. manual 장면 결과 상자는 자막과 겹쳐 뺐다(나레이션이 결과를 말하지 않음, 대조는 유지).
- 2026-12-15 (코드 리뷰 반영): self 나레이션 "샵 유저" → "샵 아이디"(화면 `#id`와 일치). manual 장면에 "메서드마다 이 검사를 또 쓴다" 경고 추가(나레이션과 일치). declare 결과 라벨에 "→ 웹 요청이면 403" 추가(US14).
