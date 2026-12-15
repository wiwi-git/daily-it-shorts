# 스프링 시큐리티 쇼츠 사실 조사 (선언적 인가 관리 포함)

- 확인 날짜: **2026-12-15**
- 1차 자료만 사용: Spring Security 공식 레퍼런스(docs.spring.io, 메뉴 기준 **7.2.0 Stable**), spring.io 공식 블로그
- 끝부분에 **"주의" 목록**: 입문자 영상에서 단정하면 틀리는 지점

---

## 0. 버전 상태 (2026-12-15 기준)

| 항목 | 내용 | 출처 |
|---|---|---|
| 현재 안정판 | 레퍼런스 메뉴가 **7.2.0**을 Stable로 표시(스냅샷 7.2.2-SNAPSHOT). 7.2.0 GA 블로그 글은 검색되지 않음 — 7.2.0-RC1 공지는 2026-10-23 | https://docs.spring.io/spring-security/reference/index.html , https://spring.io/blog/2026/10/23/spring-security-7/ |
| 직전 안정판 | 7.1.0 (2026-06-09, CVE 수정 포함). 5.7·5.8·6.3·6.4 오픈소스 지원 종료 | https://spring.io/blog/2026/06/09/spring-security-releases-2026-06/ |
| 7.2 새 기능 | 인증·웹·OAuth 2.0의 작은 변경뿐(인가 관련 큰 변화 없음) | https://docs.spring.io/spring-security/reference/whats-new.html |

## 1. 정의

- 공식 한 줄: "인증, 인가, 흔한 공격 방어를 제공하는 프레임워크" (Spring Security is a framework that provides authentication, authorization, and protection against common attacks) — reference/index.html
- **인증(Authentication)**: 접근하려는 사람이 누구인지 확인하는 것 — features/authentication/index.html
- **인가(Authorization)**: 누가 어떤 자원에 접근해도 되는지 정하는 것. 인증이 끝나야 인가할 수 있다 — features/authorization/index.html

## 2. 기본 동작 (spring-boot-starter-security만 추가했을 때)

- 모든 엔드포인트가 인증 필요(`/error` 포함)
- 시작할 때 사용자 `user` + 무작위 비밀번호 생성, 콘솔에 `Using generated security password: ...`
- 폼 로그인·로그아웃, HTTP Basic 제공. 브라우저 요청은 로그인 페이지로 리다이렉트, API 요청은 `401 Unauthorized`
- CSRF 방어, 세션 고정 방어, 보안 헤더도 켜짐
- 출처: https://docs.spring.io/spring-security/reference/servlet/getting-started.html

## 3. 구조 (서블릿)

- **DelegatingFilterProxy**: 서블릿 컨테이너의 필터 → 스프링 빈 필터로 넘겨 주는 다리
- **FilterChainProxy**: 여러 보안 필터를 `SecurityFilterChain`으로 위임하는 스프링 시큐리티의 특별한 필터
- **SecurityFilterChain**: 요청마다 어떤 보안 필터를 돌릴지 정함. 일치하는 첫 체인만 실행
- 필터는 정해진 순서로 실행. 문서 예: `CsrfFilter` → `BasicAuthenticationFilter` → `UsernamePasswordAuthenticationFilter` → `AuthorizationFilter`. 디버그 로그 예에서 `ExceptionTranslationFilter`가 `AuthorizationFilter` 바로 앞. **`AuthorizationFilter`는 기본적으로 체인의 마지막**
- 출처: https://docs.spring.io/spring-security/reference/servlet/architecture.html

## 4. 인증 쪽 핵심 객체

- `SecurityContextHolder` → `SecurityContext` → `Authentication`(principal=사용자, credentials=보통 비밀번호, authorities=권한 목록)
- `GrantedAuthority`: 사용자에게 준 상위 수준 권한. 역할은 보통 `ROLE_ADMIN`처럼 씀
- `AuthenticationManager`(대표 구현 `ProviderManager`) → 여러 `AuthenticationProvider`에 위임
- 출처: https://docs.spring.io/spring-security/reference/servlet/authentication/architecture.html

## 5. 인가 구조

- `AuthorizationManager`: `AuthorizationResult authorize(Supplier<Authentication>, Object secureObject)` + 기본 메서드 `verify`(거부면 `AccessDeniedException`)
- 결정: 허용 / 거부 / 기권(null)
- **`ROLE_` 접두사**: 역할 규칙은 기본적으로 `ROLE_`을 붙여 찾는다. `hasRole("USER")` = `hasAuthority("ROLE_USER")`
- **RoleHierarchy**: `ADMIN > STAFF > USER` — 상위 역할이 하위 역할을 포함
- 출처: https://docs.spring.io/spring-security/reference/servlet/authorization/architecture.html

## 6. URL 단위 인가 — `authorizeHttpRequests`

공식 예제(그대로):

```java
@Bean
public SecurityFilterChain web(HttpSecurity http) throws Exception {
    http
        .authorizeHttpRequests((authorize) -> authorize
            .requestMatchers("/endpoint").hasAuthority("USER")
            .anyRequest().authenticated()
        );
    return http.build();
}
```

