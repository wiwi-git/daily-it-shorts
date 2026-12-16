# 02: 골격 + 대본 전체 + 사실 확인 + 도입·STEP 1·2 (hook · problem · schema · generate · use)

**What to build:** 가장 최근 CS 영상의 음성 생성·빌드 스크립트(`N.load(speed=1.2)`, TTS `+34%`)를 복사해 `cs-openapi-typescript-shorts`를 만든다. pill은 `CS · 개발 도구`, 진행 표시는 5칸이다(problem·schema→1, generate·use→2, effect·caution→3, stopped·why·handoff→4, now→5). 12장면 대본 전체를 쓰고 음성으로 길이를 확인한다. 스펙 "사실 표현 주의"의 항목을 원문으로 확인해 `research.md`에 남긴다. hook · problem · schema · generate · use를 화면까지 완성하고, 나머지 장면은 자리표시로 둔다.

**Blocked by:** 01

**Status:** resolved

- [x] 디자인 토큰 · 글꼴 · 모션은 그대로다
- [x] 예제 스키마는 영상 전체에서 하나다(`GET /users/{id}` → `User { id, name, email? }`). schema 화면의 JSON이 실제로 생성에 쓴 스키마와 같다
- [x] generate가 티켓 01의 헬퍼로 실제로 생성·대조된다. 화면에 `User` 타입과 `paths` 200 응답이 `User`를 가리키는 부분이 보인다
- [x] use가 `tsc` 통과와 실행 출력 `Minji`로 대조된다. 기대 결과를 틀리게 바꾸면 빌드가 멈춘다
- [x] 코드 한 줄이 33자 이하다. 타입 인덱스를 `[` 앞에서 줄바꿈하지 않는다
- [x] 대본이 `docs/glossary/tools.md` 표기를 따른다(나레이션 "업데이트 중단", "유지보수 모드" 단독 사용 없음, `openapi-ts`로 줄여 쓰지 않음, "스웨거"는 처음 한 번만)
- [x] 멈춘 이유는 두 가지로 나뉜다. 주된 이유는 건강·시간(원문 표현까지만)이고, 넘기지 않은 이유는 공급망 공격이다
- [x] 대안 도구 이름과 tsconfig 설정이 대본에 없다
- [x] 편 번호 · 다른 편 언급 · 다음 편 예고가 없다
- [x] 사실 확인 항목을 `research.md`에 출처와 함께 남기고 대본에 반영했다
- [x] 대본 전체가 3분 이하다

## Comments

**2026-12-15** — `cs-openapi-typescript-shorts` 골격(`gen_vo.py`·`hyperframes.json`·`package.json`(hyperframes 스크립트만, 이전 편과 같음)·`meta.json`·글꼴)을 `cs-procedural-shorts`에서 복사했다. 12장면 `script.json`을 쓰고 음성을 만들었다: 나레이션 157.3초, 영상 전체 162.7초(2:43).
- 화면: hook · problem(`interface User` + fetch, `.warn`) · schema(`openapi.json`의 `$ref` 부분과 `components.schemas.User`를 `pick()`으로 파일 줄에서 그대로 잘라 그림, 위에 경로 표시줄) · generate(명령 2줄, 생성된 `components`의 `User`, `paths › /users/{id} › get › 200 › content`의 `components["schemas"]["User"]`) · use(`tsc` 통과, `node use.ts` → `Minji`). 나머지 7장면은 자리표시(`todo()`), outro는 `EXEC` 없이 제목만.
- 대조: generate는 생성 파일을 공백을 무시하고 순서대로 대조한다(`expect_in()`, 화면은 33자에 맞춰 다시 들여 쓴 것이라서). use는 `npxrun`의 `tsc` 출력 ""·종료 코드 0, `node` 출력 `Minji\n`. node 출력·`email?`·`tsc` 종료 코드·`User` 이름을 각각 틀리게 바꾸면 4가지 모두 빌드가 멈췄다.
- 사실 확인은 `research.md`. 스펙과 달라진 점: 공지가 "Please migrate to another project"라고 분명히 권하므로 now 나레이션을 "공지가 권하듯, 옮겨 갈 대안을 검토하세요"로 썼다. shai-hulud 2차의 날짜는 출처마다 달라(Unit 42 "early November", Datadog 11월 24일) "11월"까지만 말한다. 700만은 메인테이너가 "seems to be"라고 쓴 수치다.
- 대본: `2026년 9월 19일`은 TTS가 한 단어로 묶어 자막 동기화(`word_marks`)가 실패해서 "2026년 9월 십구일에"로 썼다. 마지막 버전은 "칠 점 십삼 점 영"으로 읽게 했다.
- `npx hyperframes check` 오류 0건(`line_unread` 경고 5건), 자막 공백 0초.
