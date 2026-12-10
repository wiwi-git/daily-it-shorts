# 사실 확인: JWT

2026-12-10 · 원문을 직접 받아서 확인함(RFC는 rfc-editor.org의 txt, OWASP·Node.js는 공식 페이지). 인용은 짧게 줄였다.

참고: 스펙에 적힌 OWASP "JSON Web Token for Java Cheat Sheet" URL은 지금 **`JSON_Web_Token_Cheat_Sheet.html`로 리다이렉트**된다. 내용도 자바 전용이 아니라 일반 JWT 문서로 바뀌었다. 아래 OWASP JWT 인용은 모두 새 페이지 기준이다.

- RFC 7519: https://www.rfc-editor.org/rfc/rfc7519
- RFC 7515: https://www.rfc-editor.org/rfc/rfc7515
- RFC 7518: https://www.rfc-editor.org/rfc/rfc7518
- RFC 8725: https://www.rfc-editor.org/rfc/rfc8725
- OWASP JWT: https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html
- OWASP HTML5: https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html
- OWASP Session: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
- Node.js: https://nodejs.org/api/buffer.html , https://nodejs.org/api/crypto.html

---

## 1. RFC 7519 발행 시기 · 정의 · 읽는 법

**결론**: 2015년 5월에 나온 IETF Standards Track 문서다. 정의는 "두 당사자 사이에 전달할 클레임을 표현하는 짧고 URL에 안전한 수단"이다. 권장 발음은 "jot"(조트)로 **명시돼 있다**.

**근거**
- 머리말: `Request for Comments: 7519` · `Category: Standards Track` · `May 2015`
- Abstract: "a compact, URL-safe means of representing claims to be transferred between two parties"
- §1 Introduction: "The suggested pronunciation of JWT is the same as the English word "jot"."

**대본 반영 제안**
- 도입 정의 "두 당사자가 주고받을 클레임을 짧은 문자열 하나에 담는 형식"은 Abstract와 맞다. "URL에 그대로 넣을 수 있는"을 덧붙여도 된다(선택).
- 출처 칩 `IETF RFC 7519 (2015)`는 정확하다.
- 나레이션은 "제이더블유티"로 읽어도 틀리지 않는다. RFC가 "jot"를 *권장*하므로, 원하면 화면 메모로 "표준 문서가 권하는 발음은 '조트'"를 한 줄 넣을 수 있다. 넣지 않아도 사실 오류는 아니다.

## 2. JWT는 "암호화"인가 (JWS / JWE)

**결론**: JWT의 클레임은 **JWS로 서명(또는 MAC)**하거나 **JWE로 암호화**할 수 있다. 이 영상의 토큰(HS256)은 JWS다. 서명된 JWT는 무결성은 주지만 기밀성은 주지 않는다. 그래서 "JWT는 암호화가 아니다"라고 단정하면 틀리다. **"서명만 한 JWT"**처럼 범위를 한정해야 맞다.

**근거**
- RFC 7519 Abstract/§1: 클레임은 JWS의 payload 또는 JWE의 plaintext로 쓰여 "digitally signed or integrity protected … and/or encrypted"
- RFC 7519 §3: JWS면 "the claims are digitally signed or MACed", JWE면 "the claims are encrypted"
- RFC 7515 §1: JWS는 "integrity protection for an arbitrary sequence of octets"를 제공한다(기밀성 언급 없음)
- RFC 7519 §12 Privacy: "Omitting privacy-sensitive information from a JWT is the simplest way…"
- OWASP JWT, "Signed JWTs are not confidential": "The payload is only base64url encoded, not encrypted"
- 같은 절: "anyone who obtains the token can read every claim"

**대본 반영 제안**
- decode `.warn`: "서명만 한 JWT는 암호화가 아니다 → 토큰을 손에 넣은 누구나 페이로드를 읽는다 → 비밀번호·개인정보를 넣지 않는다".
- 나레이션 예: "페이로드는 베이스64 유알엘로 바꿨을 뿐, 암호화한 게 아니에요. 토큰을 가진 사람은 누구나 읽을 수 있어요."
- "누구나"는 "토큰을 손에 넣은 누구나"로 한정하는 편이 정확하다(OWASP 표현과 같음).
- 서명 장면에 "서명은 위조를 알아낼 뿐, 내용을 숨기지 않는다"를 두면 JWE와도 충돌하지 않는다. JWE는 범위 밖이므로 "내용을 숨기는 암호화 JWT(JWE)도 따로 있다" 정도의 메모는 선택이다.

