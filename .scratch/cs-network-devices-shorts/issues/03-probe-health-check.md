# 03: 헬스 체크 실험(probe_servers · probe_check · probe_run)

**What to build:** 스펙의 실험 코드(`lb.mjs`, 35줄, 초안은 `.scratch/cs-network-devices-shorts/lb.draft.mjs`)를 영상 폴더에 두고, 빌드가 실제로 실행해 결과를 대조한다.
- 실행 전: 3001 · 3002번 포트가 이미 쓰이고 있으면 이유를 말하고 멈춘다
- 실행: `node lb.mjs`, 종료 코드 ≠ 0이거나 몇 초 안에 끝나지 않으면 멈춘다
- 대조: 출력이 정확히 네 줄 `A` · `B` · `A` · `A`. 결과는 `examples.txt`에 기록
화면 코드는 실행한 파일 하나에서 잘라 세 장면(앞부분: 서버 A · B / 뒷부분: `healthCheck()` · `send()` / 실행 순서 6줄 + 실제 결과)에 넣고, 이어 붙이면 원본과 같은지 빌드가 확인한다. probe_check에 `.note` "실제 로드밸런서는 클라이언트와 서버 사이에서 이 일을 해요", probe_run에서 `B.close()` 줄을 빨강으로 강조한다.

**Blocked by:** 01

**Status:** resolved

- [x] 코드 줄 33자 이하, 숨긴 줄 없음
- [x] 출력이 기대와 다르면 빌드가 멈춘다(기대값 하나를 바꿔 실제로 멈추는지 확인)
- [x] 세 조각을 이어 붙인 코드가 실행한 파일과 같지 않으면 빌드가 멈춘다

## Comments

- 2026-12-21: 빌드가 lsof로 3001 · 3002번을 먼저 확인하고 node lb.mjs를 실행해 A B A A를 대조. 기대값을 A B A B로 바꾸면 멈추는 것 확인. 화면 코드 세 조각은 빈 줄에서 잘라 이어 붙이면 원본과 같은지 assert.
