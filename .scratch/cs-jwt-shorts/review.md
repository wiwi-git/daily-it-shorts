# 내용 검토: JWT

검토일: 2026-12-10 · 대상: `cs-jwt-shorts/script.json`, `cs-jwt-shorts/build.py`(화면·예제), `cs-jwt-shorts/examples.txt`, `docs/glossary/web.md`
근거: [research.md](research.md)(RFC 7519 · 7515 · 7518 · 8725, OWASP, Node.js 문서 원문 확인)

별도 검토 에이전트는 실행하지 못해(자동 모드가 훅이 바꾼 입력을 확인하지 못함) 구현자가 research.md의 "대본 반영 제안"과 하나씩 대조했다. 독립 검토가 아니라는 점을 남겨 둔다.

## 반영함

- **개선 · sign**: 예제 키 `'my-secret'`은 72비트라 RFC 7518 §3.2(HS256 키는 256비트 이상 MUST)와 RFC 8725 §3.5에 어긋난다 → 화면 메모 "실제 키는 32바이트 이상 무작위 값", 나레이션 "실제 비밀키는 32바이트 이상의 무작위 값을 써요"
- **개선 · sign**: OWASP 현행 시트는 RS256을 권장하지 않는 쪽으로 분류한다 → 화면 메모에서 RS256 예시를 빼고 "공개키로 검증하는 방식도 있다"로 바꿨다(2차 검토), 나레이션은 "공개키로 검증하는 방식도 있어요"
- **개선 · decode**: "누구나 읽는다"를 "토큰을 가진 누구나"로 한정(OWASP 표현). "서명만 한 JWT는 암호화가 아니에요"로 JWE와 충돌하지 않게 했다
- **개선 · exp**: RFC 7519 §4.1.4 "on or after" → 나레이션 "그 시각이 되면 만료", 코드 `exp <= now`. 화면 설명은 "1970-01-01 UTC부터 센 초"(NumericDate 정의)
- **개선 · session**: HS256에서도 서버는 비밀키를 갖고 있으므로 "서버에 저장하지 않는다"를 "기본적으로 서버가 토큰을 따로 저장하지 않고 서명만 확인"으로 완화
- **개선 · store**: OWASP Session Management 시트는 JWT를 localStorage · sessionStorage 둘 다에 두지 말고 HttpOnly 쿠키를 권장(preferred)한다 → "담기도 한다"를 "오와스프는 … 권해요"로, 카드에 sessionStorage 추가. 같은 시트가 SameSite만으로는 CSRF 토큰을 대신하지 못한다고 하므로 경고 보조 문구를 "SameSite만으론 부족 · CSRF 토큰 등"으로
- **참고 · 근거 URL**: 스펙의 OWASP "JWT for Java" URL은 `JSON_Web_Token_Cheat_Sheet.html`로 넘어간다. 업로드 설명의 근거는 "OWASP JSON Web Token / Session Management Cheat Sheet"로 적었다

## 반영하지 않음

- **참고 · hook**: RFC가 권장 발음을 "jot"로 적는다. 나레이션 "제이더블유티"는 틀리지 않으므로 그대로 둔다(용어집 결정)
- **참고 · verify**: 서명 비교 `!==`는 상수 시간 비교가 아니다(실무는 `crypto.timingSafeEqual` 또는 라이브러리). trap 메모 "실무에서는 검증된 라이브러리"로 묶고 별도 줄은 넣지 않았다 — 화면에 넣으면 나레이션에서도 말해야 해서 길이가 늘어난다
- **참고 · trap**: `none` 자체는 금지 값이 아니라 "다른 수단으로 보호될 때만" 쓰는 값이다(RFC 8725 §3.2). 영상은 "검증하는 쪽이 HS256으로 고정해 거부한다"고만 말하므로 충돌하지 않는다

## 자동 대조로 확인한 것

- 예제 10개 중 실행 7개(나머지 3개는 보여 주기만)(decode · helpers · sign · verify · forge · exp · trap)의 출력이 기대 결과와 같다(빌드 대조)
- parts 화면의 토큰 세 부분 = helpers 출력(헤더) · sign 출력(서명)과 같은 문자열
- 코드 한 줄 33자 이하(빌드가 검사)
- 용어집: "JWT 토큰", "암호화된 토큰" 표현 없음

