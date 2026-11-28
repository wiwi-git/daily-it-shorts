# 04: STEP 4 ReentrantLock + tryLock

**What to build:** 반대 순서를 그대로 두고 `ReentrantLock`의 `tryLock()`으로 바꾸면 못 잡을 때 바로 포기하고 `finally`에서 풀어서 프로그램이 끝나는 것을 보여 준다.

- 스펙의 trylock `work`를 그린다. `import java.util.concurrent.locks.*;`는 라벨로 보여 주고, 이 예제에만 `J.IMPORTS`를 쓴다
- `jmulti` 20회: 매 실행 2줄, 민수·서준 한 줄씩, 각 줄은 `포기`/`둘 다 잡음`, `포기` 1줄 이상
- 화면 예시 `민수: 포기` / `서준: 포기`, 라벨 "실행 결과 예시"
- `.note`: `tryLock(1, SECONDS)` = 1초까지 기다려 보기 · 실제로는 잠시 뒤 다시 시도

자세한 결정은 [../spec.md](../spec.md)의 "기획 결정 변경".

**Blocked by:** 01

**Status:** resolved

- [x] trylock 예제가 `jmulti` 20회를 통과하고, 화면 예시도 같은 조건을 통과한다
- [x] `unlock()`이 `finally`에 있고 나레이션이 20편 `finally`와 잇는다
- [x] 가장 빽빽한 장면을 390px 폭으로 줄여도 읽힌다
- [x] `tools/verify-video.sh java-deadlock-shorts --no-render` 통과

## Comments

- trylock(work)·tryrun(main+결과) 두 장면으로 나눔. 기획의 `tryLock(1, SECONDS)` 대신 인자 없는 `tryLock()`(스펙 "기획 결정 변경").
- 독립 검토 반영: 두 번째 잠금 객체도 try-finally로 풀기, 메모를 `tryLock(1, TimeUnit.SECONDS)` + InterruptedException 처리 필요로 정정, "락 메소드로 잡고", 검사에서 `포기` 필수 조건 제거.
