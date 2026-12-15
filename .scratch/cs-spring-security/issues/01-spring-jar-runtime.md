# 01: 스프링 jar 실행 기반 (사전 정리)

**What to build:** 자바 영상 빌드가 실제 Spring Security 7.2.0 jar로 예제를 컴파일·실행해 대본과 대조할 수 있게 한다. 영상별로 켜는 클래스패스 설정을 javashorts에 더하고(기본값은 꺼짐 — 기존 영상 동작 그대로), 필요한 jar를 버전 고정 목록으로 Maven Central에서 받는 스크립트를 둔다. 스펙: [../spec.md](../spec.md)

**Blocked by:** None (can start immediately)

**Status:** resolved

- [x] 내려받기 전에 jar 목록·출처(Maven Central)·크기를 사용자에게 보여 주고 허락받는다
- [x] Spring Security 7.2.0과 맞는 Spring Framework·Jakarta Servlet API·spring-test·로깅 등 최소 jar만 받는다(스프링 부트 제외), 버전 고정
- [x] 받은 jar 폴더는 .gitignore로 커밋되지 않는다
- [x] 클래스패스 설정을 켠 작은 예제(보안 설정 + 가짜 요청 1개 → 상태 코드 출력)가 빌드 대조를 통과하고, 기대와 다르면 빌드가 멈춘다
- [x] 설정을 켜지 않은 기존 자바 영상 두 편 이상을 다시 빌드해 `index.html`·`examples.txt`에 `git diff`가 없다
- [x] docs/java-helpers.md에 클래스패스 설정 사용법을 적는다

## Comments

- 2026-12-15: jar 16개(13MB) 사용자 허락 후 내려받음. 작은 예제(익명 /posts/1 200, 익명 /admin/users 401, minji 403, admin 200)가 실제 jar로 통과, 기대와 다르면 중단 확인. java-stream·java-file-io 재빌드 diff 없음. 익명 401에는 설정에 `httpBasic`(또는 폼 로그인)이 필요 — 없으면 기본 진입점이 403을 준다.
