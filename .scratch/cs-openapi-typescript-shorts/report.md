# 완료 보고: CS openapi-typescript

2026-12-15 · 영상 `output/cs-openapi-typescript-shorts.mp4` (1080×1920, 오디오 있음, 2:17 = 137.0초, STEP 3·4 분량 축소 후) · 썸네일 `output/cs-openapi-typescript-shorts-thumb.png`

- 구현: AGENTS.md대로 워크트리 · 병렬 에이전트 없이 메인 폴더에서 티켓 01 → 05 순서로 진행. 커밋하지 않음
- 장면 12개: hook · problem · schema · generate · use · effect · caution · stopped · why · handoff · now · outro. 진행 표시 STEP 1(problem · schema) → 2(generate · use) → 3(effect · caution) → 4(stopped · why · handoff) → 5(now)
- 예제: npx로 openapi-typescript 7.13.0 · typescript 5.9.3을 실제 실행해 빌드에서 대조(`npxrun`)
  - generate: 생성된 User, paths 200 응답이 `components["schemas"]["User"]`
  - use: tsc 통과, node → `Minji`
  - effect: displayName으로 다시 생성 → tsc 종료 코드 2, TS2353 · TS2339 출력 전체 대조
  - caution: tsc 통과, node → `undefined`
  - stopped · now의 package.json · npm ci는 보여 주기 전용(examples.txt에 "실행하지 않음")
