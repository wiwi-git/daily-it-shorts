# 스펙: CS — openapi-typescript (개발 도구)

Status: resolved

## Problem Statement

시청자는 프론트엔드에서 API를 부를 때 응답 타입을 손으로 적는다. 그래서 서버가 필드 이름을 바꾸면 화면이 깨질 때까지 모른다. OpenAPI(흔히 스웨거라고 부르는) 스키마로 타입을 자동으로 만드는 openapi-typescript를 들어 봤어도 아래 내용은 모른다.

- 스키마 하나로 `paths`·`components` 타입이 만들어진다는 것을 모른다. 그 타입을 어떻게 꺼내 쓰는지도 모른다
- 서버 스키마가 바뀌었을 때 다시 생성하면 **컴파일 단계에서** 어긋난 코드가 드러난다는 것을 모른다
- 만들어진 것은 **타입뿐**이라 실행 중에 실제 응답을 검사하지는 않는다는 것을 모른다
- 하루 다운로드가 700만 회(2026년 9월)인 이 도구가 **2026-09-19에 업데이트 중단**을 발표했다는 것을 모른다. 보안 패치도 나오지 않는다
- 왜 멈췄는지 모른다. 주된 이유는 메인테이너의 건강 문제와 시간 부족이다. 프로젝트를 다른 사람에게 넘기지 않은 이유는 shai-hulud 같은 **공급망 공격** 때문이다. 이 둘을 섞어 "보안 때문에 멈췄다"고 잘못 알기 쉽다
- 업데이트가 멈추면 실제로 무엇이 생기는지 모른다. 예를 들어 TypeScript는 6·7이 나왔지만 공식 지원 범위는 `^5.x`에 머물러 있다
- 지금 쓰고 있다면 무엇을 해야 하는지(정확한 버전 고정, `npm ci`, 대안 검토) 모른다

이 내용을 실제로 실행한 결과로 보여 주는 3분 이하 세로 쇼츠 한 편이 필요하다. CS 시리즈 영상이며 편 번호는 매기지 않는다. CS 편은 기본적으로 한 편 한 편이 독립된 강의이므로 다른 편을 전제하지 않는다.

## Solution

"CS: openapi-typescript"를 다른 CS 편과 같은 형식으로 만든다. 디자인과 제작 방식도 같다. 언어는 TypeScript이고, `tools/nodeshorts.py`로 실제로 실행한다. 도구(openapi-typescript, typescript)는 저장소에 설치하지 않고, 필요할 때만 **정확한 버전을 지정한 npx**로 실행한다.

- 영상 규격: 1080×1920, 3분 이하(목표 2:30 안팎), 1.2배 템포(TTS `ko-KR-SunHiNeural`, rate `+34%`)
- pill `CS · 개발 도구`, 폴더 `cs-openapi-typescript-shorts`, 상단 바 브랜드 `<em>openapi-typescript</em> 정리`(길면 줄여 쓰기를 구현 때 정한다)
- 예시는 영상 전체에서 **스키마 하나**로 통일한다
  - `GET /users/{id}` → `User { id: integer, name: string, email?: string }` (`required: ["id", "name"]`)
  - 변경된 스키마: `name`을 `displayName`으로 바꾼 것 하나뿐(필수 목록도 같이 바뀐다)
- 색: `User`는 k1(주황 강조), `paths`는 파랑, `components`는 초록. 바뀐 `displayName`과 오류는 빨강
- 장면 12개, 진행 표시 5칸. 사용법과 업데이트 중단 이야기의 비중은 약 6:4다. 도구를 알아야 "멈췄다"의 무게가 전해지기 때문이다