## 3. `exp` 클레임과 NumericDate · `<=` 비교

**결론**: NumericDate는 1970-01-01T00:00:00Z(UTC)부터 센 **초**다(윤초 무시). `exp`는 그 시각 **"이거나 그 이후"(on or after)**에는 받아들이면 안 된다. 현재 시각은 `exp` **이전**이어야 한다. 따라서 `exp <= now → 만료`는 **정확하다**. 예제에서 `now = NOW + 3600 = exp`일 때 `만료`가 나오는 것도 RFC와 맞는다.

**근거**
- RFC 7519 §2 NumericDate: "the number of seconds from 1970-01-01T00:00:00Z UTC"
- RFC 7519 §4.1.4: "the expiration time on or after which the JWT MUST NOT be accepted"
- 같은 절: "the current date/time MUST be before the expiration date/time"
- 같은 절: 시계 오차를 위해 "some small leeway, usually no more than a few minutes"를 둘 수 있고, `exp`는 OPTIONAL이다

**대본 반영 제안**
- 화면 메모 "`exp`는 초 단위 시각(NumericDate)"은 그대로 쓴다. "1970년 1월 1일(UTC)부터 센 초"로 풀어도 된다.
- 나레이션에서 "그 시각이 **지나면**"보다 "그 시각이 **되면**" 만료라고 하는 편이 RFC("on or after")와 딱 맞는다. 예제는 정확히 그 시각(`NOW + 3600`)에 검증하므로 "그 시각이 되는 순간부터 만료"라고 말하면 화면과 어긋나지 않는다.
- 스펙 확인: `NOW = 1767225600`은 2026-01-01T00:00:00Z가 맞다(Node로 확인).

## 4. RFC 7518 HS256 · `none`, RFC 8725 알고리즘 검증

**결론**
- `HS256` = "HMAC using SHA-256"(구현 요구 Required). `none` = "No digital signature or MAC"(Optional). `none`은 §3.6에서 정의한다.
- `none`(Unsecured JWS)은 서명 값이 빈 문자열이어야 하고, 구현은 **기본으로 받아들이면 안 된다**.
- RFC 8725는 **2020년 2월** BCP 225이며 RFC 7519를 갱신(Updates)한다. 라이브러리는 호출자가 허용 알고리즘 목록을 정하게 해야 하고, 그 밖의 알고리즘을 쓰면 안 된다.
- **스펙과 충돌할 수 있는 점**: RFC 7518 §3.2는 HS256 키를 **256비트 이상**으로 하라고 MUST로 요구한다. RFC 8725 §3.5는 사람이 외울 수 있는 비밀번호를 HS256 키로 직접 쓰지 말라고 한다(MUST NOT). 예제 비밀키 `'my-secret'`은 9바이트(72비트)라서 **이 요구를 어긴다**. 설명용 예제로는 괜찮지만 메모가 필요하다.

**근거**
- RFC 7518 §3.1 표: "HS256 | HMAC using SHA-256 | Required", "none | No digital signature or MAC | Optional"
- RFC 7518 §3.2: "A key of the same size as the hash output (for instance, 256 bits …) or larger MUST be used"
- RFC 7518 §3.6: "Implementations MUST NOT accept Unsecured JWSs by default."
- RFC 7519 §6: Unsecured JWT는 `"alg":"none"`이고 서명 값은 빈 문자열
- RFC 8725 머리말: `BCP: 225`, `Updates: 7519`, `February 2020`
- RFC 8725 §2.1: "The algorithm can be changed to "none" by an attacker"
- RFC 8725 §3.1: Libraries "MUST NOT use any other algorithms" (호출자가 지정한 목록 밖)
- RFC 8725 §3.5: "human-memorizable passwords MUST NOT be directly used as the key"
- OWASP JWT "Unsecured JWTs": "Make sure that "alg":"none" is not accepted by your JWT parser."
- OWASP JWT "MAC": "Do not use a password as MAC secret."

