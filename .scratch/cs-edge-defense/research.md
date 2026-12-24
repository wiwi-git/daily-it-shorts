# 입구에서 수상한 요청 막기: 사실 확인과 그릴링 결정

조사일: 2026-12-24 · 근거: RFC 원문, Cloudflare · AWS 공식 문서. 각 문서의 관련 부분을 검색해 읽었고, 전문을 다 읽지는 않았다.

## 사실 확인

| # | 주장 | 판정 | 출처 |
|---|---|---|---|
| 1 | 예매 요청은 보통 캐시로 답하지 않는다 | 맞음. Cloudflare는 기본으로 GET이 아닌 요청과 `private` · `no-store` 응답을 캐시하지 않음 | developers.cloudflare.com/cache/concepts/default-cache-behavior |
| 2 | Anycast는 여러 곳이 같은 주소를 쓰고, 그중 한 곳으로 연결된다 | 맞음. 받는 범위는 지리가 아니라 네트워크 위상 기준이라 대본에서 밝힘 | RFC 4786 §2 |
| 3 | Anycast는 공격을 나눠 받는 데 도움이 된다 | 맞음. 공격을 노드 주변 지역으로 가두는 효과로 설명함 | RFC 4786의 도입 목적 목록 |
| 4 | WAF는 웹 · API 요청을 규칙과 비교한다 | 맞음. 알려진 공격의 관리형 규칙, 봇 점수 같은 탐지, 사용자 규칙으로 구성 | developers.cloudflare.com/waf/concepts |
| 5 | 봇 점수 1~99, 낮을수록 자동 가능성 | 맞음. 1 자동, 2~29 자동 가능성 높음, 30~99 사람 가능성 높음. Cloudflare만의 기준 | developers.cloudflare.com/bots/concepts/bot-score |
| 6 | 정체를 밝히고 규칙을 지키는 봇을 따로 구분한다 | 맞음(Verified bot) | developers.cloudflare.com/bots/concepts/bot/verified-bots |
| 7 | 확인 토큰은 서버가 검증해야 한다 | 맞음. Turnstile은 서버 검증이 필수, 5분 유효, 1회용 | developers.cloudflare.com/turnstile/get-started/server-side-validation |
| 8 | 인증 정보가 없거나 유효하지 않으면 401 | 맞음 | RFC 9110 §15.5.2 |
| 9 | 게이트웨이에서 접근 확인과 횟수 제한을 할 수 있다 | 맞음 | AWS API Gateway 개발자 안내서(접근 제어, 스로틀링) |
| 10 | 429와 `Retry-After` | 맞음. 헤더는 선택이라 "함께 보내면"으로 말함. 사용자 식별 · 세는 방법은 표준이 정하지 않음 | RFC 6585 §4 |
| 11 | 토큰 버킷은 통의 크기로 순간 요청을, 채우는 속도로 평균을 정한다 | 맞음 | AWS API Gateway 스로틀링 |
| 12 | 횟수 제한은 조금 넘겨 통과할 수 있다 | 맞음. Cloudflare는 집계가 몇 초 늦을 수 있고 데이터 센터마다 따로 셈. AWS는 목표치라고 설명 | developers.cloudflare.com/waf/rate-limiting-rules, 같은 경로의 request-rate |
| 13 | 한 IP를 여러 사람이 쓰면 무고한 사람도 막힌다 | 맞음 | blog.cloudflare.com/detecting-cgn-to-reduce-collateral-damage |
| 14 | 새 규칙은 기록만 하며 시험한 뒤 막는다 | 맞음. AWS WAF는 count 모드로 시험한 뒤 켜라고 권함 | AWS WAF 개발자 안내서(Testing and tuning) |
| 15 | 원본 서버는 CDN 주소만 허용하고 인증을 함께 둔다 | 맞음. IP 대역은 여러 고객이 함께 쓰므로 허용 목록만으로는 부족 | developers.cloudflare.com/fundamentals/concepts/cloudflare-ip-addresses |

통신사 공유 IP(CGNAT)는 그렇지 않은 IP보다 횟수 제한에 세 배 더 자주 걸렸다(13번과 같은 글, 원문 확인). 한 회사의 측정값이라 나레이션에는 넣지 않고, 필요하면 `who` 화면 메모로 출처와 함께 쓴다.