| id | 장면 | 진행 칸 | 내용 | 실행 |
|---|---|---|---|---|
| hook | 도입 | — | 150px `.big` 제목 `<em>openapi-typescript</em>`. OpenAPI 3.0·3.1 스키마를 TypeScript 타입으로 바꾸는 도구다. 런타임 코드는 만들지 않는다. 칩: `2018년 시작` · `하루 700만 다운로드(2026.9)` | — |
| problem | 1. 문제 | 1 | 응답 타입을 손으로 적은 `interface User`. 서버가 바뀌어도 이 타입은 그대로라서 어긋남을 모른다(`.warn`) | — |
| schema | 1. 스키마 | 1 | 예제 `openapi.json` 중 `/users/{id}`와 `components.schemas.User` 부분. "흔히 스웨거라고 부르는 OpenAPI 문서" | — |
| generate | 2. 생성 | 2 | 명령 `npx openapi-typescript openapi.json -o schema.d.ts`와 생성된 `components.schemas.User` 부분. `paths`의 200 응답이 이 `User`를 가리킨다는 것을 함께 보여 준다 | npx 생성 |
| use | 2. 사용 | 2 | `import type { components }`로 `User` 타입을 꺼내 쓰는 코드. `tsc` 통과, 실행 결과 `Minji` | tsc + node |
| effect | 3. 효과 | 3 | 서버가 `name` → `displayName`으로 바꾼 스키마로 다시 생성하면, 같은 코드에서 `tsc` 오류가 난다. 실제 오류 메시지(`Property 'name' does not exist ...`)를 보여 준다 | npx 생성 + tsc |
| caution | 3. 주의 | 3 | `JSON.parse` 결과를 `User`로 선언하면 컴파일은 통과하지만, 실행하면 `undefined`. 타입만 있고 실행 중 검사는 없다. `.note`: Swagger 2.0은 5.x 이하에서만 지원 | node |
| stopped | 4. 업데이트 중단 | 4 | 2026-09-19 공지. 화면에 원문 `maintenance mode`를 한 번 보여 준다. 보안 패치도 없다. 마지막 버전 `7.13.0`. TypeScript는 6·7이 나왔지만 공식 지원 범위는 `"typescript": "^5.x"` | — |
| why | 4. 왜 멈췄나 | 4 | 메인테이너의 "건강 문제와 삶의 변화"로 시간이 줄었다. "돈이 아니라 시간의 문제". 다른 메인테이너들도 이끌 여건이 아니다 | — |
| handoff | 4. 왜 안 넘기나 | 4 | 공급망 공격: 인기 패키지의 배포 계정을 빼앗아 악성 버전을 올리면 그 패키지를 쓰는 모든 곳으로 퍼진다. shai-hulud(2025년 9월·11월)는 훔친 npm 토큰으로 다른 패키지에 악성 버전을 올려 스스로 퍼졌다. 그래서 믿을 수 없는 사람에게 넘기느니 멈추기로 했다 | — |
| now | 5. 지금 쓴다면 | 5 | `package.json`에 `"openapi-typescript": "7.13.0"`(`^` 없이) + `npm ci`(lockfile 그대로 설치). 대안 검토(도구 이름은 말하지 않음) | — |
| outro | 정리 | — | 목록 전체를 먼저 보여 주고 나레이션에 맞춰 줄을 강조한다. 마지막에 👍 구독 · 좋아요 | — |

## User Stories

