# 03: STEP 3 같은 순서로 잡기

**What to build:** main 마지막 줄만 `work("서준", A, B)`로 바꾸면 항상 끝나는 것을 보여 준다. `work`는 "STEP 1과 같음" 라벨로 두고 main만 다시 그려 바뀐 줄을 주황 강조한다.

- `jmulti` 20회: 매 실행 정확히 4줄, 사람마다 `첫 번째 잡음` → `둘 다 잡음`, 한 사람의 두 줄이 이어서 나옴
- 화면 예시: 민수 2줄 → 서준 2줄
- 이유 한 문장: 먼저 A를 잡은 쪽이 B까지 잡고, 다른 쪽은 A부터 기다린다

자세한 결정은 [../spec.md](../spec.md).

**Blocked by:** 01

**Status:** resolved

- [x] order 예제가 `jmulti` 20회를 통과하고, 화면 예시도 같은 조건을 통과한다
- [x] 나레이션이 해결 범위를 과장하지 않는다
- [x] `tools/verify-video.sh java-deadlock-shorts --no-render` 통과

## Comments

- `jmulti` 20회 통과. 독립 검토: 출력 순서(한 스레드 두 줄 → 다른 스레드)는 synchronized가 보장함을 확인.