원문을 따로 대조하지 않은 일반 설명: CDN · 캐시의 정의, 네트워크 방화벽과 웹 방화벽의 차이, 캡차, 게이트웨이의 라우팅 역할. 제작 전 내용 검토에서 다시 확인한다.

## 예제 실행 (Node.js v24.11.1, 세 번 모두 같음)

- `client.mjs`: `kim 200` ×5 → `kim 429` ×2 → `lee 200`
- 이어서 kim으로 한 번 더 요청하면 `429`, `Retry-After: 10`
- 창은 그 사용자의 첫 요청에서 시작한다. 그래서 경계에 몰리는 최대 횟수는 10번이 아니라 9번(직전 4 + 직후 5)이다
- 오래된 사용자를 표에서 지우지 않는 연습용 코드다

## 그릴링 결정 (2026-12-24)

1. 가로 16:9 한 편
2. 기존 공용 도구는 고치지 않고 짧은 영상용으로 둔다. 긴 영상용 도구를 복사해 새로 만든다(사용자 제안)
3. CDN · 캐시 · Anycast는 짧게, BGP · RPKI는 제외
4. Node.js 횟수 제한 예제 하나, 토큰 버킷은 그림
5. 말 속도는 쇼츠와 같은 1.2배(사용자 결정, 추천안은 1배였음)
6. 본문은 일반 용어, 제품 이름은 예시로만
7. 폴더 `cs-edge-defense`, 제목에 `#shorts` 없음

초안과 달라진 점: 1.2배로 읽으니 약 8분 24초로 짧아져 `tune`(오탐 줄이기)과 `walk`(요청 네 개 따라가기)를 더했다. 코드 장면은 서버와 클라이언트로 나눴다. 15개에서 18개가 됐다.

## 내용 검토 (2026-12-24, 사용자 요청)

RFC 상태 정보와 Cloudflare · AWS · Google · OWASP · MDN의 현재 문서를 다시 조회했다. 아래 수정안 1~5는 모두 대본에 반영했다(사용자 결정). map의 1번은 "캐시에서 응답을 찾기 전에 웹 방화벽이 먼저 검사하는 경우가 많아요"로 적었다. 이어서 사용자 요청으로 부정확한 용어를 고쳤다: 콘텐츠를 나눠 둠 → 복사본, 보관 시간 → 유효 시간, 네트워크 길 → 경로, 문 → 포트 번호, 공격 모양 → 패턴, SQL 인젝션 · 인증 · 인가 용어 명시.

### 고칠 것

1. **map · cache: CDN 다음에 웹 방화벽이 온다는 순서.** Cloudflare는 WAF 규칙이 캐시보다 먼저 돌고, AWS도 WAF를 캐시 확인보다 먼저 처리한다. 캐시로 답하는 요청도 검사를 받는다는 뜻이라, 지금의 "캐시로 못 답한 요청을 다음 관문이 살핀다"는 흐름과 다르다. 출처: developers.cloudflare.com/cache/interaction-cloudflare-products/waf-snippets, aws.amazon.com/blogs/networking-and-content-delivery/charting-the-life-of-an-amazon-cloudfront-request
   - map 끝: "실제로는 씨디엔과 웹 방화벽이 같은 곳에서 함께 돌고, 방화벽이 캐시보다 먼저 검사하는 경우가 많아요. 여기서는 역할별로 나눠서 차례로 볼게요."
   - cache 끝: "이런 요청은 서버의 힘을 직접 쓰기 때문에, 수상한 요청을 골라내는 일이 더 중요해요."
2. **origin: "관문을 하나도 거치지 않아요", "씨디엔의 주소에서 온 연결만 허용".** 우리 그림에서 원본 서버 바로 앞은 CDN이 아니라 게이트웨이다. 직접 접속으로 건너뛰는 관문도 구성에 따라 다르다.
   - "누군가 그 주소로 곧장 요청하면, 앞에 세운 관문을 건너뛰게 돼요. … 바로 앞 관문에서 온 연결만 허용하고, …"