1. 시청자로서, 첫 화면에서 "CS · 개발 도구 / openapi-typescript"라는 주제를 바로 알고 싶다. 무엇을 배우는 영상인지 알 수 있기 때문이다.
2. 시청자로서, 이 도구가 OpenAPI 스키마를 TypeScript 타입으로 바꾼다는 정의를 먼저 듣고 싶다. 영상 전체의 기준을 잡을 수 있기 때문이다.
3. 시청자로서, 런타임 코드가 아니라 타입만 만든다는 것을 처음부터 알고 싶다. "DTO 클래스를 만들어 준다"고 오해하지 않기 때문이다.
4. 시청자로서, 2018년에 시작해 하루 700만 회 다운로드되는 도구라는 규모를 알고 싶다. 업데이트 중단 소식이 얼마나 큰일인지 가늠할 수 있기 때문이다.
5. 시청자로서, 다른 CS 영상을 보지 않았어도 이 영상만으로 이해하고 싶다. 쇼츠는 어떤 편부터 볼지 모르기 때문이다.
6. 시청자로서, 응답 타입을 손으로 적으면 서버가 바뀌어도 모른다는 문제를 먼저 보고 싶다. 이 도구가 왜 필요한지 납득할 수 있기 때문이다.
7. 시청자로서, OpenAPI와 스웨거가 어떤 관계인지 한 줄로 듣고 싶다. 회사에서 "스웨거 문서"라고 부르는 것과 같은 것인지 알 수 있기 때문이다.
8. 시청자로서, 예제 스키마에서 경로(`/users/{id}`)와 `User` 정의가 어디 있는지 보고 싶다. 내 프로젝트의 스키마에서도 같은 부분을 찾을 수 있기 때문이다.
9. 시청자로서, 타입을 만드는 명령 한 줄을 그대로 보고 싶다. 바로 따라 칠 수 있기 때문이다.
10. 시청자로서, 생성된 파일에서 `User`가 어떤 타입이 되는지 실제 출력으로 보고 싶다. `email`처럼 필수가 아닌 필드가 `?`가 된다는 것을 알 수 있기 때문이다.
11. 시청자로서, `paths`의 응답이 `components`의 `User`를 가리킨다는 것을 보고 싶다. 생성된 파일의 구조를 이해할 수 있기 때문이다.
12. 시청자로서, `import type`으로 `User`를 꺼내 쓰는 코드를 화면만 보고 따라 치고 싶다. 직접 해 보며 이해할 수 있기 때문이다.
13. 시청자로서, 그 코드가 `tsc` 검사를 통과하고 실행되는 결과를 보고 싶다. 정상 흐름을 먼저 확인할 수 있기 때문이다.
14. 시청자로서, 서버가 `name`을 `displayName`으로 바꾼 뒤 다시 생성하면 기존 코드에서 오류가 나는 것을 보고 싶다. 이 도구의 진짜 장점을 눈으로 확인할 수 있기 때문이다.
15. 시청자로서, 그 오류가 실제 `tsc` 메시지라는 것을 보고 싶다. 내 프로젝트에서 같은 메시지를 봤을 때 알아볼 수 있기 때문이다.
16. 시청자로서, 실제 응답 모양이 달라도 실행 중에는 아무도 막지 않는다는 결과(`undefined`)를 보고 싶다. 타입이 런타임 검증이 아니라는 것을 확실히 알 수 있기 때문이다.
17. 시청자로서, Swagger 2.0 문서라면 최신 버전이 읽지 못한다는 메모를 보고 싶다. 오래된 스키마를 가진 프로젝트에서 헤매지 않기 때문이다.
18. 시청자로서, 2026-09-19에 업데이트 중단이 발표됐다는 사실을 날짜와 함께 듣고 싶다. 소문이 아니라 공식 발표라는 것을 알 수 있기 때문이다.
19. 시청자로서, 원문 표현 `maintenance mode`를 보고, 그것이 보안 패치도 없다는 뜻이라는 설명을 듣고 싶다. 흔히 말하는 "유지보수 모드"와 다르다는 것을 알 수 있기 때문이다.
20. 시청자로서, 마지막 버전이 7.13.0이라는 것을 알고 싶다. 내 프로젝트의 버전과 비교할 수 있기 때문이다.
21. 시청자로서, TypeScript는 6·7이 나왔지만 공식 지원 범위가 `^5.x`에 멈춰 있다는 예를 보고 싶다. 업데이트가 멈추면 실제로 무엇이 생기는지 구체적으로 알 수 있기 때문이다.
22. 시청자로서, 멈춘 주된 이유가 메인테이너의 건강과 시간이라는 것을 정확히 듣고 싶다. "보안 문제가 있어서 버려졌다"고 잘못 전하지 않기 때문이다.
23. 시청자로서, 돈으로 해결할 수 없는 시간의 문제라는 메인테이너의 말을 듣고 싶다. 오픈소스 유지보수가 왜 어려운지 이해할 수 있기 때문이다.
24. 시청자로서, 다른 사람에게 넘기지 않은 이유가 공급망 공격 때문이라는 것을 듣고 싶다. 인기 패키지가 왜 표적이 되는지 알 수 있기 때문이다.
25. 시청자로서, 공급망 공격이 무엇인지 한 줄 정의를 듣고 싶다. 보안 용어를 몰라도 이해할 수 있기 때문이다.
26. 시청자로서, shai-hulud가 훔친 npm 토큰으로 다른 패키지에 악성 버전을 올려 스스로 퍼졌다는 실제 사례를 듣고 싶다. 추상적인 위험이 아니라 실제로 일어난 일이라는 것을 알 수 있기 때문이다.
27. 시청자로서, 지금 이 도구를 쓰고 있다면 `^` 없이 정확한 버전을 고정하라는 조언을 보고 싶다. 내일 바로 적용할 수 있기 때문이다.
28. 시청자로서, `npm ci`가 lockfile에 적힌 그대로 설치한다는 설명을 듣고 싶다. `npm install`과 무엇이 다른지 알 수 있기 때문이다.
29. 시청자로서, 대안을 검토하라는 말을 듣되 특정 도구를 확정적으로 추천받지는 않기를 원한다. 메인테이너도 추천하지 않은 것을 영상이 단정하지 않기 때문이다.
30. 시청자로서, 마지막에 핵심을 나레이션에 맞춰 강조된 목록으로 보고 싶다. 영상 전체를 한 번에 복습할 수 있기 때문이다.
31. 시청자로서, `User`·`paths`·`components`가 모든 장면에서 늘 같은 색으로 나오길 원한다. 색으로도 구분할 수 있기 때문이다.
32. 시청자로서, 자막이 나레이션과 단어 단위로 맞길 원한다. 소리 없이 봐도 따라갈 수 있기 때문이다.
33. 모바일 시청자로서, 가장 빽빽한 장면(generate · effect)도 휴대폰 폭에서 읽히길 원한다. 화면을 키우지 않고 볼 수 있기 때문이다.
34. 제작자로서, 생성 결과·`tsc` 결과·실행 결과가 빌드 때 실제로 실행되어 기대와 다르면 빌드가 멈추길 원한다. 틀린 결과를 영상에 내보내지 않기 때문이다.
35. 제작자로서, 도구를 저장소에 설치하지 않고 정확한 버전을 지정한 npx로만 실행하길 원한다. 공급망 공격을 다루는 영상의 빌드가 같은 위험을 지지 않기 때문이다.
36. 제작자로서, 빌드 기록(`examples.txt`)에 사용한 도구 버전이 남길 원한다. 나중에 같은 결과를 다시 만들 수 있기 때문이다.
37. 제작자로서, 공용 헬퍼를 고쳐도 기존 영상의 예제 결과가 바뀌지 않길 원한다. 다른 영상의 빌드를 깨지 않기 때문이다.
38. 제작자로서, 나레이션의 사실 문장(날짜·숫자·이유·사례)을 원문으로 확인해 `research.md`에 남기길 원한다. 기억에 의존한 사실 오류를 막기 때문이다.

