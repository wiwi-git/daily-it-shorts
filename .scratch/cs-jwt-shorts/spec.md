# 스펙: CS — JWT (자바스크립트)

Status: resolved

## Problem Statement

시청자는 로그인 토큰으로 "JWT"라는 이름을 들어 봤지만 그 안이 어떻게 생겼는지 모른다. 서버가 그 토큰을 어떻게 믿는지도 모른다.

- 토큰이 `헤더.페이로드.서명` 세 부분을 점으로 이은 문자열이라는 것을 모른다
- 페이로드는 Base64url로 바꿨을 뿐 **암호화가 아니어서** 누구나 읽을 수 있다는 것을 모른다. 그래서 비밀번호 같은 값을 넣으면 안 된다
- 서명은 헤더와 페이로드를 비밀키로 계산한 값이라는 것을 모른다. 그래서 페이로드를 한 글자라도 고치면 검증에서 위조가 드러난다
- `exp` 클레임으로 유효 시간을 정한다는 것을 모른다
- 세션 ID 방식과 무엇이 다른지 모른다. 서버에 저장하지 않는 대신 만료 전에 무효화하기 어렵다
- 검증할 때 알고리즘을 고정해야 한다는 것(`alg: "none"` 거부)을 모른다. 토큰을 어디에 보관하는지가 XSS와 이어진다는 것도 모른다

이 내용을 실제로 실행한 결과로 보여 주는 3분 이하 세로 쇼츠 한 편이 필요하다. CS 시리즈 영상이며 편 번호는 매기지 않는다. **CS 편은 기본적으로 한 편 한 편이 독립된 강의**다. 쿠키 · XSS · HttpOnly 편을 전제하지 않고, 필요한 개념은 이 편 안에서 한 줄로 설명한다.

## Solution

"CS: JWT"를 다른 CS 웹 보안 편(HttpOnly · XSS)과 같은 형식으로 만든다. 디자인과 제작 방식도 같다. 언어는 **자바스크립트**이고, `tools/nodeshorts.py`로 Node.js 내장 `crypto`만 써서 실제로 실행한다. 외부 패키지는 설치하지 않는다.

- 영상 규격: 1080×1920, 3분 이하(목표 2:30 안팎), 1.2배 템포(TTS `ko-KR-SunHiNeural`, rate `+34%`)
- pill `CS · 웹 보안`, 폴더 `cs-jwt-shorts`, 상단 바 브랜드 `<em>JWT</em> 정리`
- 예시는 영상 전체에서 **토큰 하나**로 통일한다
  - 헤더 `{"alg":"HS256","typ":"JWT"}`, 페이로드 `{"sub":"minji","role":"user","exp":NOW + 3600}`, 비밀키 `'my-secret'`
  - `NOW = 1767225600`(2026-01-01 00:00 UTC)은 고정값이다. 실행할 때마다 결과가 같아야 하기 때문이다. 화면에는 "실제로는 현재 시각"이라는 메모를 단다
  - 만들어지는 토큰(2026-12-10 Node v24.11.1로 확인함):
    `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9` . `eyJzdWIiOiJtaW5qaSIsInJvbGUiOiJ1c2VyIiwiZXhwIjoxNzY3MjI5MjAwfQ` . `SCypSM7tb1lk7LFbM_92XxVlbujPS-c6FVqgitMljQE`
  - 위조 토큰: 페이로드의 `role`만 `admin`으로 바꾸고 서명은 그대로 둔다
  - `alg: none` 토큰: 헤더를 `{"alg":"none","typ":"JWT"}`로 바꾸고 위조 페이로드를 붙이며, 서명은 비운다
- 장면 9개, 진행 표시 5칸

