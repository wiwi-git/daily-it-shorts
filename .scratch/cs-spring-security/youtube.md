# 유튜브 업로드: CS 스프링 시큐리티

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈". 꺾쇠(`< >`) 없음.

## 제목

```
CS: 스프링 시큐리티 | 인증과 인가 · 필터 체인 · URL 규칙 순서 · hasRole · @PreAuthorize 선언적 인가 · 401과 403 #shorts
```

## 설명

```
CS, 스프링 시큐리티! 인증, 인가, 흔한 공격 방어를 제공하는 스프링의 보안 프레임워크예요. 요청이 보안 필터 체인을 지나며 어떻게 막히는지, URL 규칙과 @PreAuthorize로 하는 선언적 인가를 실제 Spring Security 7.2로 돌려 보며 알아봐요.

📌 오늘 배우는 것
0. 스프링 시큐리티 = 인증 · 인가 · 흔한 공격 방어를 제공하는 프레임워크 (공식 레퍼런스 기준 최신 7.2)
1. 인증 = 요청한 사람이 누구인지 확인(실패하면 기본적으로 401, 브라우저는 로그인 페이지로) · 인가 = 그 사람이 이 일을 해도 되는지 결정(실패 403)
   스프링 부트에 시큐리티 스타터만 넣어도 모든 주소가 로그인 필요, 사용자 user · 비밀번호는 실행마다 새로 콘솔에 출력
2. 요청은 컨트롤러 전에 보안 필터 체인을 지나고, 기본적으로 마지막 AuthorizationFilter가 들여보낼지 결정
   SecurityFilterChain 빈: /posts/** 누구나 · /admin/** ADMIN 역할만 · 나머지 로그인 → 익명 401, minji(USER) 403, admin 200
3. 규칙은 위에서부터, 처음 맞은 하나만 적용 → /** 를 맨 위에 두면 minji도 관리자 페이지 200. 좁은 규칙을 위에
   (anyRequest() 뒤에 규칙을 더 적으면 스프링이 시작할 때 오류)
   hasRole("ADMIN")은 ROLE_ADMIN 권한을 찾음 → hasAuthority("ADMIN")으로 바꾸면 admin도 403
4. 메서드 안에서 직접 권한을 검사하면 업무 코드보다 검사 코드가 길어지고 반복됨
   선언적 인가: @EnableMethodSecurity + @PreAuthorize("hasRole('ADMIN')") → 검사는 스프링이 프록시로 대신, 거부되면 AccessDeniedException
   @PreAuthorize("#id == authentication.name") → 본인 프로필만 수정
5. 401 = 누구인지 모름(로그인하세요) · 403 = 누구인지 알지만 권한 없음
   ⚠️ 스프링 부트는 메서드 인가를 기본으로 켜지 않음 → @EnableMethodSecurity 필수 · 애너테이션 없는 메서드는 보호 안 됨 → URL 규칙에 anyRequest() 남기기

💡 "선언적 인가"는 공식 용어가 아니라, 규칙만 선언하고 검사는 프레임워크에 맡기는 방식을 부르는 설명용 표현이에요

✅ 영상 속 예제는 모두 실제 Spring Security 7.2.0(Spring Framework 7.1.0) jar로 실행해서 확인한 결과예요 (OpenJDK 25.0.4.1) — 웹 규칙은 실제 필터 체인에 가짜 요청을, 메서드 규칙은 실제 스프링 프록시를 호출
📚 근거: Spring Security Reference 7.2 (Getting Started · Architecture · Authorize HTTP Requests · Method Security · Authorization Architecture)

#CS #웹보안 #스프링시큐리티 #SpringSecurity #자바 #java #shorts
```

## 썸네일

`output/cs-spring-security-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-spring-security-shorts-thumb.png" "file://$PWD/cs-spring-security-shorts/thumbnail.html"
```