## Implementation Decisions

- **새 영상 프로젝트**: `cs-openapi-typescript-shorts`. 가장 최근 CS 영상의 `gen_vo.py`·`build.py` 구조를 복사하고 장면만 바꾼다. `N.load(speed=1.2)`, TTS `+34%`. 디자인 토큰 · 글꼴 · 화면 구성 · 모션은 바꾸지 않는다.
- **진행 표시**: problem · schema → 1, generate · use → 2, effect · caution → 3, stopped · why · handoff → 4, now → 5. hook과 outro는 칸이 없다.
- **독립 편**: 다른 CS 편을 언급하거나 예고하지 않는다. 공급망 공격·메인테이너는 이 편 안에서 한 줄로 설명한다.
- **도입은 학술적으로** (나레이션 초안): "씨에스, 오픈에이피아이 타입스크립트! 오픈에이피아이 스키마를 타입스크립트 타입으로 바꿔 주는 도구예요. 타입만 만들고 실행 코드는 만들지 않아요. 2018년에 시작해, 2026년 9월엔 하루 칠백만 번 내려받혔어요." 숫자 읽기는 TTS로 들어 보고 정한다.
- **멈춘 이유는 두 가지로 나눠 말한다** (기획 때 확정)
  - 주된 이유: 메인테이너의 건강 문제와 삶의 변화로 인한 시간 부족. 원문 표현("health issues combined with life events") 수준까지만 말하고, 개인사를 더 자세히 다루지 않는다
  - 넘기지 않은 이유: 공급망 공격(shai-hulud) 위험. "보안 때문에 멈췄다"처럼 하나로 줄이지 않는다