| id | 장면 | 진행 칸 | 내용 | 실행 |
|---|---|---|---|---|
| hook | 도입 | — | 150px `.big` 제목 `<em>JWT</em>`. JSON Web Token은 두 당사자가 주고받는 클레임을 짧은 문자열 하나에 담는 형식이다. 출처 칩 `IETF RFC 7519 (2015)` | — |
| parts | 1. 구조 | 1 | 예시 토큰을 세 색으로 칠해 세 줄로 보여 준다. 헤더(알고리즘) · 페이로드(클레임) · 서명. 점(.)으로 나뉜다 | — |
| decode | 1. 누구나 읽는다 | 1 | `read(p)`는 Base64url을 되돌려 JSON으로 읽는다. 결과는 `{ sub: 'minji', role: 'user', exp: 1767229200 }`. `.warn`: 암호화가 아니다 → 비밀번호 · 개인정보를 넣지 않는다 | Node |
| sign | 2. 서명 | 2 | `b64` · `hmac` · `sign` 전체 코드. HS256 = 헤더.페이로드를 비밀키로 HMAC-SHA256 계산. 출력은 서명 부분. 파란 `.note`: 공개키로 검증하는 RS256도 있다 | Node |
| verify | 3. 검증 | 3 | `verify` 코드. 원본은 `통과`, `role:'admin'`으로 바꾼 위조는 `서명 불일치` | Node |
| exp | 3. 만료 | 3 | 같은 토큰을 `NOW + 3600` 시점에 검증하면 `만료`. `exp`는 초 단위 시각(NumericDate) | Node |
| session | 4. 세션과 비교 | 4 | `.vs` 카드. **세션 ID**: 서버가 저장하고 매번 찾는다 / 지우면 바로 로그아웃. **JWT**: 서버는 저장하지 않고 서명만 확인한다 / 만료 전엔 무효화하기 어렵다 → 만료를 짧게 | — |
| trap | 5. 주의 | 5 | ① `alg:none` 토큰 → `알고리즘 거부`(실행). 파란 `.note`: 실무에서는 검증된 라이브러리를 쓰고 `algorithms: ['HS256']`처럼 알고리즘을 고정한다(실행하지 않음). ② `.warn`: localStorage에 두면 XSS 스크립트가 그대로 읽는다 → HttpOnly 쿠키에 담기도 한다 | Node |
| outro | 정리 | — | 목록 전체를 먼저 보여 주고 나레이션에 맞춰 줄을 강조한다. 마지막에 👍 구독 · 좋아요 | — |

## User Stories

