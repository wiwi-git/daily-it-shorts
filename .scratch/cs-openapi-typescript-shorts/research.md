# 사실 확인: openapi-typescript

2026-12-15 · 원문을 직접 받아서 확인함. 이슈는 `gh issue view 2874 -R openapi-ts/openapi-typescript`, npm 사실은 `npm view`, `npm ci`는 설치된 npm 11.6.2에 들어 있는 공식 문서(`docs/content/commands/npm-ci.md`, docs.npmjs.com 페이지와 같은 원본)로 확인했다. 인용은 짧게 줄였다.

- 공지(이슈 #2874): https://github.com/openapi-ts/openapi-typescript/issues/2874
- 소개: https://openapi-ts.dev/introduction
- npm: `npm view openapi-typescript` · `npm view typescript`
- Unit 42: https://unit42.paloaltonetworks.com/npm-supply-chain-attack/
- Datadog: https://securitylabs.datadoghq.com/articles/shai-hulud-2.0-npm-worm/
- npm ci: https://docs.npmjs.com/cli/commands/npm-ci

---

## 1. 업데이트 중단 공지 — 날짜 · 범위

**결론**: 2026-09-19(UTC 15:40) 메인테이너 drwpow가 올린 이슈 #2874. 제목 "openapi-typescript in maintenance mode". 보안 패치를 **포함해** 업데이트가 없다. 이슈는 지금도 열려 있다(OPEN).

**근거**
- 본문 첫 줄: "openapi-typescript is in maintenance mode and won't be getting any more updates."
- "Any more updates? Like, security patches, too?" → "Yes—no updates. As of Sep 19, 2026 (this post)…"
- 같은 줄 뒤: 직접 손으로 쓴 코드가 대부분이라 외부 의존성이 깊지 않다는 설명도 있다("little-to-no external code")
- "Please migrate to another project." / "Please use an alternative."
- 소개 페이지(openapi-ts.dev)에도 "in maintenance mode" 안내가 붙어 있다

**대본 반영**: stopped 나레이션 "2026년 9월 19일, 업데이트 중단을 발표했어요. 보안 패치도 더는 나오지 않아요." 화면에 원문 `maintenance mode`를 한 번. 공지 자체가 "다른 프로젝트로 옮기라"고 권한다 → now 장면의 "대안 검토"는 공지와 맞다(오히려 공지가 더 강하게 "옮기라"고 함. 티켓 04에서 "옮길 준비"로 써도 됨).

## 2. 2018년 시작 · 하루 700만 다운로드

**결론**: 둘 다 공지 원문(메인테이너 본인의 말). 700만은 npm 집계를 직접 인용한 것이 아니라 메인테이너가 "seems to be"라고 쓴 수치다.

**근거**
- "This project had its start back in 2018 …"(GitHub 저장소 생성일도 2018-12-13)
- "In Aug 2024 … passed 1M downloads/day, Jan 2025 it was 2M/day, and I don't even understand now it seems to be at 7M/day in Sep 2026"

**대본 반영**: hook "2018년에 시작해, 2026년 9월엔 하루 칠백만 번 내려받혔어요." 칩 `2018년 시작` · `하루 700만 다운로드(2026.9)`. 그대로 유지.

## 3. 멈춘 이유(주) — 건강 · 시간

**결론**: 주된 이유는 메인테이너의 건강 문제와 삶의 변화로 오픈소스에 쓸 시간이 줄어든 것. 다른 메인테이너들도 이끌 여건이 아니다. 돈으로 해결되지 않는다.

**근거**
- "I've had some health issues combined with life events that have left me with diminishing time to contribute to open source outside my day job."
- "The maintainers … have also had changes over the years where they aren't able to lead the project."
- "Can we just pay more to fund it?" → "Sadly, no, it's a matter of time, not money."
- 결정은 "the only option available to take care of my health"

**대본 반영**: why 나레이션은 "건강 문제와 삶의 변화로 시간이 줄었다", "돈이 아니라 시간의 문제"까지만. 개인사는 더 말하지 않는다.

## 4. 넘기지 않은 이유 — shai-hulud · 공급망 공격

**결론**: "넘길 수 있나?"에 대한 답이 "No". 이유는 (1) 함께한 메인테이너들이 전적으로 맡을 수 없고, (2) shai-hulud 공격이 늘어 완전히 믿지 못하는 사람에게는 넘기지 않겠다는 것. 이 프로젝트는 표적이고, 업데이트를 멈추는 것이 대규모 감염보다 낫다고 했다. → **멈춘 이유가 보안은 아니다.** 보안은 "넘기지 않은 이유"다.

**근거**
- "With the rise of shai-hulud attacks, I won't hand off this project to someone I don't trust completely."
- "This project is a target and will continue to be, and halting updates is a much more preferable alternative to a widespread compromise."

**대본 반영**: handoff에서만 공급망 공격·shai-hulud를 말한다. why와 섞지 않는다.

## 5. shai-hulud 시기 · 퍼지는 방식

**결론**: 1차 2025년 9월, 2차(Shai-Hulud 2.0) 2025년 11월(Unit 42 "early November"에 처음 보고, Datadog은 11월 24일에 커뮤니티가 발견, 감염 배포가 24일에 집중). 훔친 npm 토큰으로 그 사람이 관리하는 다른 패키지에 악성 버전을 올려 스스로 퍼진다. 피해 규모는 업체·시점마다 다르다(Unit 42 1차 "hundreds of software packages", Datadog 2차 796개 패키지·1,092개 버전).

**근거**
- Unit 42: 토큰을 훔친 뒤 그 개발자로 레지스트리에 인증 → 관리하는 다른 패키지에 코드를 넣어 배포, "spread exponentially without direct actor intervention"
- Datadog: `.npmrc`의 토큰 → 그 사용자의 패키지 목록 → 최대 100개에 preinstall 추가·패치 버전 올려 `npm publish`, "self-replicate without a connection to a command-and-control server"

**대본 반영**: 날짜는 "2025년 9월과 11월"까지만. 숫자는 쓰지 않는다(필요하면 "수백 개 패키지"). 스펙의 "11월 21~24일"은 출처마다 시작일이 달라 일(日)은 말하지 않는다.

## 6. 마지막 버전 · peerDependencies · TypeScript 6·7

**결론**: 마지막(=`latest`) 버전은 `7.13.0`(npm 배포 2026-02-11). `peerDependencies`는 `{ typescript: '^5.x' }`. TypeScript는 `latest` `7.0.2`(2026-07-08), 6.0.3은 2026-04-16 배포. 공식 지원 범위가 5.x에 머물러 있을 뿐, "6·7에서 동작하지 않는다"는 근거는 확인하지 않았다(단정 금지).

**근거**: `npm view openapi-typescript@7.13.0 peerDependencies` → `{ typescript: '^5.x' }`; `npm view openapi-typescript dist-tags` → `latest: 7.13.0`; `npm view typescript dist-tags` → `latest: 7.0.2`; `npm view typescript time` → 6.0.3 `2026-04-16`, 7.0.2 `2026-07-08`
- 참고: 마지막 배포(2026-02)는 공지(2026-09)보다 7개월 앞선다. 공지에서도 그동안 이슈·PR에 답하지 못했다고 사과한다("radio silence")

## 7. OpenAPI 3.0·3.1 · 타입만 · Swagger 2.0

**결론**: OpenAPI 3.0·3.1을 지원한다. 결과물은 런타임이 없는 타입("runtime-free types")이다. OpenAPI 2.x(Swagger 2.0)는 5.x 이하에서만 지원(npm dist-tag `swagger-v2: 5.4.2`).

**근거**: 소개 페이지 "Supports OpenAPI 3.0 and 3.1", "runtime-free types", "OpenAPI 2.x is supported with versions `5.x` and previous". 기본 명령 예 `npx openapi-typescript ./path/to/my/schema.yaml -o ./path/to/my/schema.d.ts`

**대본 반영**: hook "타입만 만들고 실행 코드는 만들지 않아요". caution `.note`(티켓 03)는 "Swagger 2.0은 5.x 이하에서만".

## 8. `npm ci`

**결론**: lockfile(`package-lock.json` 또는 `npm-shrinkwrap.json`)이 꼭 있어야 하고, `package.json`과 맞지 않으면 lockfile을 고치지 않고 오류로 멈춘다. `package.json`·lockfile을 절대 쓰지 않는다("installs are essentially frozen"). 기존 `node_modules`는 지우고 시작한다.

**대본 반영(티켓 04)**: "엔피엠 씨아이는 락파일에 적힌 그대로 설치하고, 맞지 않으면 멈춰요."

## 영상에 넣지 않은 것

- 2026 로드맵(토론 #2559)의 maintenance mode 이야기: 영상에서 쓰지 않는다(용어집 Flagged ambiguities)
- 공지가 언급한 사용처(GitHub, Netlify 등)·후원금 처리: 범위 밖
- 대안 도구 이름: 공지가 "충분히 검증하기 전에는 추천하지 않겠다"("I don't want to carelessly recommend something yet without fully vetting it")고 했으므로 말하지 않는다