- 규칙: `permitAll`(공개) · `denyAll`(항상 거부) · `hasRole` · `hasAuthority` · `authenticated`
- **위에서부터 순서대로, 첫 번째로 일치한 규칙 하나만 적용** ("processes these pairs in the order listed, applying only the first match")
- 기본적으로 모든 요청은 인증 필요. 모든 디스패치 타입(FORWARD, ERROR 포함)을 인가
- 가능하면 SpEL 문자열보다 타입 안전한 메서드(`hasRole(...)`) 권장
- 거부되면 `AuthorizationDeniedEvent` 발행 + `AccessDeniedException` → `ExceptionTranslationFilter`가 처리
- 출처: https://docs.spring.io/spring-security/reference/servlet/authorization/authorize-http-requests.html

## 7. 메서드 단위 인가 — 선언적 인가

- `@Configuration` 클래스에 **`@EnableMethodSecurity`**를 붙여 켬. `@PreAuthorize`·`@PostAuthorize`·`@PreFilter`·`@PostFilter`가 기본 활성
- **스프링 부트 스타터는 메서드 인가를 기본으로 켜지 않는다** → 직접 `@EnableMethodSecurity` 필요
- 옛 `@EnableGlobalMethodSecurity`는 deprecated
- `@Secured`(securedEnabled=true)는 "레거시 옵션", `@PreAuthorize` 권장. JSR-250 `@RolesAllowed`는 jsr250Enabled=true
- 예:
  ```java
  @PreAuthorize("hasRole('ADMIN')")
  public Account readAccount(Long id) { ... }

  @PreAuthorize("hasAuthority('permission:read')")
  @PostAuthorize("returnObject.owner == authentication.name")
  public Customer readCustomer(String id) { ... }
  ```
- 메서드 파라미터 참조: `@PreAuthorize("#n == authentication.name")` + `@Param("n")`
- **Spring AOP로 만들어짐**: 인터셉터가 프록시 메서드에서 검사. 거부면 `AccessDeniedException` → 웹 요청이면 **403**
- 애너테이션 여러 개는 차례로 계산, 모두 통과해야 함("and"). 같은 애너테이션 두 번은 불가
- 메타 애너테이션: `@PostAuthorize(...)`를 붙인 `@RequireOwnership` 같은 나만의 애너테이션
- **주의**: 애너테이션 없는 메서드는 보호되지 않는다 → `HttpSecurity`에 catch-all 규칙을 두라고 권장
- 출처: https://docs.spring.io/spring-security/reference/servlet/authorization/method-security.html

### URL 단위 vs 메서드 단위 (공식 표)

| | 요청 단위 | 메서드 단위 |
|---|---|---|
| 세밀함 | 굵게(coarse) | 세밀하게(fine) |
| 규칙 위치 | 설정 클래스 | 메서드 선언 옆 |
| 방식 | DSL | 애너테이션 |
| 표현 | 코드(프로그래밍) | SpEL |

"어느 쪽을 쓸지는 취향 문제도 있다. 핵심은 규칙을 어디에 둘지다" — 같은 문서

## 8. 401 vs 403

- 인증 안 됨 → `AuthenticationEntryPoint`(로그인 요구, API는 401) — getting-started, authentication/architecture
- 인증됐지만 권한 없음 → `AccessDeniedException` → `AccessDeniedHandler`, 웹 요청이면 403 — method-security
- `ExceptionTranslationFilter`가 이 둘을 갈라 처리(세부 문단은 요약본으로만 확인 → 대본 쓰기 전 원문 재확인)

---

## 주의 (단정하면 틀리는 지점)

1. **"선언적(declarative)"은 공식 문서 용어가 아니다.** 메서드 보안 문서는 "declare"만 쓴다. "애너테이션으로 규칙을 선언하고 검사 코드는 프레임워크(AOP)가 대신 실행"이라는 뜻의 설명 용어로 쓰고, 출처 표기에 "선언적 인가"를 공식 용어처럼 쓰지 않는다
2. 스프링 부트 스타터만으로는 `@PreAuthorize`가 **동작하지 않는다**(`@EnableMethodSecurity` 필요)
3. `hasRole("ADMIN")`은 `ROLE_ADMIN` 권한을 찾는다 — `hasAuthority("ADMIN")`과 다르다
4. 규칙 순서: 첫 매치만 적용 → `anyRequest()`를 맨 위에 두면 아래 규칙이 의미 없어짐
5. 애너테이션 없는 메서드는 보호 안 됨
6. 메서드 보안은 AOP 프록시 기반 → 같은 클래스 안에서 `this`로 부르면 검사가 빠질 수 있음(Spring AOP 일반 성질. 메서드 보안 문서 본문엔 명시 없음 → 다루려면 Spring Framework AOP 문서로 재확인)
7. 버전 표기는 "7.2" 기준. 7.2.0 GA 블로그 공지는 못 찾았으므로 "최신판"이라고만 하거나 레퍼런스 기준임을 밝힌다

## 9. 실행으로 확인한 것 (2026-12-15, 실제 7.2.0 jar)

- `anyRequest()` 뒤에 `requestMatchers`를 더 두면 시작 시 `IllegalStateException: Can't configure requestMatchers after anyRequest`
- `/**` authenticated를 `/admin/**` hasRole 위에 두면 minji(USER) `/admin/users` → 200 (첫 매치)
- `httpBasic`/폼 로그인 없이 익명 요청이 거부되면 401이 아니라 403
- `hasAuthority("ADMIN")`이면 ROLE_ADMIN을 가진 admin도 403
- `@PreAuthorize` 거부 예외는 `AuthorizationDeniedException`(AccessDeniedException 하위 클래스)
- SpEL `#파라미터`는 `-parameters` 컴파일 필요(스프링 부트 빌드 기본값)