1. 시청자로서, 첫 화면에서 "CS · 웹 보안 / JWT"라는 주제를 바로 알고 싶다. 무엇을 배우는 영상인지 알 수 있기 때문이다.
2. 시청자로서, JWT가 JSON Web Token의 줄임말이고 클레임을 짧은 문자열에 담는 형식이라는 정의를 듣고 싶다. 정의를 먼저 잡고 시작할 수 있기 때문이다.
3. 시청자로서, IETF RFC 7519(2015)라는 출처를 보고 싶다. 근거 있는 내용으로 배울 수 있기 때문이다.
4. 시청자로서, 쿠키나 XSS 영상을 보지 않았어도 이 영상만으로 이해하고 싶다. 쇼츠는 어떤 편부터 볼지 모르기 때문이다.
5. 시청자로서, 실제 토큰 하나를 세 색으로 나눠 보고 싶다. 헤더 · 페이로드 · 서명이 어디서 끊기는지 한눈에 알 수 있기 때문이다.
6. 시청자로서, 세 부분이 점(.)으로 나뉜다는 것을 듣고 싶다. 토큰을 직접 나눠 볼 수 있기 때문이다.
7. 시청자로서, 헤더에는 알고리즘이, 페이로드에는 클레임이 들어 있다는 것을 알고 싶다. 각 부분의 역할을 구분할 수 있기 때문이다.
8. 시청자로서, 비밀키 없이 페이로드를 읽어 내는 실행 결과를 보고 싶다. "토큰은 암호화돼 있다"는 오해를 깰 수 있기 때문이다.
9. 시청자로서, 그래서 비밀번호 · 개인정보를 페이로드에 넣지 말라는 경고를 보고 싶다. 실무에서 같은 실수를 피할 수 있기 때문이다.
10. 시청자로서, 화면의 코드만 보고 토큰 만들기(`b64` · `hmac` · `sign`)를 그대로 따라 쳐서 실행하고 싶다. 직접 해 보며 이해할 수 있기 때문이다.
11. 시청자로서, 서명이 "헤더.페이로드를 비밀키로 HMAC-SHA256 계산한 값"이라는 것을 코드와 함께 보고 싶다. 서명이 마법이 아니라는 것을 알 수 있기 때문이다.
12. 시청자로서, 내가 만든 토큰의 서명이 앞 장면의 토큰과 같다는 실행 결과를 보고 싶다. 같은 입력이면 같은 서명이 나온다는 것을 확인할 수 있기 때문이다.
13. 시청자로서, 공개키로 검증하는 RS256도 있다는 메모를 보고 싶다. HS256만 있는 줄 오해하지 않기 때문이다.
14. 시청자로서, 서버가 서명을 다시 계산해 맞춰 보는 `verify` 코드를 보고 싶다. 검증이 어떻게 이뤄지는지 알 수 있기 때문이다.
15. 시청자로서, 원본 토큰이 `통과`하는 결과를 보고 싶다. 정상 흐름을 먼저 확인할 수 있기 때문이다.
16. 시청자로서, `role`을 `admin`으로 고친 토큰이 `서명 불일치`로 거부되는 결과를 보고 싶다. 서명이 위조를 막는 원리를 눈으로 확인할 수 있기 때문이다.
17. 시청자로서, `exp`가 초 단위 시각이고 그 시각이 지나면 `만료`가 되는 결과를 보고 싶다. 토큰에 유효 시간이 있다는 것을 알 수 있기 때문이다.
18. 시청자로서, 예제의 지금 시각이 고정값이고 실제로는 현재 시각을 쓴다는 메모를 보고 싶다. 코드를 그대로 실무에 옮기는 실수를 피할 수 있기 때문이다.
19. 시청자로서, 세션 ID 방식과 JWT를 카드 두 장으로 나란히 보고 싶다. 둘 중 무엇을 쓸지 판단할 수 있기 때문이다.
20. 시청자로서, JWT는 서버에 저장하지 않는 대신 만료 전에 무효화하기 어렵다는 단점을 듣고 싶다. 장점만 듣고 도입하지 않기 때문이다.
21. 시청자로서, 그래서 만료 시간을 짧게 잡는다는 대응을 듣고 싶다. 단점에 대한 기본 대책을 알 수 있기 때문이다.
22. 시청자로서, 헤더를 `alg: none`으로 바꾼 토큰이 `알고리즘 거부`로 막히는 결과를 보고 싶다. 알고리즘을 고정해야 하는 이유를 알 수 있기 때문이다.
23. 시청자로서, 실무에서는 검증된 라이브러리를 쓰고 알고리즘을 고정한다는 메모를 보고 싶다. 직접 만든 코드를 그대로 서비스에 쓰지 않기 때문이다.
24. 시청자로서, 토큰을 localStorage에 두면 XSS 스크립트가 읽을 수 있다는 경고를 듣고 싶다. 보관 위치도 보안의 일부라는 것을 알 수 있기 때문이다.
25. 시청자로서, XSS가 무엇인지 한 줄 설명을 함께 듣고 싶다. 다른 영상을 보지 않아도 경고를 이해할 수 있기 때문이다.
26. 시청자로서, 마지막에 핵심을 나레이션에 맞춰 강조된 목록으로 보고 싶다. 영상 전체를 한 번에 복습할 수 있기 때문이다.
27. 시청자로서, 헤더 · 페이로드 · 서명이 모든 장면에서 늘 같은 색으로 나오길 원한다. 부분을 색으로도 구분할 수 있기 때문이다.
28. 시청자로서, 자막이 나레이션과 단어 단위로 맞길 원한다. 소리 없이 봐도 따라갈 수 있기 때문이다.
29. 모바일 시청자로서, 가장 빽빽한 코드 장면(sign · verify)도 휴대폰 폭에서 읽히길 원한다. 화면을 키우지 않고 볼 수 있기 때문이다.
30. 제작자로서, 화면의 예제가 빌드 때 실제로 실행되어 기대 결과와 다르면 빌드가 멈추길 원한다. 틀린 결과를 영상에 내보내지 않기 때문이다.
31. 제작자로서, RFC · OWASP 원문으로 사실을 확인한 뒤 대본을 확정하길 원한다. 기억에 의존한 사실 오류를 막기 때문이다.