- outro: 목록 5줄을 먼저 보여 주고 "오픈에이피아이 · 서버가 · 실행 · 2026년 · 쓰고"에서 차례로 강조, 마지막에 "👍 구독 · 좋아요"
- 검증(verify-video.sh, 렌더링 포함): check 오류 0건, 대사 중 자막 공백 0초, 3분 이하, ffprobe 1080×1920 · 오디오 있음. 장면별 마지막 화면 · outro 강조 순서 · generate/effect 390px 폭 직접 확인, 겹침 · 넘침 없음
- 헬퍼 회귀: 공용 `nodeshorts`에 `npxrun`을 더한 뒤 `cs-jwt-shorts`를 다시 빌드해 `examples.txt` · `index.html` 변화 없음 확인
- 사실 확인(research.md: 이슈 #2874 원문, npm 레지스트리, Unit 42 · Datadog, npm ci 문서) 반영
  - 공지의 "Please migrate to another project" → now에 "공지가 권하듯 대안 검토"(도구 이름 없음)
  - 멈춘 이유(시간 · 건강)와 넘기지 않은 이유(공급망 공격)를 대본 · 화면 · outro에서 분리. 건강은 원문 수준까지만
  - shai-hulud 2차 날짜가 출처마다 달라 처음엔 "9월과 11월"까지만 말했고, STEP 3·4 분량 축소 뒤에는 나레이션 · 화면 모두 "2025년"만 씀. 피해 숫자 없음. 700만은 "seems to be" 수치라 2026년 9월 시점을 붙임
  - TypeScript 6 · 7은 "동작 안 함"이 아니라 "공식 지원 범위(^5.x)는 5"로만
  - Swagger 2.0은 5.x 이하에서만 지원: caution 메모로 넣었다가 분량 축소 때 화면에서 뺌(youtube.md 설명에만 남음)
- 내용 검토: 구현자가 research.md와 대조. 이후 코드 리뷰는 아래 Comments 참고
- 업로드 문구: youtube.md

## 남은 문제

- line_unread 경고(나레이션 1.2배 속도 때문, 허용)
- effect의 tsc 오류는 터미널 폭 때문에 일부만(…) 표시. 전체 출력은 빌드가 대조하고 examples.txt에 남김
- 같은 작업 폴더에 다른 세션의 Spring Security 편 변경(`tools/javashorts.py`, `docs/java-helpers.md`, `cs-spring-security-shorts/` 등)이 섞여 있음. 커밋할 때 나눠야 함
- 남은 일: 업로드 후 README "영상 목록"에 행 추가, 커밋(사용자 요청 때)

## Comments

### 2026-12-15 코드 리뷰 반영

- **화면 명령 = 칠 수 있는 고정 버전 명령**: generate·use·effect·caution의 `npx openapi-typescript …`·`npx tsc`를 `npx openapi-typescript@7.13.0 \` / `    openapi.json -o schema.d.ts`, `npx -p typescript@5.9.3 tsc`로 바꿈. 손으로 적지 않고 빌드가 실행하는 명령(`GEN`·`tsc()`)에서 `nodeshorts.typed()`로 만들고, build.py의 `cmd_rows()`가 33자에 맞춰 ` \` + 4칸 들여쓰기로 줄바꿈(넘치면 빌드 멈춤). `node use.ts`·`node parse.ts`·`npm ci`도 같은 함수로 그림
  - scratchpad에서 화면 명령 그대로 실행해 확인: `npx openapi-typescript@7.13.0 …`(`-p typescript` 없이)는 npx가 peer typescript를 최신 `^5.x`(5.9.3)로 받아 빌드와 바이트까지 같은 `schema.d.ts`를 만듦. `npx -p typescript@5.9.3 tsc` 종료 코드 0, `node use.ts` → `Minji`. 빌드는 새 5.x가 나와도 결과가 안 바뀌게 `-p typescript@5.9.3`을 계속 씀
  - 맨 `npx tsc`는 typescript 없는 폴더에서 npm의 `tsc` 패키지(폐기된 TypeScript 2.0)를 받으므로 화면에 쓰지 않음
- **generate 생성 파일 정확 대조**: `schema.d.ts` 전체를 `GEN_DTS`로 두고 `npx_step(..., files={"schema.d.ts": GEN_DTS})`로 대조. `examples.txt`에 생성 내용이 기록됨. 화면의 다시 들여쓴 발췌는 기존대로 `expect_in`. 대조가 다를 때 헬퍼가 앞 400자 대신 처음 다른 줄 번호와 두 줄을 보여 주도록 고침(TDD red에서 차이가 안 보였음)
- **헬퍼 단계 함수 이름**: `nodeshorts.run`/`write` → `npx_step`/`npx_write`(javashorts가 다시 내보내는 `run(src, fname)`을 가리지 않게). 호출부·`docs/node-helpers.md` 갱신. 문서에 장면이 `cmd_box`처럼 자체 마크업으로 결과를 그려도 된다는 점과 `typed()` 추가
- **now**: `npm ci` 터미널을 `jsshow(..., fname="터미널")` 대신 `cmd_box`로 그림. `cmd_box(record="now-ci")`가 jsshow와 같은 형식으로 `examples.txt`에 "실행하지 않음" 기록(기록 내용 변화 없음)
- **hook**: 설명을 `OpenAPI 3.0·3.1 스키마 → TypeScript 타입`으로(스펙 hook 행). 나레이션(`script.json`)은 바꾸지 않음
- 검증: 아래 결과 참고
- 검증 결과(2026-12-15): `tools/verify-video.sh cs-openapi-typescript-shorts` 통과 — check 오류 0건, 대사 중 자막 공백 0초, 렌더 `output/cs-openapi-typescript-shorts.mp4` 1080×1920 · 오디오 있음 · 2:43. snapshot 시트로 hook·generate·use·effect·caution·now·outro 직접 확인(390px 폭 포함), 겹침·넘침 없음. 회귀: `cs-jwt-shorts` 다시 빌드 후 `git diff --stat cs-jwt-shorts` 변화 없음. `examples.txt`는 generate의 `schema.d.ts (대조함)` 전체 내용만 늘고 나머지(now-ci "실행하지 않음" 포함) 그대로

### 2026-12-15 STEP 3·4 분량 축소

- 사용자: STEP 3·4가 너무 길다. 나레이션(`script.json`)의 effect · caution · stopped · why · handoff를 줄인 뒤 음성 다시 생성, 화면을 나레이션에 맞춰 덜어냄. 나레이션은 이번 작업에서 더 바꾸지 않음
- 장면 길이(간격 포함): effect 12.0 → 8.8초, caution 10.3 → 7.4초, stopped 14.7 → 10.8초, why 14.2 → 6.8초, handoff 21.7 → 13.4초. STEP 3 22.3 → 16.1초, STEP 4 50.6 → 31.0초. 전체 2:43(162.7초) → 2:17(137.0초)
- 화면에서 뺀 것
  - effect: crumb 줄(파일 이름표 "바뀐 openapi.json · User 중"으로 합침), 터미널의 다시 생성 명령 줄(라벨 "타입 다시 생성 → tsc"로). 설명을 "컴파일 단계에서 오류"로. 빌드의 생성 → tsc 통과 → 스키마 변경 → 재생성 → tsc 종료 코드 2 · 오류 대조는 그대로
  - caution: Swagger 2.0 메모(나레이션에 없음). 설명 "실행 중 검사는 없다". tsc 통과 · node → `undefined` 대조 그대로
  - stopped: 마지막 버전 7.13.0 · 보안 패치 카드(보안 패치는 설명 줄, 7.13.0은 package.json 이름표에 남김), TypeScript 6.0.3(7.0.2만)
  - why: 2번 행 "다른 메인테이너들도", 후원 카드. 공지 원문 "a matter of time, not money"는 메모 한 줄로
  - handoff: 공급망 공격 정의의 보조 줄, shai-hulud 날짜 "9월 · 11월"(→ "2025년"), 흐름 3단계 → 2단계(토큰 → 다른 패키지에 악성 버전 → 퍼짐). 결정 · "멈춘 이유는 시간 · 넘기지 않은 이유는 공급망 공격" 그대로
  - 안 쓰게 된 CSS(.big2, card last · q · a, handoff note small) 정리
- 검증: `tools/verify-video.sh cs-openapi-typescript-shorts` 통과 — 빌드(예제 대조) · check 오류 0건 · 대사 중 자막 공백 0초 · 렌더 `output/cs-openapi-typescript-shorts.mp4` 1080×1920 · 오디오 있음 · 2:17. 바뀐 다섯 장면의 마지막 화면과 effect · caution 390px 폭(review-phone-5) 직접 확인, 겹침 · 넘침 없음

### 2026-12-15 공급망 공격 부분 삭제

- 사용자 요청으로 handoff 장면(공급망 공격 · shai-hulud · "넘기지 않은 이유")을 통째로 뺌. 장면 12개 → 11개, STEP 4는 stopped · why
- outro 나레이션 "이유는 시간, 넘기지 않은 건 공급망 공격 때문이에요" → "이유는 메인테이너의 시간 부족이에요", 목록 줄도 같게. 썸네일 칩 "공급망 공격" 삭제
- youtube.md: 제목 끝 키워드 "공급망 공격" → "실행 중 검사 없음", 설명의 "왜 안 넘기나" 줄과 Unit 42 · Datadog 출처 삭제
- 위 본문의 공급망 공격 · shai-hulud 관련 기록은 당시 작업 기록으로 남김(현재 영상에는 없음)
- 길이: 2:17 → 약 2:03(122.5초)