- **용어** (기획 때 `docs/glossary/tools.md`에 등록함): OpenAPI, 스웨거, 스키마, openapi-typescript, 타입 생성, 메인테이너, 업데이트 중단, 공급망 공격, shai-hulud
  - 나레이션은 "업데이트 중단"이라고 한다. "유지보수 모드"라고 단독으로 쓰지 않는다. 화면에 원문 `maintenance mode`를 한 번 보여 준다
  - 스펙 이름은 "오픈에이피아이"라고 한다. "스웨거"는 처음 한 번 "흔히 스웨거라고 부르는"과 Swagger 2.0 메모에만 쓴다
  - `openapi-ts`라고 줄여 쓰지 않는다. 다른 프로젝트(`@hey-api/openapi-ts`)와 헷갈리기 때문이다
- **읽는 법**: 오픈에이피아이 타입스크립트, 오픈에이피아이, 스웨거, 패스, 컴포넌츠, 스키마스, 유저, 디스플레이네임, 임포트 타입, 티에스씨, 제이슨 파스, 언디파인드, 메인테이너, 샤이 훌루드, 엔피엠 씨아이, 락파일. TTS로 들어 보고 어색한 것만 고친다.
- **대안 도구 이름은 말하지 않는다**: 메인테이너가 "충분히 검증하기 전에는 추천하지 않겠다"고 했기 때문이다.
- **tsconfig 설정은 영상에서 뺀다**: 공식 권장(`moduleResolution: "Bundler"`, `noUncheckedIndexedAccess`)은 빌드 검증용 설정에만 넣는다.
- **도구 실행 방식** (사용자 지정): 저장소에 `package.json`·`node_modules`를 두지 않는다. 필요할 때만 npx에 정확한 버전을 지정해 실행한다(`@latest`나 `^` 범위 금지).
  - 생성: `npx -y -p typescript@5.9.3 -p openapi-typescript@7.13.0 openapi-typescript …`
  - 검사: `npx -y -p typescript@5.9.3 tsc …`
  - TypeScript를 5.9.3으로 고정하는 이유: openapi-typescript 7.13.0의 `peerDependencies`가 `typescript: ^5.x`이기 때문이다(최신 TypeScript는 7.0.2. 2026-12-15 npm에서 확인)
  - 한계: npx로도 openapi-typescript의 하위 의존성(`@redocly/openapi-core` 등 6개)은 `^` 범위로 받는다. 영상 빌드 용도라 받아들인다
- **헬퍼: `nodeshorts`에 하나를 더한다** (테스트 지점은 그대로 빌드 하나)
  - 하는 일: `{파일 이름: 내용}`을 임시 폴더에 쓰고, 고정된 버전의 npx 명령을 차례로 실행한 뒤, 결과(표준 출력·오류 출력 또는 생성된 파일)를 기대값과 정확히 대조한다. 다르면 빌드를 멈춘다. 기존 `jsfiles`와 같은 방식이다
  - 생성 → 검사 → 실행처럼 명령을 순서대로 이어서 실행할 수 있어야 한다(effect 장면: 바뀐 스키마로 다시 생성 → `tsc`)
  - `tsc`처럼 실패가 기대 결과인 명령(종료 코드 0이 아님)도 대조할 수 있어야 한다. 기대한 실패와 기대하지 않은 실패를 구분한다
  - 도구 버전은 모듈 상수로 둔다. `examples.txt` 머리말에 사용한 openapi-typescript · typescript 버전을 기록한다
  - 제한 시간: npx가 처음 실행될 때 패키지를 내려받으므로 기존 `TIMEOUT`(10초)과 별도로 더 긴 제한을 둔다
  - 화면에는 대조한 출력 전체가 아니라 필요한 부분만 그릴 수 있어야 한다(생성 파일은 60줄 남짓, `tsc` 오류 메시지는 한 줄이 100자를 넘는다). 무엇을 잘라 보여 줄지는 장면에서 정한다
  - `.ts` 파일을 `node`로 실행하는 것(caution · use)은 기존 `jsfiles`로 된다면 그대로 쓴다. Node 24는 타입을 지우고 바로 실행한다