## Implementation Decisions

- **새 영상 프로젝트**: `cs-jwt-shorts`. 가장 최근 CS 영상인 `cs-httponly-shorts`에서 `gen_vo.py`와 `build.py`의 구조를 복사하고 장면만 바꾼다. `N.load(speed=1.2)`, TTS `+34%`. 디자인 토큰 · 글꼴 · 화면 구성 · 모션은 바꾸지 않는다.
- **진행 표시**: parts · decode → 1, sign → 2, verify · exp → 3, session → 4, trap → 5. hook과 outro는 칸이 없다.
- **독립 편**: "지난 영상", "쿠키 편에서 본" 같은 말을 쓰지 않고, 다음 편 예고도 하지 않는다. trap의 XSS는 "공격자가 끼워 넣은 스크립트가 내 페이지에서 실행되는 공격" 한 줄로 설명한다. HttpOnly도 "자바스크립트로 읽을 수 없는 쿠키" 한 줄로 설명한다.
- **도입은 학술적으로** (나레이션 초안): "씨에스, 제이더블유티! 제이슨 웹 토큰의 줄임말로, 두 당사자가 주고받을 클레임을 짧은 문자열 하나에 담는 형식이에요. 2015년 아이이티에프 알에프씨 칠오일구로 표준이 됐어요." 숫자 읽기는 TTS로 들어 보고 정한다.
- **용어** (기획 때 `docs/glossary/web.md`에 등록함): JWT, 클레임, 서명, Base64url. 기존 용어 쿠키 · HttpOnly · XSS를 그대로 쓴다.
  - "JWT 토큰"이라고 하지 않는다(중복). 토큰을 가리킬 때는 "JWT" 또는 "토큰"이라고 쓴다
  - 서명된 JWT를 "암호화"라고 하지 않는다. 서명은 위조를 알아낼 뿐 내용을 숨기지 않는다
  - 클레임은 처음 한 번 "토큰에 담긴 정보 한 쌍"처럼 뜻을 풀어 준다
- **읽는 법**: 제이더블유티, 제이슨, 헤더, 페이로드, 서명, 베이스64 유알엘, 에이치에스 256, 알에스 256, 에이치맥, 시크릿, 클레임, 서브, 롤, 어드민, 이엑스피, 알고리즘 논, 로컬 스토리지, 엑스에스에스, 에이치티티피 온리. TTS로 들어 보고 어색한 것만 고친다.
- **색**: 헤더는 k1 파랑, 페이로드는 k2 초록, 서명은 주황이다. parts의 토큰, decode · sign 코드 강조, verify 설명에서 같은 색을 쓴다. 위조된 페이로드와 `alg:none` 헤더는 빨강(`--red`)으로 표시한다.
- **예제와 헬퍼** (헬퍼 모듈은 고치지 않는다)
  - 실행 예제는 모두 `jsrun`을 쓴다. 장면마다 독립 실행이다
  - sign 장면은 전체 코드를 보여 준다(따라 칠 수 있게). decode · verify · exp · trap은 앞 장면에 화면으로 나온 정의(`b64` · `hmac` · `sign` · `read` · `verify`)만 `pre`로 다시 넣는다. 화면에 나온 적 없는 코드는 `pre`에 넣지 않는다
  - 장면 순서상 decode가 sign보다 앞이다. decode의 토큰은 parts 화면의 토큰과 같은 값을 `pre`에 문자열로 넣고, 화면에는 `token.split('.')`부터 보여 준다
  - parts와 session은 실행하지 않는다. trap의 라이브러리 줄은 `jsshow`나 `.note`로 표시만 한다