## 2차 검토: 최신 공식 자료 (2026-12-10)

원문을 직접 받아 대조했다(캐시 없이 새로 받음). 공식 문서 우선: IETF RFC · Internet-Draft, OWASP Cheat Sheet Series.

| 주장 (장면) | 근거 | 결과 |
|---|---|---|
| JWT 정의 · RFC 7519 (2015) (hook) | [RFC 7519](https://www.rfc-editor.org/info/rfc7519) Abstract, 2015년 5월 Proposed Standard | 맞음 |
| 서명만 한 JWT는 암호화가 아니다 (decode) | RFC 7519 §1 "digitally signed … and/or encrypted" — JWS와 JWE가 따로 있다 | 맞음 ("서명만 한"으로 한정해 둠) |
| `exp` 시각이 되면 만료, `<=` 비교 (exp) | RFC 7519 §4.1.4 "on or after which the JWT MUST NOT be accepted" | 맞음 |
| HS256 = HMAC SHA-256, 키는 256비트 이상 (helpers · sign) | [RFC 7518](https://www.rfc-editor.org/rfc/rfc7518) §3.2 "256 bits for HS256 or larger MUST" | 맞음 (32바이트 메모) |
| 비밀번호를 키로 쓰지 않는다 (sign 메모) | [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725) §3.5, [OWASP JWT](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html) MAC "Do not use a password as MAC secret" | 맞음 |
| 알고리즘 고정, `none` 거부 (trap) | RFC 8725 §3.1, RFC 7518 §8.5, OWASP JWT "Unsecured JWTs": `"alg":"none"`을 받지 않게 | 맞음 |
| HS256 사용 자체 (전체) | OWASP JWT 현행판 MAC 표: HS256 "Recommended" | 맞음 |
| 공개키 방식 예로 RS256 (sign 메모) | OWASP JWT 현행판 공개키 표: RS256 "Not recommended" (PS256 · ES384 · ML-DSA 쪽으로 이동) | **고침**: "공개키 방식(예: RS256)도 있다" → "공개키로 검증하는 방식도 있다" |
| 세션 무효화가 어렵다 → 만료를 짧게 (session) | OWASP JWT "Not using JWTs": stateless 세션엔 무효화 수단이 필요, deny list를 두면 완전한 stateless가 아님 | 맞음 |
| localStorage · sessionStorage 금지, HttpOnly 쿠키 권장 (store) | [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) "Do not store … JWTs … in localStorage or sessionStorage", `HttpOnly; Secure; SameSite=Strict` cookies (preferred) | 맞음 |

### 참고 (영상 수정 없음)

- **RFC 8725 개정판 진행 중**: [draft-ietf-oauth-rfc8725bis](https://datatracker.ietf.org/doc/draft-ietf-oauth-rfc8725bis/) -10(2026-08-21)이 IESG에 제출된 상태(마지막 갱신 2026-11-23)이고 아직 RFC가 아니다. 현행 기준은 RFC 8725다. 개정판도 알고리즘 검증(§3.1), 키 엔트로피 · 비밀번호를 HS256 키로 쓰지 말 것(§3.5), `none`은 다른 수단으로 보호될 때만(§3.2)을 유지하므로 영상 내용과 충돌하지 않는다
- **RFC 9864 (2025-10)**: [Fully-Specified Algorithms](https://www.rfc-editor.org/rfc/rfc9864)가 RFC 7518을 갱신했지만 다형적(polymorphic) 식별자를 정리하는 내용이라 HS256에는 영향이 없다
- **OWASP JWT 현행판의 추가 권고**: 하드코딩된 비밀키도 안 된다 → **반영**: sign 메모 "실제 키: 32바이트 이상 무작위 값, 코드에 적지 않기", 나레이션 "실제 비밀키는 32바이트 이상의 무작위 값을 쓰고, 코드에 직접 적지 않아요." (재렌더링 2:38, 검사 통과)
- **발음**: RFC 7519 §1은 "jot"을 제안한다. 나레이션 "제이더블유티"는 용어집 결정대로 유지
