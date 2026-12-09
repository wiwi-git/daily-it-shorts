# 웹 보안 쇼츠 3편 사실 조사: ① HTTP 쿠키 ② XSS ③ HttpOnly

- 확인 날짜: 모든 항목 **2026-12-09** (아래에서 따로 적지 않은 경우 이 날짜)
- 1차 자료만 사용: IETF(RFC·Datatracker), WHATWG HTML, W3C, MDN(본문 + browser-compat-data), OWASP, web.dev, Privacy Sandbox(Google 공식), WebKit 블로그
- 브라우저 지원 버전은 MDN browser-compat-data(`github.com/mdn/browser-compat-data`, main 브랜치) JSON을 직접 읽어서 확인했다
- 끝부분에 **"주의" 목록**: 입문자 영상에서 단정하면 틀리는 지점

---

## 0. 규격 상태 (2026-12-09 기준)

| 문서 | 상태 | 출처 |
|---|---|---|
| RFC 6265 (2011-04) | 현행 쿠키 표준(Proposed Standard). RFC 2965를 대체 | https://www.rfc-editor.org/rfc/rfc6265 |
| RFC 6265bis | **아직 RFC 번호를 받지 않음.** 최신 판은 `draft-ietf-httpbis-rfc6265bis-22`(2025-12-01). IESG 상태는 **"RFC Ed Queue"**(승인 뒤 RFC 편집 대기). 목표 상태는 Proposed Standard, 발행되면 RFC 6265를 대체(Obsoletes: 6265) | https://datatracker.ietf.org/doc/draft-ietf-httpbis-rfc6265bis/ |
| CSP Level 3 | W3C **Working Draft**(2026-12-08 판). 아직 Recommendation 아님 | https://www.w3.org/TR/CSP3/ |
| Trusted Types | W3C 편집자 초안(Editor's Draft, 2026-11-18) | https://w3c.github.io/trusted-types/dist/spec/ |
| HTML Sanitizer API | WICG 초안은 "더 이상 참고하지 말 것, **WHATWG HTML로 병합됨**". 현재 HTML 표준에 `setHTML()` 등 HTML 삽입 메서드가 정의돼 있다 | https://wicg.github.io/sanitizer-api/ , https://html.spec.whatwg.org/multipage/dynamic-markup-insertion.html |
| OWASP Top 10 | 최신판 **2025** | https://owasp.org/Top10/2025/ |

---

## 1. HTTP 쿠키

### 1-1. 정의
- 쿠키는 서버가 브라우저에 보내는 작은 데이터 조각. 브라우저가 저장했다가 이후 요청 때 같은 서버로 다시 보낸다. "HTTP 프로토콜은 기본적으로 무상태(stateless)"라서 상태를 기억하는 데 쓴다 — MDN https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies
- 6265bis 초록: Cookie·Set-Cookie 헤더로 서버가 사용자 에이전트에 상태(쿠키)를 저장하고, "대체로 무상태인 HTTP 위에서" 상태 있는 세션을 유지하게 한다 — https://datatracker.ietf.org/doc/draft-ietf-httpbis-rfc6265bis/

### 1-2. 헤더 형식
- 응답: `Set-Cookie: <이름>=<값>; 속성1; 속성2…` (응답마다 Set-Cookie 헤더 하나에 쿠키 하나) — MDN Set-Cookie https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie
- 요청: `Cookie: 이름1=값1; 이름2=값2` (속성 없이 이름=값만) — RFC 6265 §4.2 https://www.rfc-editor.org/rfc/rfc6265
- 같은 이름·도메인·경로의 쿠키를 다시 받으면 기존 것을 교체. 과거 날짜 `Expires`로 보내면 삭제 — 6265bis §4.1.2

### 1-3. 세션 쿠키 vs 영구 쿠키
- `Expires`도 `Max-Age`도 없으면 "현재 세션이 끝날 때"(그 정의는 **브라우저가 정함**)까지만 유지 → 세션 쿠키 — RFC 6265 §4.1.2.2, §5.3
- **둘 다 있으면 `Max-Age`가 우선** — RFC 6265 §4.1.2.2, 6265bis 동일 문장
- 6265bis: 쿠키 수명은 브라우저가 **최대 400일로 제한해야(MUST limit)** 하며, 권장 한도 400일. 더 길게 지정하면 한도로 줄인다 — 6265bis §5.5(Cookie Lifetime Limits)
- 브라우저는 만료 전이라도 메모리·프라이버시 이유로 쿠키를 지울 수 있다 — 6265bis §4.1.2.1

### 1-4. 속성
- **Domain**: 생략하면 보낸 호스트에만 전송(host-only). 지정하면 그 도메인과 **모든 하위 도메인**에 전송(생략보다 덜 제한적) — MDN Set-Cookie; RFC 6265 §4.1.2.3
- **Path**: 생략하면 요청 URL 경로 기준 기본값. "보안 수단이 아니며 다른 경로에서 읽는 것을 막지 못한다" — MDN Set-Cookie; RFC 6265 §8.5
- **Secure**: https 요청일 때만 전송(localhost 예외). "Secure가 민감한 정보 접근을 다 막는다고 가정하지 말 것" — MDN Set-Cookie
- **HttpOnly**: 3장 참고
- **SameSite**: `Strict`(같은 사이트 요청에만) / `Lax`(교차 사이트는 안전한 메서드의 최상위 이동에만) / `None`(항상 전송, **Secure 필수**) — MDN Set-Cookie; 6265bis §5.6.7
- **SameSite 기본값 Lax** — 브라우저별 실제 상태(MDN BCD `http.headers.Set-Cookie.SameSite.Lax_default`):
  - Chrome 80+, Edge 86+: 기본 Lax 적용
  - Firefox: **플래그로만**(기본 적용 아님)
  - Safari: **미적용(false)**
  - MDN 문구: "일부 브라우저가 SameSite 미지정 시 Lax를 기본으로 쓴다". 기본 Lax일 때는 더 느슨한 판(생성 2분 이내 쿠키는 POST에도 전송)을 쓴다 — MDN Set-Cookie
  - 6265bis는 미지정 값을 "Default"로 두고, "Lax-allowing-unsafe"(최근 2분 이내 쿠키)를 "Lax 기본 적용으로 가기 위한 임시 과도기 조치"로 설명 — 6265bis §5.6.7, §8.8
  - `SameSite=None`에 Secure 요구: Chrome 80+, Firefox 131+, Safari는 BCD상 false
- **Partitioned (CHIPS)**: 최상위 사이트마다 따로 쓰는 쿠키 저장소(이중 키: 설정한 출처 + 최상위 페이지 출처). MDN "Baseline 2025(2025년 12월부터)". Chrome 114+, Firefox 141+, Safari 26.2+(18.4~18.5에 잠깐 있었다가 제거 후 재도입) — https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Privacy_sandbox/Partitioned_cookies , BCD `Set-Cookie.Partitioned`
- **접두사**
  - `__Secure-`: Secure 속성 + HTTPS 출처에서 설정해야 함
  - `__Host-`: Secure + HTTPS + **Domain 없음** + **Path=/** (그 호스트에만). Chrome 49+, Firefox 50+, Safari 13+
  - (신규) `__Http-`, `__Host-Http-`: 위 조건 + **HttpOnly 필수** → Set-Cookie로만 설정 가능(document.cookie·Cookie Store API로 설정·수정 불가). Chrome 140+, Firefox 143+, Safari 미지원
  - 출처: MDN Set-Cookie "Cookie prefixes", BCD `host_secure_prefixes`, `http_host-http_prefixes`; OWASP Session Management CS는 세션 ID에 `__Host-` 권장

### 1-5. 크기·개수 제한
- RFC 6265 §6.1: 범용 브라우저는 **최소** 쿠키당 4096바이트(이름+값+속성 합), 도메인당 50개, 전체 3000개를 지원해야 한다(SHOULD) — 이건 **상한이 아니라 최소 지원치**
- 6265bis §6.1: "도메인당 50개, 전체 3000개" 최소치만 남김. 대신 파싱 단계에서 **이름+값 합이 4096옥텟 넘으면 쿠키 전체 무시**, 속성 값이 1024옥텟 넘으면 그 속성 무시(§5.6)

### 1-6. document.cookie
- 읽기: 현재 문서에 적용되는 쿠키를 `"k1=v1; k2=v2"` 한 문자열로 반환. 쓰기: `"key=value; 속성…"`을 대입하면 **한 번에 쿠키 하나** 설정·갱신(덮어쓰기가 아니라 추가) — MDN https://developer.mozilla.org/en-US/docs/Web/API/Document/cookie
- WHATWG HTML: 읽을 때 문서 URL의 cookie-string을 **"non-HTTP" API로서** 가져온다(→ HttpOnly 쿠키 제외). sandbox iframe 같은 opaque origin에서는 SecurityError — https://html.spec.whatwg.org/multipage/dom.html#dom-document-cookie
- 동기 API라 성능 문제가 될 수 있어 Cookie Store API 권장 — MDN, WHATWG HTML

### 1-7. Cookie Store API
- 비동기 쿠키 API, 창과 서비스 워커에서 사용, 보안 컨텍스트(HTTPS) 전용. MDN "**Baseline 2025**(2025년 6월부터)". Chrome 87+, Firefox 140+, Safari 18.4+ — https://developer.mozilla.org/en-US/docs/Web/API/Cookie_Store_API , BCD `api.CookieStore`

### 1-8. 서드파티 쿠키 현황
- **Chrome**: 2025-04-22 Google 발표 — 서드파티 쿠키 선택권은 기존 방식(설정 화면) 유지, **별도 선택 프롬프트도 출시하지 않음**. 시크릿 모드는 이미 기본 차단 — https://privacysandbox.google.com/blog/privacy-sandbox-next-steps
  - 2025-10-17 후속 발표: Topics·Protected Audience·Attribution Reporting·IP Protection·Related Website Sets 등 다수 Privacy Sandbox 기술 **폐기**. CHIPS·FedCM은 계속 지원 — https://privacysandbox.com/news/update-on-plans-for-privacy-sandbox-technologies/
  - MDN: "Chrome은 기본적으로 서드파티 쿠키를 차단하지 않는다. 시크릿 모드나 사용자가 설정에서 차단했을 때만" — https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Third-party_cookies
- **Safari**: 2020-03-24 WebKit 발표 "교차 사이트 리소스의 쿠키는 이제 기본적으로 전면 차단"(Safari 13.1/iOS 13.4) — https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/ ; MDN도 ITP로 기본 보호
- **Firefox**: 기본 켜진 Enhanced Tracking Protection의 **Total Cookie Protection** = 사이트마다 별도 쿠키 저장소(**차단이라기보다 분리**) — MDN Third-party cookies
- Edge는 미방문 사이트 추적기·유해 추적기 차단, Brave는 추적 쿠키 기본 차단 — MDN

---

## 2. XSS

### 2-1. 정의 (OWASP)
- "XSS 공격은 **인젝션의 한 종류**로, 정상적이고 신뢰받는 웹사이트에 악성 스크립트를 주입하는 것. 공격자가 웹 애플리케이션을 이용해 (보통 브라우저 측 스크립트 형태의) 악성 코드를 **다른 사용자**에게 보낼 때 발생" — https://owasp.org/www-community/attacks/xss/
- 피해 예: 쿠키·세션 정보 탈취, 공격자 사이트로 이동, 사이트 행세로 악성 동작 — 같은 페이지
- MDN: 공격자가 대상 사이트가 악성 코드를 "그 사이트의 일부인 것처럼" 실행하게 만드는 공격 — https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/XSS

### 2-2. 유형 (OWASP Types of XSS)
- **반사형(Reflected, Type I)**: 요청에 담긴 입력이 오류 메시지·검색 결과 등 응답에 그대로 되돌아와 실행. 저장되지 않음. 보통 링크 클릭 등으로 피해자에게 전달
- **저장형(Stored/Persistent, Type II)**: 입력이 DB·게시판·댓글 등 서버에 저장됐다가 다른 사용자가 조회할 때 실행
- **DOM 기반(Type-0)**: 원래 페이지의 클라이언트 스크립트가 쓰는 DOM "환경"을 조작해 브라우저 안에서 실행. 데이터가 서버에 가지 않을 수도 있음
- OWASP는 2012년경부터 **Server XSS / Client XSS** 구분도 제시(반사·저장은 둘 다 서버/클라이언트 양쪽에서 생길 수 있음)
- 출처: https://owasp.org/www-community/Types_of_Cross-Site_Scripting , https://owasp.org/www-community/attacks/xss/

### 2-3. innerHTML vs textContent
- MDN innerHTML: "아마도 XSS의 가장 흔한 통로". `innerHTML`로 넣은 `<script>`는 **실행되지 않지만**, `<img src=x onerror=…>` 같은 다른 방법으로 JS가 실행된다 — https://developer.mozilla.org/en-US/docs/Web/API/Element/innerHTML
- OWASP XSS CS: 텍스트를 표시할 땐 일반 요소의 `textContent`에 대입 → HTML을 파싱하지 않고 텍스트 노드 생성. 미리 인코딩하지 말고 원문 그대로 넣을 것. 단 `<script>`/`<style>` 요소의 textContent는 예외(코드가 됨) — https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html

### 2-4. 출력 인코딩 (문맥별)
- OWASP XSS CS는 문맥별 인코딩을 구분: HTML 본문 / HTML 속성 / JavaScript / CSS / URL. 문맥에 맞는 인코딩을 써야 함
- HTML 본문 문맥 엔티티 인코딩 예: `&`→`&amp;`, `<`→`&lt;`, `>`→`&gt;`, `"`→`&quot;`, `'`→`&#x27;`
- 속성: `title`·`value` 같은 일반 텍스트 속성엔 속성 인코딩. URL·CSS·HTML·JS를 담는 속성은 별도 대책(URL 검증 등)
- 출처: OWASP XSS Prevention CS

### 2-5. HTML 정제
- OWASP: HTML을 허용해야 할 때(리치 텍스트 등) 정제 사용, **"OWASP는 DOMPurify를 권장"**(`DOMPurify.sanitize(dirty)`). 정제 후 다시 수정하면 무효, 라이브러리는 주기적으로 패치 — OWASP XSS CS
- **브라우저 내장 Sanitizer API / `setHTML()`**
  - MDN: `setHTML()`은 HTML 문자열을 파싱·정제해 넣는 **XSS-safe** 메서드, 지원되면 `innerHTML` 대체로 권장. XSS-safe 버전은 안전하지 않은 요소·속성을 **설정과 무관하게 항상 제거**, `setHTMLUnsafe()`는 제한 없음 — https://developer.mozilla.org/en-US/docs/Web/API/Element/setHTML , https://developer.mozilla.org/en-US/docs/Web/API/HTML_Sanitizer_API
  - 지원: **Chrome 146+, Firefox 148+, Safari 미지원** → MDN "Limited availability(Baseline 아님)". (Chrome 105~118에 크게 다른 옛 사양이 있었음) — BCD `api.Element.setHTML`, `api.Sanitizer`
  - 표준: WHATWG HTML에 병합됨(위 0장)

### 2-6. CSP
- web.dev 권장 "엄격한 CSP"(nonce 또는 hash + `'strict-dynamic'`). 도메인 허용 목록 방식은 우회 가능:
  - `Content-Security-Policy: script-src 'nonce-{RANDOM}' 'strict-dynamic'; object-src 'none'; base-uri 'none';`
  - nonce는 응답마다 새로 생성. Safari 등 대응을 위한 fallback 조정 필요
  - https://web.dev/articles/strict-csp (페이지 최종 수정 2024-09-13)
- CSP3 표준도 §8.5 "Strict CSP", §8.2 `'strict-dynamic'` 사용 안내 포함 — https://www.w3.org/TR/CSP3/
- OWASP XSS CS: CSP를 강하게 지지하지만 **심층 방어(defense-in-depth)** 로 쓸 것. CSP**만** 믿는 것은 피해야 할 안티패턴. 1차 방어는 프레임워크 보호·출력 인코딩·HTML 정제

### 2-7. Trusted Types
- 위험한 DOM API(예: innerHTML)에 문자열 대신 정책 함수를 거친 객체만 넣게 강제 → DOM 기반 XSS 방지 — https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API
- 지원: Chrome 83+, **Firefox 148+, Safari 26+** → MDN "**Baseline 2026**(2026년 2월부터)" — BCD `api.TrustedTypePolicyFactory`
- CSP의 `require-trusted-types-for 'script'`로 강제

### 2-8. X-XSS-Protection
- MDN: **Deprecated**. IE·Chrome·Safari의 반사형 XSS 필터용 헤더였음. 경우에 따라 **오히려 XSS 취약점을 만들 수 있음**. CSP를 대신 쓰라고 권장 — https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-XSS-Protection
- 지원 제거: Chrome 78에서 제거, Edge 17에서 제거, Safari 15.4에서 제거, Firefox는 지원한 적 없음 — BCD

### 2-9. 프레임워크 자동 이스케이프
- OWASP: 최신 프레임워크는 템플릿·**자동 이스케이프**로 XSS를 줄이지만, 탈출구를 쓰면 문제가 생김: React `dangerouslySetInnerHTML`(정제 없이), Angular `bypassSecurityTrustAs*`, Lit `unsafeHTML`, 검증 안 된 URL 값(React 19는 `src`/`href`의 `javascript:` URL을 막지만 앱 수준 URL 검증을 대신하지 않음) — OWASP XSS CS "Framework Security"

### 2-10. OWASP Top 10:2025에서 XSS의 위치
- **A05:2025 – Injection**에 포함. "Injection은 크로스 사이트 스크립팅(빈도 높음/영향 낮음, CVE 3만 개 이상)과 SQL 인젝션(빈도 낮음/영향 높음, 1.4만 개 이상)을 포함". CWE-79(XSS) 매핑 — https://owasp.org/Top10/2025/A05_2025-Injection/
- 2025 목록: A01 접근 통제 실패, A02 보안 설정 오류, A03 소프트웨어 공급망 실패, A04 암호화 실패, **A05 인젝션**, A06 안전하지 않은 설계, A07 인증 실패, A08 소프트웨어·데이터 무결성 실패, A09 보안 로깅·경보 실패, A10 예외 상황 처리 오류 — https://owasp.org/Top10/2025/

---

## 3. HttpOnly

### 3-1. 정의
- RFC 6265 §4.1.2.6: HttpOnly는 쿠키 범위를 HTTP 요청으로 제한. 쿠키를 **"non-HTTP" API(스크립트에 쿠키를 노출하는 브라우저 API 등)로 제공할 때 그 쿠키를 빼라**고 지시. Secure와 독립(둘 다 붙일 수 있음) — https://www.rfc-editor.org/rfc/rfc6265
- 6265bis 쿠키 조회 알고리즘: http-only-flag가 참이고 조회 유형이 "non-HTTP"이면 제외 — 6265bis §5.8.3

### 3-2. document.cookie엔 안 보이지만 요청엔 실린다
- MDN Set-Cookie: HttpOnly는 `document.cookie` 등 JS 접근을 금지. **그래도 `fetch()`·`XMLHttpRequest` 같은 JS가 시작한 요청에는 함께 전송된다**
- MDN Cookies 가이드: HttpOnly 쿠키는 JS로 접근 불가, "서버에 도달했을 때만" 접근 가능. 세션 유지용 쿠키는 HttpOnly여야 함
- WHATWG HTML: document.cookie 읽기는 "non-HTTP" API로서 cookie-string을 가져옴

### 3-3. JS로 HttpOnly 쿠키를 만들 수 없다 (근거)
- 6265bis §5.7 저장 알고리즘 15단계: "쿠키가 **non-HTTP API에서 왔고 http-only-flag가 참이면** 알고리즘을 중단하고 쿠키를 **완전히 무시**"
- 같은 §5.7: non-HTTP API로 온 새 쿠키가 기존 **HttpOnly 쿠키를 덮어쓰려 하면** 무시 → JS가 HttpOnly 쿠키를 교체할 수도 없음
- MDN `__Http-` 접두사 설명: HttpOnly 속성이 있다는 것이 "Set-Cookie 헤더로 설정됐다는 증거(document.cookie·Cookie Store API로는 설정·수정 불가)"
- 결론: HttpOnly 쿠키는 **서버가 `Set-Cookie` 응답 헤더로** 설정한다

### 3-4. XSS를 막지 못한다 — 쿠키 탈취만 어렵게 한다
- OWASP HttpOnly: "HttpOnly는 **XSS를 막거나 스크립트 실행을 멈추지 않는다**. 쿠키 접근에만 영향 → 페이지 변조, CSRF 토큰 탈취 같은 다른 XSS 피해는 여전히 가능" — https://owasp.org/www-community/HttpOnly
- OWASP Session Management CS: 세션 ID 탈취 방지를 위해 HttpOnly는 필수. 하지만 XSS가 요청을 보내면 브라우저가 세션 쿠키를 자동으로 실어 보낸다. HttpOnly는 **쿠키의 기밀성만 보호**(공격자가 XSS 밖에서 오프라인으로 쓰지 못하게) — https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
- OWASP XSS CS "Other Controls": 쿠키 속성은 XSS의 **영향을 줄이려는 것일 뿐**, 악성 콘텐츠 실행을 막거나 근본 원인을 해결하지 않음

### 3-5. Secure·SameSite와 조합 (OWASP Session Management CS)
- Secure: MitM에 의한 세션 ID 노출 방지 위해 필수
- HttpOnly: XSS로 인한 세션 ID 탈취 방지 위해 필수
- SameSite: 세션 쿠키는 `Strict`(권장) 또는 `Lax`를 **명시**. `None`은 Secure 없이 쓰지 말 것. **브라우저 기본값에 의존하지 말 것(브라우저·버전마다 다름)**. CSRF 토큰 대체가 아니라 심층 방어
- 접두사: 세션 ID에 `__Host-` 권장. 예: `Set-Cookie: __Host-SessionID=<값>; Secure; HttpOnly; SameSite=Strict; Path=/`

### 3-6. 토큰 저장 위치 (localStorage vs HttpOnly 쿠키)
- OWASP Session Management CS(HTML5 Web Storage API 절, 경고 박스): "인증 토큰·세션 ID·JWT·리프레시 토큰 등 자격 증명을 **localStorage나 sessionStorage에 저장하지 말 것**. 출처 안의 모든 JS가 접근할 수 있어 XSS 하나로 모든 토큰이 노출된다. **`HttpOnly; Secure; SameSite=Strict` 쿠키(권장)** 또는 BFF(Backend-for-Frontend) 패턴을 쓸 것"
- OWASP HTML5 Security CS: "세션 식별자를 local storage에 저장하지 말 것(항상 JS로 접근 가능). 쿠키는 httpOnly 플래그로 이 위험을 줄일 수 있다." "XSS 하나로 이 객체의 데이터를 전부 훔칠 수 있다" — https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html
- 같은 Session CS "Web Workers": 워커 메모리에 비밀을 두는 것도 XSS에 안전하게 만들지 않음. HttpOnly 쿠키나 토큰을 보관하는 백엔드를 선호

---

## 주의 (입문자 영상에서 단정하면 틀리는 지점)

1. **"RFC 6265bis가 새 쿠키 표준(RFC xxxx)이다"는 틀림.** 2026-12-09 현재 RFC 번호 없음, RFC 편집 대기(RFC Ed Queue). 현행 RFC는 6265. 말할 땐 "개정안(6265bis)"
2. **"SameSite 기본값은 Lax"는 브라우저마다 다름.** Chrome·Edge만 기본 Lax(그것도 2분 POST 허용판). Firefox는 플래그, Safari는 미적용. → "크롬 등 일부 브라우저는 기본 Lax", OWASP도 "기본값에 의존하지 말고 명시"
3. **"서드파티 쿠키는 이제 다 막혔다/크롬이 없앴다"는 틀림.** 크롬은 2025-04에 폐지 계획을 접어 **기본 허용**(시크릿 모드만 기본 차단). Safari는 기본 전면 차단, Firefox는 차단이 아니라 사이트별 **분리**(Total Cookie Protection)
4. **"쿠키는 4KB, 도메인당 50개까지"는 상한처럼 말하면 틀림.** RFC 수치는 브라우저가 지원해야 할 **최소치**. 실제 한도는 브라우저마다 다름. 6265bis는 이름+값 4096바이트 초과 시 거부
5. **"Expires 없으면 브라우저 닫을 때 삭제"는 단정 금지.** 세션의 끝은 "브라우저가 정의"한다고 RFC가 명시(세션 복원 기능 등으로 남을 수 있다는 건 해석 — 영상에선 "기본적으로"로 충분) → "기본적으로"로 완화
6. **"Expires와 Max-Age 중 Expires가 우선"은 틀림** → Max-Age 우선. 또 6265bis·브라우저는 수명을 최대 400일로 줄일 수 있음
7. **"Path로 쿠키를 보호한다"는 틀림.** RFC·MDN 모두 Path는 보안 수단이 아니라고 명시
8. **"Domain을 지정하면 더 안전"은 반대.** 지정하면 하위 도메인까지 전송 → 생략(host-only)이 더 제한적
9. **"innerHTML에 넣은 `<script>`가 실행된다"는 틀림.** script 태그는 실행 안 되지만 `<img onerror>` 등으로 실행됨. 예제는 `onerror`로 보여줄 것
10. **"setHTML()로 해결, 모든 브라우저 지원"은 틀림.** Chrome 146+·Firefox 148+만, Safari 미지원(Baseline 아님). 입문 영상 권장 해법은 `textContent` / DOMPurify / 프레임워크 자동 이스케이프
11. **Trusted Types는 "크롬 전용"이 더 이상 아님** — Firefox 148·Safari 26 지원, Baseline 2026
12. **"X-XSS-Protection 헤더를 켜라"는 틀림.** 폐기됐고 주요 브라우저에서 제거됨, 오히려 취약점을 만들 수 있음 → CSP
13. **"CSP만 있으면 XSS 끝"은 OWASP가 안티패턴으로 지목.** CSP는 심층 방어
14. **"React 쓰면 XSS 안전"은 단정 금지.** 기본 자동 이스케이프지만 `dangerouslySetInnerHTML`·URL 값 등 예외 → "기본적으로"
15. **"OWASP Top 10에 XSS 항목이 따로 있다"는 틀림.** 2025에선 **A05 Injection** 안에 CWE-79로 포함(2017 A7 별도 항목·2021 A03 통합 이력은 이번에 원문을 다시 확인하지 않음 — 영상에서 언급하려면 확인 필요)
16. **"HttpOnly가 XSS를 막는다"는 틀림.** 스크립트는 그대로 실행되고, 쿠키 **값을 읽어 가는 것**만 막음. XSS가 fetch로 요청하면 HttpOnly 쿠키도 자동으로 실림
17. **"HttpOnly 쿠키는 요청에도 안 실린다"는 틀림.** JS가 보낸 fetch/XHR 요청에도 실림(그래서 세션 유지가 됨)
18. **"document.cookie로 `HttpOnly`를 붙여 만들 수 있다"는 틀림.** 6265bis에 따라 쿠키 자체가 무시됨. 서버의 Set-Cookie만 가능
19. **"HttpOnly 쿠키는 사용자가 못 본다"는 틀림.** MDN: 기본적으로 모든 쿠키 값은 최종 사용자가 보고 바꿀 수 있고, 클라이언트 디스크에 접근할 수 있는 사람은 읽고 수정할 수 있다. HttpOnly가 막는 건 페이지 스크립트(JS)의 접근뿐
20. **"토큰을 localStorage에 둬도 HTTPS면 안전"은 OWASP 입장과 반대.** OWASP는 localStorage/sessionStorage에 토큰 저장 금지, HttpOnly·Secure·SameSite 쿠키 또는 BFF 권장. 단, 쿠키 방식은 CSRF 대책(SameSite·CSRF 토큰)이 함께 필요

---

## 출처 목록 (모두 2026-12-09 확인)
- RFC 6265: https://www.rfc-editor.org/rfc/rfc6265
- RFC 6265bis Datatracker: https://datatracker.ietf.org/doc/draft-ietf-httpbis-rfc6265bis/ (본문 -22: https://www.ietf.org/archive/id/draft-ietf-httpbis-rfc6265bis-22.txt)
- WHATWG HTML document.cookie: https://html.spec.whatwg.org/multipage/dom.html#dom-document-cookie
- WHATWG HTML HTML 삽입 메서드(setHTML): https://html.spec.whatwg.org/multipage/dynamic-markup-insertion.html
- WICG Sanitizer API(병합 안내): https://wicg.github.io/sanitizer-api/
- W3C CSP Level 3: https://www.w3.org/TR/CSP3/
- W3C Trusted Types: https://w3c.github.io/trusted-types/dist/spec/
- MDN Cookies 가이드: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies
- MDN Set-Cookie: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie
- MDN document.cookie: https://developer.mozilla.org/en-US/docs/Web/API/Document/cookie
- MDN Cookie Store API: https://developer.mozilla.org/en-US/docs/Web/API/Cookie_Store_API
- MDN Third-party cookies: https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Third-party_cookies
- MDN CHIPS: https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Privacy_sandbox/Partitioned_cookies
- MDN XSS: https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/XSS
- MDN innerHTML: https://developer.mozilla.org/en-US/docs/Web/API/Element/innerHTML
- MDN setHTML / Sanitizer API: https://developer.mozilla.org/en-US/docs/Web/API/Element/setHTML , https://developer.mozilla.org/en-US/docs/Web/API/HTML_Sanitizer_API
- MDN Trusted Types: https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API
- MDN X-XSS-Protection: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-XSS-Protection
- MDN browser-compat-data: https://github.com/mdn/browser-compat-data (`http/headers/Set-Cookie.json`, `api/Element.json`, `api/Sanitizer.json`, `api/TrustedTypePolicyFactory.json`, `http/headers/X-XSS-Protection.json`, `api/CookieStore.json`)
- OWASP XSS: https://owasp.org/www-community/attacks/xss/
- OWASP Types of XSS: https://owasp.org/www-community/Types_of_Cross-Site_Scripting
- OWASP XSS Prevention CS: https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html
- OWASP DOM based XSS Prevention CS: https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html
- OWASP Session Management CS: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
- OWASP HTML5 Security CS: https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html
- OWASP HttpOnly: https://owasp.org/www-community/HttpOnly
- OWASP Top 10:2025, A05 Injection: https://owasp.org/Top10/2025/ , https://owasp.org/Top10/2025/A05_2025-Injection/
- web.dev Strict CSP: https://web.dev/articles/strict-csp
- Privacy Sandbox 2025-04-22: https://privacysandbox.google.com/blog/privacy-sandbox-next-steps
- Privacy Sandbox 2025-10-17: https://privacysandbox.com/news/update-on-plans-for-privacy-sandbox-technologies/
- WebKit 2020-03-24: https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/