3. **challenge: "그림을 고르는 캡차가 대표적이고".** OWASP는 그림 캡차를 기계도 풀 수 있고 접근성이 나빠 마지막 수단으로 보라고 한다. Cloudflare는 그림 퍼즐을 쓰지 않는다. 출처: OWASP Bot Management and Anti-Automation Cheat Sheet, developers.cloudflare.com/cloudflare-challenges
   - "예전에는 그림을 고르는 캡차를 많이 썼는데, 요즘은 기계도 잘 풀고 사람은 불편해서, 브라우저가 뒤에서 조용히 확인하는 방식을 많이 써요."

### 다듬을 것

4. **who: "로그인 뒤에는 계정을 기준으로".** OWASP는 IP와 계정 등 여러 기준에 제한을 함께 걸라고 한다. "로그인 뒤에는 계정 기준을 더하는 식으로"가 정확하다
5. **anycast: "공격이 한꺼번에 몰려도".** 나뉘는 것은 여러 지역에서 오는 공격이다. "여러 지역에서 공격이 몰려와도"로 바꾼다

### 그대로 맞는 것

- RFC 4786 · 6585 · 9110 · 9111은 대체되거나 갱신되지 않았다. `RateLimit` 헤더는 아직 초안(draft-ietf-httpapi-ratelimit-headers-12, 2026-11-20)이라 다루지 않는다
- 봇 점수 구간(1 / 2~29 / 30~99)은 2026-12-18에 갱신된 문서에서도 같다
- 확인 토큰의 서버 검증 · 1회용은 Cloudflare(5분)와 Google reCAPTCHA(2분)가 같다. 시간은 제품마다 달라 대본의 "짧은 시간"이 맞다
- 횟수 제한이 정확한 상한이 아니라는 설명은 AWS WAF 문서도 같다
- 예매 매크로는 OWASP가 자동화 위협 OAT-005 Scalping으로 분류한다
- CDN의 정의(MDN), 게이트웨이의 라우팅 · 인증 · 횟수 제한(Microsoft), 여러 겹 방어(OWASP)를 확인했다

### 확인하지 못한 것

- 네트워크 방화벽은 주로 주소 · 포트를 본다는 비교 문장: NIST SP 800-41의 소개 페이지만 열렸고 본문은 대조하지 못했다. 대본은 "주로"로 완화돼 있다

### 대본 다듬기 (2026-12-24, 사용자가 추천안 모두 반영하기로 결정)

- bot: 점수 범위와 제품 이름은 화면 메모로만. bucket: 토큰의 구분은 화면 메모로 옮김
- anycast를 cdn 바로 뒤로 옮김(cdn → anycast → cache → waf). outro는 관문마다 한 문장으로 줄임

### 독립 사실 검증 (2026-12-24, 새 에이전트. 기존 기록을 보지 않고 대본 전체를 다시 확인)

사용자 결정으로 6개 모두 반영했다. 1~3은 직접 다시 확인했다.

1. code_server "내 컴퓨터에서만": `.listen(3000)`은 모든 네트워크 인터페이스에서 받는다(`lsof`로 `*:3000` 확인). 코드를 `.listen(3000, "localhost")`로 바꿈
2. cdn "미리 가져다 두면": 확인한 CDN(Google Cloud CDN, CloudFront)은 요청이 왔을 때 채운다. "미리"를 빼고 cache에 첫 요청 때 채운다는 문장을 더함
3. who "조금 넘겨": AWS WAF는 감지까지 몇 분 걸릴 수 있다고 적는다. "조금"을 빼고 집계 지연을 더함
4. walk: "요청 네 개" → "네 가지 경우", 429는 예제 서버의 규칙이라고 밝힘
5. map: 대기열 위치도 서비스마다 달라 "오늘 볼 구조에서는"을 더함
6. auth: OWASP Microservices Security Cheat Sheet는 각 서비스가 인가를 반드시 하라고 한다

네트워크 방화벽이 "주로" 주소와 포트를 본다는 문장은 검증 에이전트가 NIST SP 800-41r1에서 확인했다고 보고했다(직접 다시 열어 보지는 않음).
직접 근거를 찾지 못한 것: 조용한 확인 방식을 "많이" 쓴다는 통계, 112의 상황실 연결 방식, 예매 요청을 "보통" 캐시로 답하지 않는다는 업계 관행. 반대 근거도 없어 유지한다.
