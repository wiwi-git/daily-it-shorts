# 02: 영상 뼈대 + URL 인가 장면 (첫 관통)

**What to build:** `cs-spring-security-shorts` 영상을 처음부터 끝까지 한 번 관통한다. hook · authn-authz · url 장면과 임시 outro로 대본 → 음성 → 빌드 → 렌더링까지 돌려 짧은 영상이 나오게 한다. url 장면은 게시판 규칙(`/posts/**` 누구나, `/admin/**` 관리자만, 나머지 로그인 필요)을 실제 `FilterChainProxy`에 익명·민지·admin 요청으로 통과시켜 결과를 대조한다. 스펙: [../spec.md](../spec.md)

**Blocked by:** 01 (스프링 jar 실행 기반)

**Status:** resolved

- [x] 가장 최근 자바·CS 편의 `gen_vo.py`·`build.py` 골격을 복사(`speed=1.2`), pill `CS · 웹 보안`, 도입 "씨에스, 스프링 시큐리티!" + 공식 정의 + "레퍼런스 기준 7.2"
- [x] authn-authz: 인증(401) vs 인가(403) `.vs` 카드, 용어집 web.md 표기 준수(권한 부여 금지)
- [x] url: 화면의 `SecurityFilterChain` 설정 코드를 그대로 컴파일하고, 숨긴 main의 가짜 요청 결과가 대본 기대와 같아야 빌드 통과. 결과 상자는 실제 출력
- [x] 민지 k2(초록), admin k3(보라) 색 통일, 코드 한 줄 33자 이하, 화면만 보고 따라 칠 수 있음
- [x] `npx hyperframes check` 오류 0건, 렌더링된 mp4가 1080×1920·오디오 포함

## Comments

- 2026-12-15: hook·authn·url·url-run 장면 구현. url 장면 코드가 33자 제한 때문에 클래스 머리를 화면 라벨(`@Configuration` `@EnableWebSecurity` 클래스 안)로 보이고 빈 메서드를 그렸다(전체 소스는 examples.txt). 요청 결과는 url-run 장면으로 분리. 사용자 등록 빈은 숨김 Users 클래스(범위 밖인 UserDetailsService). 익명 401을 위해 설정에 `httpBasic(withDefaults())` 포함. 렌더링은 05에서 한 번에.
- 2026-12-15 (코드 리뷰 반영): "등록하고 요청" 나레이션에 맞게 사용자 등록 코드(`UserDetailsService` 빈, `{noop}` 비밀번호)를 SecurityConfig 안에 보이도록 하고, 넘쳐서 `users` 장면으로 분리(숨김 Users 클래스 제거). 전체 2분 57초 안팎.