**대본 반영 제안**
- trap ①의 `알고리즘 거부` 시연과 메모 "`algorithms: ['HS256']`처럼 알고리즘을 고정"은 RFC 8725 §3.1, OWASP와 맞는다.
- "`alg: none`은 서명이 없다는 뜻"이라는 설명은 정확하다(RFC 7518 §3.6, RFC 7519 §6). 단, `none` 자체가 "금지된 값"은 아니다. 다른 수단으로 보호될 때만 쓰는 값이다(RFC 8725 §3.2). 그래서 "검증하는 쪽은 `none`을 받아들이면 안 된다"고 말하는 편이 정확하다.
- 예제 키에 메모를 단다(sign 장면 `.note` 또는 trap 메모 한 줄): "실제 비밀키는 비밀번호 같은 짧은 문자열이 아니라, 32바이트 이상 무작위 값". 근거는 RFC 7518 §3.2, RFC 8725 §3.5다. 넣지 않으면 시청자가 `'my-secret'` 같은 키를 그대로 따라 쓸 수 있다.

## 5. 서명 입력과 Base64url(패딩 없음)

**결론**: 맞다. JWS 서명 입력은 `ASCII(BASE64URL(UTF8(JWS Protected Header)) || '.' || BASE64URL(JWS Payload))`이다. HS256은 이 입력에 공유 키로 HMAC SHA-256을 계산하고, 그 출력이 JWS Signature다. Base64url은 RFC 4648 §5의 URL 안전 문자 집합을 쓰고, 끝의 `=`를 모두 뺀다. 초안 코드 `hmac(\`${h}.${p}\`)`는 이 정의와 정확히 같다. 토큰 문자열도 스펙 값과 같게 재현했다(Node v24.11.1).

**근거**
- RFC 7515 §2 "JWS Signing Input": "ASCII(BASE64URL(UTF8(JWS Protected Header)) || '.' || BASE64URL(JWS Payload))"
- RFC 7515 §5.1 5단계(생성) · §5.2 8단계(검증)에 같은 식이 나온다
- RFC 7515 §2 "Base64url Encoding": "with all trailing '=' characters omitted"
- RFC 7518 §3.2: "using the JWS Signing Input as the "text" value, and using the shared key"
- RFC 7519 §3: JWT는 "URL-safe parts separated by period ('.') characters"

**대본 반영 제안**
- "HS256 = 헤더.페이로드를 비밀키로 HMAC-SHA256 계산"은 그대로 써도 된다. 더 정확히 말하면 "Base64url로 바꾼 헤더와 페이로드를 점으로 이은 문자열"이다.
- 세 부분이 점으로 나뉜다는 설명은 JWS Compact Serialization 기준이다. JWE는 다섯 부분이다. 영상 범위가 JWS이므로 "서명한 JWT는 세 부분"이라고 하면 충분하다(선택).

## 6. OWASP: 무효화 · 짧은 만료 · 보관 위치

**결론**
- **무효화**: OWASP JWT는 JWT를 "stateless" 세션으로 쓰면 무효화 방법이 따로 있어야 하고, denylist를 두면 더 이상 완전한 stateless가 아니라고 한다. 짧은 만료는 "토큰 재사용"을 줄이는 대책으로 나온다. denylist(`jti`·`iss` 기준)와 Token Status List도 소개한다. 또 JWT를 stateless 세션에 쓰는 것은 "frowned upon"(달갑지 않게 여겨짐)이라고 적는다.
- **보관**: Session Management Cheat Sheet는 **JWT를 포함한 인증 토큰을 `localStorage`·`sessionStorage`에 두지 말라**고 경고한다. 같은 출처의 모든 자바스크립트가 읽을 수 있어서 XSS 하나로 토큰이 모두 새기 때문이다. 대신 `HttpOnly; Secure; SameSite=Strict` 쿠키(권장)나 BFF 패턴을 쓰라고 한다. HTML5 Security Cheat Sheet도 XSS 한 번으로 이 저장소의 데이터를 모두 훔칠 수 있다고 한다.
- **스펙과 다른 점**: 스펙은 HttpOnly 쿠키를 "담기도 한다"고 약하게 썼다. OWASP는 쿠키를 **권장(preferred)**한다. 또 sessionStorage도 localStorage와 같은 이유로 금지 대상이다.
- **HttpOnly의 한계 · CSRF**: OWASP는 HttpOnly가 쿠키의 기밀성만 지킨다고 한다. XSS와 CSRF가 결합하면 브라우저가 쿠키를 자동으로 보낸다. SameSite는 CSRF에 대한 심층 방어일 뿐 CSRF 토큰을 대신하지 않는다.
- **스펙의 OWASP JWT 출처 문제**: 새 OWASP JWT 페이지에는 localStorage 보관에 관한 절이 **없다**(예전 Java 판의 "Token Storage on Client Side" 내용이 빠짐). 보관 문구의 근거는 **Session Management**와 **HTML5 Security** 시트로 바꿔 단다.

