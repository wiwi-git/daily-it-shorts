# 04: STEP 4·5 (stopped · why · handoff · now)

**What to build:** 업데이트 중단 이야기를 네 장면으로 완성한다.
- stopped: 2026-09-19 공지, 원문 `maintenance mode` 한 번, 보안 패치도 없음, 마지막 버전 `7.13.0`, TypeScript 6·7이 나왔지만 공식 지원 범위는 `"typescript": "^5.x"`
- why: 건강 문제와 삶의 변화로 시간이 줄었다. "돈이 아니라 시간의 문제". 다른 메인테이너들도 이끌 여건이 아니다
- handoff: 공급망 공격의 한 줄 정의와 shai-hulud 사례. 그래서 믿을 수 없는 사람에게 넘기느니 멈추기로 했다
- now: `^` 없이 정확한 버전으로 고정하고 `npm ci`를 쓴다. 대안을 검토한다

실행하는 예제는 없다.

**Blocked by:** 02

**Status:** resolved

- [x] 모든 사실 문장(날짜 · 700만 · 이유 · shai-hulud 시기 · `^5.x` · `npm ci` 동작)이 `research.md`의 출처와 맞는다
- [x] "보안 때문에 멈췄다"처럼 두 이유를 섞은 문장이 없다. 건강 문제는 원문 표현까지만 쓴다
- [x] "6·7에서는 동작하지 않는다"고 단정하지 않는다. shai-hulud 피해 숫자는 쓰지 않거나 완화한다
- [x] 대안 도구 이름이 없다
- [x] now의 `package.json`·`npm ci` 코드는 `jsshow`로 그리고 `examples.txt`에 "실행하지 않음"으로 남는다
- [x] 진행 표시: stopped·why·handoff → 4, now → 5

## Comments

**2026-12-15** — 네 장면을 완성했다. 실행하는 예제는 없다.
- stopped: 제목 "2026-09-19 공지", `.note`에 공지 제목 원문 "openapi-typescript in **maintenance mode**"(이슈 #2874, 원문 노출은 여기 한 번), 카드 두 장(마지막 버전 `7.13.0` · 보안 패치 없음), `package.json`의 `"peerDependencies": { "typescript": "^5.x" }`(`jsshow`), 아래 줄 "TypeScript는 이미 6.0.3 · 7.0.2 → 공식 지원 범위는 5.x". "동작하지 않는다"는 말은 없다.
- why: 제목 "돈이 아니라 시간", desc에 메인테이너 한 줄 정의. 번호 줄 1 "건강 문제와 삶의 변화 → 쓸 수 있는 시간이 줄었다", 2 "다른 메인테이너들도 → 이끌 여건이 아니다", 카드 "후원을 더 하면? 돈으로 해결되는 문제가 아니다" · "공지의 답: a matter of time, not money". 건강은 원문 수준까지만 말하고 보안 이야기는 없다.
- handoff: 공급망 공격의 한 줄 정의(`.note`), "shai-hulud · 2025년 9월 · 11월" 아래 세 단계 흐름(훔친 npm 토큰 → 다른 패키지에 악성 버전 배포 → 설치한 곳에서 또 토큰을 훔쳐 스스로 퍼짐, research.md 5절의 Unit 42·Datadog 설명). 피해 숫자는 쓰지 않았다. `.warn` "완전히 믿지 못하는 사람에게 넘기느니 멈춘다" + "멈춘 이유는 시간 · 넘기지 않은 이유는 공급망 공격"으로 두 이유를 화면에서도 나눴다.
- now: `package.json`의 `"devDependencies": { "openapi-typescript": "7.13.0" }`(`jsshow`), 비교 카드 `"^7.13.0"`(7.x 안의 새 버전도 설치될 수 있다) · `"7.13.0"`(이 버전만), 터미널 `npm ci`(`jsshow`) + "락파일(package-lock.json)에 적힌 그대로 설치 / package.json과 맞지 않으면 설치하지 않고 멈춘다"(research.md 8절), `.note` 공지 원문 "Please migrate to another project" → 대안 검토. 도구 이름은 없다.
- `examples.txt`에 stopped의 package.json, now의 package.json · 터미널이 "실행하지 않음 (보여 주기 전용)"으로 남는다. 진행 표시는 PROG 그대로(stopped·why·handoff 4, now 5).
- 공용 CSS의 `.flow`·`.step`과 이름이 겹쳐 굵은 글자 옆에 틈이 생겨서 이 영상 전용 이름 `.hflow`·`.fstep`을 쓴다.
- 나레이션 변경 없음.
- `verify-video.sh --no-render`: check 오류 0건, 자막 공백 0초, 전체 162.7초. snapshot(전체 폭·휴대폰 폭)에서 네 장면 겹침·넘침 없음.