- **장면별 기대 결과** (2026-12-10, Node v24.11.1에서 아래 초안 코드로 확인함. 최종 문자열은 빌드 대조로 확정)
  - decode: `{ sub: 'minji', role: 'user', exp: 1767229200 }`
  - sign: `SCypSM7tb1lk7LFbM_92XxVlbujPS-c6FVqgitMljQE` (43자. 결과 상자 폭에 맞지 않으면 출력 방식을 바꾸되, parts의 서명과 같다는 것이 보여야 한다)
  - verify: `통과` / `서명 불일치`
  - exp: `만료`
  - trap: `알고리즘 거부`
- **초안 코드** (모든 줄 33자 이하로 확인함)

  ```js
  // sign — 전체를 화면에
  const crypto = require('crypto');
  const SECRET = 'my-secret';
  const NOW = 1767225600;
  const b64 = obj => Buffer
    .from(JSON.stringify(obj))
    .toString('base64url');
  const hmac = data => crypto
    .createHmac('sha256', SECRET)
    .update(data)
    .digest('base64url');
  function sign(payload) {
    const h = b64({
      alg: 'HS256', typ: 'JWT' });
    const p = b64(payload);
    const s = hmac(`${h}.${p}`);
    return `${h}.${p}.${s}`;
  }
  const token = sign({
    sub: 'minji', role: 'user',
    exp: NOW + 3600 });
  console.log(token.split('.')[2]);

  // decode
  const read = part => JSON.parse(
    Buffer.from(part,
      'base64url'));
  const [h, p, s] =
    token.split('.');
  console.log(read(p));

  // verify
  function verify(token, now) {
    const [h, p, s] =
      token.split('.');
    if (read(h).alg !== 'HS256')
      return '알고리즘 거부';
    if (hmac(`${h}.${p}`) !== s)
      return '서명 불일치';
    if (read(p).exp <= now)
      return '만료';
    return '통과';
  }
  const fake = b64({
    sub: 'minji', role: 'admin',
    exp: NOW + 3600 });
  console.log(verify(token, NOW));
  console.log(verify(
    `${h}.${fake}.${s}`, NOW));

  // exp
  console.log(
    verify(token, NOW + 3600));

  // trap
  const none = b64({
    alg: 'none', typ: 'JWT' });
  console.log(verify(
    `${none}.${fake}.`, NOW));
  ```

  sign은 19줄 + 출력 1줄로 가장 빽빽하다. 자막과 겹치면 코드를 숨기지 말고 장면을 나눈다(예: `b64` · `hmac` / `sign` · 호출). verify도 같다. verify의 `알고리즘 거부` 줄은 verify 장면에서 이미 보이고, trap에서 그 줄을 `mark`로 다시 강조한다. 나레이션에서 말한 이름(`sign`, `verify`, `exp`, `alg`, `role`)은 반드시 화면에 남긴다.
- **사실 표현 주의** (기억에 의존해 쓰지 않는다. 대본 단계에서 원문으로 확인하고 `research.md`에 남긴다)
  - RFC 7519(JWT, 2015년 5월), RFC 7515(JWS), RFC 7518(JWA: `HS256`, `none` 정의), RFC 8725(JWT 모범 사례, 2020: 알고리즘 검증)
  - `exp`는 NumericDate(1970-01-01 UTC부터 센 초)이고, 그 시각 "이후"에는 받아들이면 안 된다(`<=` 비교가 맞는지 원문으로 확인)
  - "JWT는 암호화가 아니다"는 서명된 JWT(JWS) 기준이다. 암호화된 JWT(JWE)도 있다는 사실과 충돌하지 않게 "서명만 한 JWT는"처럼 말할지 정한다
  - "세션은 서버가 저장, JWT는 저장하지 않음"은 기본 사용법 기준이다. 단정하지 않고 "기본적으로"로 완화한다. 무효화가 어렵다는 내용과 짧은 만료는 OWASP JWT Cheat Sheet로 확인한다
  - 서명 비교에 `!==`를 쓰는 것은 설명용이다. 실무에서는 상수 시간 비교(`crypto.timingSafeEqual`)를 쓰거나 라이브러리에 맡긴다. 영상에 넣을지는 대본 단계에서 정한다(넣는다면 trap 메모 한 줄)
  - localStorage · HttpOnly 쿠키 보관 문구는 OWASP(HTML5 Security · JWT Cheat Sheet)와 맞춘다. HttpOnly 쿠키에 담으면 CSRF 대책이 필요하다는 것도 확인한다(넣을지는 길이를 보고 정한다)