**근거**
- OWASP JWT "Not using JWTs": "you will need a solution for managing session invalidation"
- 같은 절: denylist를 두면 "user sessions won't be completely stateless anymore"
- OWASP JWT "JWT denylist": "Token reuse can be mitigated by using short expiration time in the JWT."
- OWASP JWT Introduction: stateless 세션 용도는 "frowned upon"
- OWASP Session "The localStorage API": "Do not store authentication tokens, session IDs, JWTs, … in `localStorage` or `sessionStorage`"
- 같은 절: "a single XSS vulnerability discloses every token"
- 같은 절: "Use `HttpOnly; Secure; SameSite=Strict` cookies (preferred)"
- OWASP Session "HttpOnly Attribute": "if an XSS attack is combined with a CSRF attack…" 요청에 쿠키가 포함된다
- OWASP Session "SameSite Attribute": "not as a replacement for a CSRF token"
- OWASP HTML5 "Local Storage": "A single Cross Site Scripting can be used to steal all the data in these objects"

**대본 반영 제안**
- trap ② `.warn`: "localStorage·sessionStorage에 두면 XSS 스크립트가 그대로 읽는다 → OWASP는 HttpOnly 쿠키를 권한다". "담기도 한다"를 "권한다"로 강화하는 것이 원문에 가깝다.
- 길이가 허락하면 한 줄 덧붙인다: "쿠키는 자동으로 보내지므로 CSRF 대책(SameSite 등)도 함께". 넣지 않으면 "HttpOnly 쿠키면 끝"으로 오해할 수 있다.
- session 카드의 "만료 전엔 무효화하기 어렵다 → 만료를 짧게"는 OWASP와 맞는다. "차단 목록을 두기도 하지만, 그러면 서버가 다시 상태를 갖는다"는 선택 사항이다(denylist 구현은 범위 밖).
- 스펙의 참고 문서 URL을 새 주소(`JSON_Web_Token_Cheat_Sheet.html`)로 바꾸는 것을 권한다.

## 7. Node.js `base64url` · `timingSafeEqual` · `createHmac`

**결론**
- `Buffer`의 `'base64url'` 인코딩은 **v15.7.0과 v14.18.0**에서 추가됐다. RFC 4648 §5를 따르고, 문자열로 바꿀 때 **패딩을 뺀다**. JWS의 Base64url 정의와 같다.
- `crypto.timingSafeEqual(a, b)`는 **v6.6.0**부터 있다. 상수 시간 알고리즘으로 바이트를 비교하고, HMAC 다이제스트 비교에 알맞다고 문서에 적혀 있다. 두 값의 바이트 길이가 다르면 **오류를 던진다**(길이를 먼저 확인해야 함).
- `crypto.createHmac(algorithm, key)`는 v0.1.94부터 있고, `'sha256'`을 예로 든다.
- 참고: RFC 7515 §10.9도 타이밍 차이를 피해야 한다고 한다. 따라서 `!==` 비교는 설명용이라는 스펙 판단이 맞다.

**근거**
- Node Buffer "Buffers and character encodings" 변경 이력: v15.7.0, v14.18.0 "Introduced `base64url` encoding."
- 같은 절: "When encoding a `Buffer` to a string, this encoding will omit padding."
- Node Crypto `crypto.timingSafeEqual`: "Added in: v6.6.0", "using a constant-time algorithm"
- 같은 절: "suitable for comparing HMAC digests"
- 같은 절: "An error is thrown if `a` and `b` have different byte lengths."
- RFC 7515 §10.9 Timing Attacks: "such timing differences must be avoided"

