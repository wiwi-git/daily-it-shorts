# 03: STEP 3 (effect · caution)

**What to build:** 서버가 `name`을 `displayName`으로 바꾼 스키마로 다시 생성하면, use와 같은 코드에서 `tsc` 오류가 나는 장면(effect)을 완성한다. 화면에는 실제 오류 메시지를 보여 준다. 또 `JSON.parse` 결과를 `User`로 선언한 `.ts` 코드가 컴파일은 통과하지만 실행하면 `undefined`가 나오는 장면(caution)도 완성한다. Swagger 2.0은 5.x 이하에서만 지원한다는 `.note`를 단다.

**Blocked by:** 02

**Status:** resolved

- [x] effect가 다시 생성 → `tsc`로 실행·대조된다. 종료 코드 2와 오류 메시지(`Property 'name' does not exist ...`)가 기대 결과와 같다
- [x] 화면에는 오류 메시지를 읽을 수 있는 길이로 잘라 보여 주되, 대조는 전체 출력으로 한다
- [x] 바뀐 `displayName`과 오류가 빨강으로 표시되고, `User`·`paths`·`components` 색은 앞 장면과 같다
- [x] caution이 실행 출력 `undefined`로 대조된다. 어느 스키마(원래 · 바뀐) 기준인지 대본과 화면이 일치한다
- [x] 두 장면 모두 화면만 보고 따라 칠 수 있다(바로 앞 장면에 전체가 나온 코드만 생략)
- [x] 나레이션 문장이 기대 결과와 같은지 직접 확인했다

## Comments

**2026-12-15** — effect와 caution을 완성했다.
- effect: `npxrun`이 원래 스키마로 생성 → `tsc` 통과(출력 "") → `write`로 바뀐 스키마(`OPENAPI2`: `OPENAPI`에서 User의 `required`와 `name` 두 줄만 `displayName`으로 바꿈, assert로 확인) → 다시 생성 → `tsc` 종료 코드 2, 출력 전체(`TSC_ERR`, TS2353 · TS2339 두 줄)를 정확히 대조한다. 화면의 오류는 그 출력에서 잘라 낸 5줄(`ERR_ROWS`, 생략한 곳은 `…`)이고, `expect_in`으로 실제 출력에 순서대로 있는지 확인한다. 바뀐 스키마의 두 부분(33자에 맞춰 다시 줄바꿈)도 `expect_in`으로 파일과 대조한다.
- effect 화면: 바뀐 `openapi.json`의 User 일부(`displayName` 빨강) · `use.ts (그대로) 6~7행`(오류가 가리키는 두 줄, `name` 빨강. 전체는 바로 앞 use 장면에 있다) · 터미널 하나에 다시 생성 명령 + `npx tsc` + 빨간 오류. 처음엔 명령과 오류를 상자 두 개로 나누고 use.ts 5~7행·User 8줄을 그렸는데 자막과 겹쳐서(check content_overlap) 위처럼 줄였다. 오류 줄은 터미널 폭(약 40자)에 맞춰 최대 38자다.
- caution: 바뀐 스키마 기준(화면 경로 줄에 "바뀐 스키마 기준 · User에는 displayName"). 실제 응답은 아직 `name`인 `JSON.parse('{"id":1,"name":"Minji"}')`를 `User`로 선언 → `tsc` 출력 ""·종료 코드 0, `node parse.ts` → `undefined\n`. 대본은 스키마를 말하지 않으므로 화면과 어긋나지 않는다. `.note`: "Swagger 2.0 문서는 5.x 이하 버전에서만 지원"(research.md 7절).
- 빌드가 멈추는지 확인: effect — 오류 문구 한 글자, 종료 코드 2→1, 화면 잘라 낸 줄 하나를 틀리게 바꾸면 각각 멈췄다. caution — node 출력 `Minji`, `user.name`으로 바꾸기(tsc 종료 코드 2), 객체 리터럴 `{ id: 1 }`로 바꾸기(TS2741, tsc가 잡음 → `JSON.parse`라서 통과한다는 것도 확인) 모두 멈췄다.
- `cmd_box`에 빨간 줄 종류 `("bad", …)`를 더했다.
- 나레이션 변경 없음. "티에스씨가 네임이 없다는 오류" = TS2339 `Property 'name' does not exist`, "컴파일은 통과" = tsc 출력 없음·종료 코드 0, "언디파인드" = 실행 출력과 같다.
- `verify-video.sh --no-render`: check 오류 0건, 자막 공백 0초. snapshot(전체 폭·휴대폰 폭)에서 두 장면 겹침·넘침 없음.