- **장면별 기대 결과** (2026-12-15, Node v24.11.1 · openapi-typescript 7.13.0 · typescript 5.9.3에서 아래 초안으로 확인함. 최종 문자열은 빌드 대조로 확정)
  - generate: 생성 성공. `components.schemas.User`는 `{ id: number; name: string; email?: string; }`. `paths["/users/{id}"].get.responses[200].content["application/json"]`은 `components["schemas"]["User"]`. 경로 매개변수 `id`는 `number`
  - use: `tsc` 종료 코드 0, 실행 출력 `Minji`
  - effect: `tsc` 종료 코드 2. 오류 두 줄
    - `use.ts(6,10): error TS2353: Object literal may only specify known properties, and 'name' does not exist in type '{ id: number; displayName: string; email?: string | undefined; }'.`
    - `use.ts(7,18): error TS2339: Property 'name' does not exist on type '{ id: number; displayName: string; email?: string | undefined; }'.`
  - caution: 실행 출력 `undefined`, 종료 코드 0
- **초안 코드** (화면에 그릴 코드는 모두 33자 이하로 맞춘다)

  ```ts
  // use — 화면에 전체
  import type { components }
    from "./schema";
  type User =
    components["schemas"]["User"];
  const user: User = {
    id: 1, name: "Minji" };
  console.log(user.name);

  // caution — 화면에 전체 (33자 넘는 줄은 구현 때 나눈다)
  import type { components }
    from "./schema";
  type User =
    components["schemas"]["User"];
  const user: User =
    JSON.parse('{"id":1}');
  console.log(user.displayName);
  ```

  - **주의 (초안 검증에서 발견)**: 타입 인덱스를 `[` 앞에서 줄바꿈하면(`paths[…]["get"]` ↵ `["responses"]…`) 다음 줄이 새 문장으로 읽혀 타입이 깨진다. 33자에 맞추려고 나눌 때는 `=` 뒤에서 나누거나 중간 타입 별칭을 둔다
  - caution의 `User`는 effect에서 바뀐 스키마(`displayName`) 기준이다. 원래 스키마로 할지(`user.name` → `undefined`)는 대본 흐름을 보고 정하고, 어느 쪽이든 빌드 대조로 확인한다
  - 예제 스키마는 OpenAPI `3.1.0` JSON이다. 화면에는 필요한 부분만 보여 준다