**대본 반영 제안**
- trap 메모(선택) 한 줄: "실무에서는 서명을 `===` 대신 `crypto.timingSafeEqual`로 비교하거나 라이브러리에 맡긴다". 화면에 넣는다면 나레이션에서도 이름을 말해야 한다(말한 것은 화면에, 화면에 둔 것은 필요할 때 말로).
- 길이를 아끼려면 "검증된 라이브러리를 쓴다" 메모 하나로 묶어도 사실 오류는 없다.

## 8. "세션은 서버가 저장, JWT는 저장하지 않음" 표현

**결론**: 기본 사용법 기준으로는 맞지만 단정하면 틀린다. OWASP 자체가 "stateless 세션"이라는 말을 따옴표로 쓰고, 무효화를 위해 denylist를 두면 서버가 다시 상태를 갖는다고 한다. 또 HS256에서는 서버가 **비밀키**를 가지고 있어야 검증할 수 있다. "아무것도 저장하지 않는다"보다 "**토큰마다 따로 저장하지 않는다**"가 정확하다.

**근거**
- OWASP JWT "Not using JWTs": JWT를 "stateless" 세션에 쓰면 무효화 수단이 필요하고, denylist를 두면 "won't be completely stateless anymore"
- OWASP JWT Introduction: stateless 세션 용도는 "frowned upon"
- RFC 7518 §3.2: HMAC은 "the shared key"로 계산한다(검증하는 쪽도 같은 키를 가져야 함)

**대본 반영 제안** (session `.vs` 카드)
- **세션 ID**: "서버가 세션을 저장하고 요청마다 찾는다 / 지우면 바로 로그아웃"
- **JWT**: "서버는 기본적으로 토큰을 따로 저장하지 않고 서명만 확인한다 / 대신 만료 전에 무효화하기 어렵다 → 만료를 짧게"
- 나레이션 예: "제이더블유티는 기본적으로 서버가 토큰을 따로 저장하지 않아요. 비밀키로 서명만 다시 확인하죠. 대신 만료 전에 무효화하기가 어려워서, 만료 시간을 짧게 잡아요."
- "세션 ID를 지우면 바로 로그아웃"은 서버 저장 세션의 일반적 특성이라 문제없다.

---

## 스펙과 충돌하거나 고칠 점 요약

1. **비밀키 `'my-secret'`이 RFC 7518 §3.2(256비트 이상 MUST)와 RFC 8725 §3.5(비밀번호를 HS256 키로 직접 쓰지 말 것)를 어긴다.** 예제는 유지하되 "실제 키는 32바이트 이상 무작위 값" 메모를 단다.
2. **OWASP JWT for Java 시트는 없어지고 일반 JWT 시트로 리다이렉트된다.** 새 시트에는 localStorage 보관 절이 없다. 보관 문구 근거는 Session Management · HTML5 Security 시트로 바꾼다.
3. **OWASP Session 시트는 JWT를 localStorage와 sessionStorage 모두에 두지 말고, HttpOnly·Secure·SameSite=Strict 쿠키를 "권장"한다.** "담기도 한다"보다 강하게 써도 된다.
4. **RS256 메모**: RS256은 RFC 7518에 정의된 실재 알고리즘이라 메모 자체는 사실이다. 다만 현재 OWASP JWT 시트의 공개키 서명 표는 RS256을 "Not recommended"로 분류한다(HS256은 "Recommended"). "공개키로 검증하는 방식(예: RS256)도 있다" 정도로 중립적으로 쓰고, 권장처럼 들리지 않게 한다.
5. `exp <= now → 만료`, NumericDate, 서명 입력, Base64url 패딩 없음, `alg:none` 거부, RFC 7519 2015년 5월, RFC 8725 2020년 2월 등 나머지는 스펙과 맞다.
6. RFC 7519는 권장 발음을 "jot"로 적어 두었다. "제이더블유티"로 읽어도 오류는 아니며, 메모로 소개할지는 선택이다.