## Testing Decisions

- **좋은 테스트의 기준**: 시청자가 화면에서 보는 결과를 검사한다. 즉 실제로 실행한 예제의 출력이 대본의 기대 결과와 같은지 본다. 헬퍼 내부나 HTML 마크업은 검사하지 않는다.
- **테스트 지점은 하나**: 빌드 자체다. `jsrun`이 출력을 대조하고, 기대와 다르면 빌드를 멈춘다. 기존 지점을 그대로 쓰고 새 지점은 만들지 않는다(선례: `cs-mvvm-shorts`, `cs-httponly-shorts`).
- **대조 항목**: decode, sign, verify, exp, trap. 실행하지 않는 hook · parts · session과 나레이션 문장("한 글자만 바꿔도 거부돼요" 등)은 수동 검토 대상이다. parts 화면의 토큰 문자열이 sign 실행 결과와 같은지는 직접 확인한다.
- **헬퍼 회귀**: 헬퍼를 고치지 않으므로 회귀 확인은 필요 없다.
- **빌드 이후 검증** (`tools/verify-video.sh cs-jwt-shorts`)
  - HyperFrames check: 오류 0건, 레이아웃 겹침 · 넘침 없음. `line_unread` 경고는 허용한다
  - snapshot 시트를 직접 열어 모든 장면을 확인한다. sign과 verify는 390px 폭으로 줄여 모바일 가독성도 확인한다
  - 자막: 대사 중 자막 없는 시간 0초
  - 길이: 3분 이하
  - 렌더링 후 ffprobe: 1080×1920, 오디오 트랙 존재

## Out of Scope

- RS256 실행 예제(키 쌍 생성), JWE(암호화된 JWT), JWK · JWKS
- 리프레시 토큰, 토큰 차단 목록(denylist) 구현, OAuth · OpenID Connect
- `jsonwebtoken` 등 외부 패키지 설치와 실행
- 브라우저 실행 예제(webrun), CSRF 시연
- 이전 · 다음 CS 편과의 연결(예고, "지난 영상" 언급)

## Further Notes

- 업로드용 제목: `CS: JWT | 헤더·페이로드·서명 · Base64url · HS256 · 위조 검증 · exp · 세션 비교 #shorts`. 해시태그는 `#CS #웹보안 #JWT #자바스크립트 #javascript #shorts`. 설명은 `docs/youtube-upload.md`의 "CS 시리즈" 형식을 따른다. 제목과 설명에 꺾쇠(`<`, `>`)를 쓰지 않는다.
- 참고 문서 (대본 단계에서 확인)
  - RFC 7519 JSON Web Token: https://www.rfc-editor.org/rfc/rfc7519
  - RFC 7515 JSON Web Signature: https://www.rfc-editor.org/rfc/rfc7515
  - RFC 7518 JSON Web Algorithms: https://www.rfc-editor.org/rfc/rfc7518
  - RFC 8725 JSON Web Token Best Current Practices: https://www.rfc-editor.org/rfc/rfc8725
  - OWASP JSON Web Token Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_for_Java_Cheat_Sheet.html
  - Node.js `crypto.createHmac`, `Buffer` `base64url` 인코딩 문서

## Comments

- 2026-12-10 구현 완료(장면 12개, 2:37). 화면 가독성 때문에 sign → helpers · sign, verify → verify · forge, trap → trap · store로 나눴다. 사실 확인(research.md)에 따라 키 길이 메모, RS256 중립 표현, "기본적으로 토큰을 따로 저장하지 않고", OWASP HttpOnly 쿠키 권장을 반영했다(review.md). 보고는 report.md.