- **사실 표현 주의** (대본 단계에서 원문으로 확인하고 `research.md`에 출처와 함께 남긴다)
  - 업데이트 중단 공지: 이슈 #2874, 2026-09-19. "no updates", 보안 패치 포함. 넘기지 않는 이유와 shai-hulud 언급. "a matter of time, not money"
  - 하루 다운로드: 공지 원문의 "7M/day in Sep 2026"(메인테이너 본인의 말). 2018년 시작도 공지 원문 기준
  - 2026 로드맵(토론 #2559, 2025-12-29)에서 openapi-fetch 등을 먼저 maintenance mode로 돌렸다는 사실은 영상에 넣지 않아도 된다. 넣는다면 "업데이트 중단"과 같은 뜻인지 원문이 분명하지 않다는 점을 지킨다(용어집 Flagged ambiguities)
  - shai-hulud: 1차 2025년 9월, 2차 2025년 11월 21~24일. 피해 규모는 보안 업체마다 집계가 달라서 숫자는 쓰지 않거나 "수백 개 패키지"처럼 완화한다
  - `peerDependencies`의 `typescript: ^5.x`와 TypeScript 6.0.3 · 7.0.2 출시는 npm으로 확인한다. "6·7에서는 동작하지 않는다"고 단정하지 않는다
  - `npm ci` 설명(lockfile과 맞지 않으면 실패하고 lockfile 그대로 설치)은 npm 공식 문서로 확인한다

## Testing Decisions

- **좋은 테스트의 기준**: 시청자가 화면에서 보는 결과를 검사한다. 즉 실제로 실행한 생성·검사·실행 결과가 대본의 기대 결과와 같은지 본다. 헬퍼 내부나 HTML 마크업은 검사하지 않는다.
- **테스트 지점은 하나**: 빌드 자체다. 새 헬퍼와 기존 `jsfiles`가 출력을 대조하고, 기대와 다르면 빌드를 멈춘다. 새 헬퍼는 기존 지점(빌드 중 예제 대조) 안에 들어가므로 테스트 지점을 새로 만들지 않는다(선례: `cs-jwt-shorts`의 `jsrun`, 웹 보안 편의 `webrun`).
- **대조 항목**: generate, use, effect, caution. 실행하지 않는 hook · problem · schema · stopped · why · handoff · now와 나레이션 문장은 수동 검토 대상이다. schema 화면의 JSON이 실제로 생성에 쓴 스키마와 같은지는 직접 확인한다.
- **헬퍼 회귀**: 공용 모듈 `nodeshorts`를 고치므로, 이 모듈을 쓰는 기존 영상 하나(예: `cs-jwt-shorts`)를 다시 빌드해 `examples.txt`가 바뀌지 않는지 확인한다.
- **빌드 이후 검증** (`tools/verify-video.sh cs-openapi-typescript-shorts`)
  - HyperFrames check: 오류 0건, 레이아웃 겹침 · 넘침 없음. `line_unread` 경고는 허용한다
  - snapshot 시트를 직접 열어 모든 장면을 확인한다. generate와 effect는 390px 폭으로 줄여 모바일 가독성도 확인한다
  - 자막: 대사 중 자막 없는 시간 0초
  - 길이: 3분 이하
  - 렌더링 후 ffprobe: 1080×1920, 오디오 트랙 존재

## Out of Scope

- openapi-fetch · openapi-react-query 사용법, 생성한 타입으로 API 클라이언트 만들기
- 런타임 검증 라이브러리(Zod 등) 소개와 예제
- 대안 도구(`@hey-api/openapi-ts` 등)의 이름 언급·비교
- 직접 만든 변환 스크립트나 스킬 소개(별도 세션에서 진행 중인 작업)
- Swagger 2.0 변환 방법, YAML 스키마, 여러 스키마 설정(`redocly.yaml`), CLI 플래그 소개
- tsconfig 권장 설정 설명
- 메인테이너의 건강 문제에 대한 자세한 이야기
- shai-hulud의 기술적 세부(페이로드, preinstall 단계, GitHub Actions 악용)
- 저장소에 `package.json`·`node_modules`를 두는 설치 방식

## Further Notes

- 업로드용 제목: `CS: openapi-typescript | 타입 생성 · paths · components · 업데이트 중단 · 공급망 공격 #shorts`. 해시태그는 `#CS #개발도구 #openapi #타입스크립트 #typescript #shorts`. 설명은 `docs/youtube-upload.md`의 "CS 시리즈" 형식을 따른다. 제목과 설명에 꺾쇠(`<`, `>`)를 쓰지 않는다.
- 초안 검증에 쓴 파일은 세션 스크래치 폴더에만 있다. 구현 때 빌드가 같은 결과를 다시 만든다.
- 참고 문서 (대본 단계에서 확인)
  - openapi-typescript 소개: https://openapi-ts.dev/introduction
  - openapi-typescript CLI: https://openapi-ts.dev/cli
  - 업데이트 중단 공지(이슈 #2874): https://github.com/openapi-ts/openapi-typescript/issues/2874
  - 2026 로드맵(토론 #2559): https://github.com/openapi-ts/openapi-typescript/discussions/2559
  - 릴리스: https://github.com/openapi-ts/openapi-typescript/releases
  - Unit 42 (Shai-Hulud): https://unit42.paloaltonetworks.com/npm-supply-chain-attack/
  - Datadog (Shai-Hulud 2.0): https://securitylabs.datadoghq.com/articles/shai-hulud-2.0-npm-worm/
  - npm `ci` 문서: https://docs.npmjs.com/cli/commands/npm-ci
  - Node.js TypeScript 실행(타입 지우기): https://nodejs.org/api/typescript.html
