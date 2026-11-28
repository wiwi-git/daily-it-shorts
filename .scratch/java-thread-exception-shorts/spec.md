# 스펙: 자바 입문 스물일곱 번째 — 스레드 안의 예외

Status: resolved

## Problem Statement

20편에서 `try-catch`로 예외를 잡았고, 22·24편에서 스레드와 스레드 풀을 배웠다. 하지만 **다른 스레드에서 난 예외가 어떻게 되는지**는 다루지 않았다. 입문자는 이렇게 헷갈린다.

- 스레드 하나에서 예외가 나면 프로그램 전체가 멈춘다고 생각한다. 실제로는 그 스레드만 끝나고 `main`은 계속 돈다
- `t.start()`를 `main`의 `try-catch`로 감싸면 잡힌다고 생각한다. 실제로는 못 잡는다
- 오류 메시지가 나왔으니 프로그램이 실패로 끝났다고 생각한다. 실제로는 종료 코드 0(성공)으로 끝난다
- 24편의 `Future.get()`이 예외를 어떻게 알려 주는지 모른다

기준 자료: [../java-thread-shorts/not-covered.md](../java-thread-shorts/not-covered.md)의 "스레드 안의 예외"(중요도 중간). 기획 회의(2026-11-28)에서 Q1~Q5 추천안으로 확정했다.

## Solution

시리즈 스물일곱 번째 영상 "스레드 안의 예외"를 기존 영상과 같은 디자인·제작 방식으로 만든다. 썸네일도 이 영상 하나만 만든다.

- 영상 규격: 1080×1920, 2분 30초 이하(실제 약 1분 40초), 1.2배 템포
- 핵심 메시지: 예외는 **그 예외가 난 스레드**에서만 잡을 수 있다. 스레드 안에서 잡거나, 풀이라면 `Future.get()`이 감싸서 전해 준다
- 예시: 20편의 점수 검사 메소드를 값을 돌려주도록 바꾼 `checkScore(int s)`(0~100 밖이면 `IllegalArgumentException("점수 오류: " + s)`). 24편의 민수 85(정상)·서준 120(예외)

| id | 장면 | 진행 표시 | 내용 |
|---|---|---|---|
| hook | 도입 | — | 150px "스레드 안의 <em>예외</em>" + `checkScore` 코드(20편 되짚기) + `.warn` "main의 try-catch로는 못 잡아요" |
| crash | 1. 그 스레드만 끝나요 | 1 | 스레드 두 개(민수 85·서준 120) + `start`·`join`·`main 끝`. 출력 `민수 85` / `main 끝` + 빨간 stderr 상자(`Exception in thread "Thread-1" …`). `.note` 종료 코드 0 |
| trap | 2. main에서는 못 잡아요 | 2 | `start`·`join`을 `try { } catch (IllegalArgumentException e)`로 감쌈 → `main이 잡음`은 안 나옴. 같은 stderr |
| inside | 3. 스레드 안에서 잡기 | 3 | 서준 람다 안에 `try-catch` + `e.getMessage()` → `서준 점수 오류: 120`, stderr 없음. `.note` `setUncaughtExceptionHandler` |
| future | 4. 풀에서는 Future로 | 4 | 풀에 `submit(() -> checkScore(120))` → `f.get()`이 `ExecutionException` → `e.getCause()`로 원래 예외. 출력 `원인: 점수 오류: 120`(화면 높이 때문에 `main 끝` 줄은 뺌) |
| outro | 정리 | — | 5줄 정리 + 👍 구독 · 좋아요 |

## User Stories

1. 시청자로서, 20편의 점수 검사 코드를 다시 보며 시작하고 싶다. 무엇이 예외를 던지는지 바로 알 수 있기 때문이다.
2. 시청자로서, 한 스레드에서 예외가 나도 다른 스레드와 `main`은 계속 실행되는 것을 보고 싶다. 예외의 범위를 정확히 알 수 있기 때문이다.
3. 시청자로서, 실제 오류 메시지(`Exception in thread "Thread-1"`)를 보고 싶다. 내 프로그램에서 같은 메시지를 보면 알아볼 수 있기 때문이다.
4. 시청자로서, 오류 메시지가 나와도 종료 코드는 0이라는 것을 알고 싶다. 오류를 놓치기 쉬운 이유를 알 수 있기 때문이다.
5. 시청자로서, `main`의 `try-catch`로 감싸도 못 잡는 것을 보고 싶다. 흔한 오해를 직접 확인할 수 있기 때문이다.
6. 시청자로서, 그 이유(try-catch는 자기 스레드에서 난 예외만 잡는다)를 한 문장으로 듣고 싶다.
7. 시청자로서, 람다 안에 `try-catch`를 넣는 고친 코드를 보고 싶다. 바로 따라 할 수 있기 때문이다.
8. 시청자로서, 잡지 못한 예외를 받는 다른 방법(`setUncaughtExceptionHandler`)의 이름을 알고 싶다. 더 찾아볼 수 있기 때문이다.
9. 시청자로서, 스레드 풀에서는 `Future.get()`이 `ExecutionException`으로 예외를 전해 준다는 것을 보고 싶다. 24편 코드와 이어지기 때문이다.
10. 시청자로서, `getCause()`로 원래 예외를 꺼내는 코드를 보고 싶다.
11. 시청자로서, 정리 장면에서 핵심 다섯 가지를 한 화면에 보고 싶다.
12. 시청자로서, 단어 단위 자막과 모바일에서 읽히는 화면을 원한다.
13. 제작자로서, stderr에 나온 오류 메시지와 종료 코드 0을 빌드가 실제로 확인하길 원한다. 영상의 핵심 주장이기 때문이다.
14. 제작자로서, 공용 헬퍼에 stderr 검사를 넣어도 기존 영상의 빌드 결과가 그대로이길 원한다.

## Implementation Decisions

- **새 영상 프로젝트**: `java-thread-exception-shorts`. 26편의 음성·빌드 스크립트를 복사해 장면만 바꾼다(`J.load(speed=1.2)`, TTS `+34%`).
- **상단 바 브랜드**: `자바 <em>스레드 예외</em> 정리`. 진행 표시: crash 1 · trap 2 · inside 3 · future 4.
- **공용 모듈 변경** (`tools/javashorts.py`): `jmulti(err=)` — 매 실행의 stderr가 `err(stderr)`를 만족해야 한다(종료 코드는 0이어야 함, 0이 아니면 기존처럼 빌드 중단). 첫 실행의 stderr를 `LAST["err"]`와 `examples.txt`에 남긴다. 새 헬퍼 `eterm(lines)` — 화면 줄바꿈 `lines`가 stderr 첫 줄과 같은지 확인하고 빨간 상자로 그린다. 기본값은 지금과 같아 기존 영상 결과가 바뀌지 않는다(24·25편 다시 빌드해 차이 없음 확인). `docs/java-helpers.md`에 추가한다.
- **용어**: 스레드, 메인 스레드, 스레드 풀, 퓨처, 작업(GLOSSARY 기존 용어). 새 용어 **종료 코드**(프로그램이 끝날 때 운영체제에 알리는 숫자, 0은 성공)를 GLOSSARY에 등록한다.
- **읽는 법**: 체크스코어, 일리걸 아규먼트 익셉션, 익스큐션 익셉션, 겟, 겟 메시지, 겟 코즈, 셋 언코트 익셉션 핸들러, 서브밋.
- **예제 코드** (33자 이하)
  - `checkScore`: `static int checkScore(int s) {` / `if (s < 0 || s > 100)` / `throw new` / `IllegalArgumentException(` / `"점수 오류: " + s);` / `return s;` / `}`
  - 스레드: `Thread t1 = new Thread(() ->` / `System.out.println(` / `"민수 " + checkScore(85)));`, 서준은 120
  - `J.MAIN_THROWS = "InterruptedException"`(`join`·`get`), `J.IMPORTS = ["import java.util.concurrent.*;"]`
- **장면별 기대 결과** (모두 `jmulti` 20회, 종료 코드 0)
  - crash·trap: stdout 정확히 `민수 85\nmain 끝\n`. stderr 첫 줄 `Exception in thread "Thread-1" java.lang.IllegalArgumentException: 점수 오류: 120`, 그런 줄이 한 번만
  - inside: stdout 앞 두 줄이 `민수 85`·`서준 점수 오류: 120`(순서 무관), 마지막 `main 끝`. stderr 비어 있음
  - future: stdout `원인: 점수 오류: 120\n`, stderr 비어 있음
- **사실 표현의 정확성**
  - "try-catch는 그 try 블록을 실행하는 스레드에서 난 예외만 잡는다"
  - 종료 코드 0은 "`main` 메소드가 예외 없이 끝났기 때문"이다(`java` 런처 기준, `System.exit` 없음). 다른 스레드의 잡지 않은 예외는 종료 코드를 바꾸지 않고, `main`이 예외를 던지면 0이 아니다. 나레이션은 "이 프로그램은"으로 한정한다(독립 검토에서 이유 정정)
  - `Future.get()`은 작업이 예외로 끝나면 `ExecutionException`을 던지고, 원래 예외는 `getCause()`로 얻는다
  - `Thread-1`은 이름을 정하지 않은 스레드에 자동으로 붙는 이름(29편에서 다룸)이다. 나레이션에서 번호 규칙은 말하지 않는다
- **썸네일**: "JAVA 입문 · 27편" → 큰 "스레드 안의 <em>예외</em>" → "main은 못 잡아요" → 칩 `Exception in thread · try-catch · Future`.

## Testing Decisions

- 빌드가 위 기대 결과를 대조하고 다르면 멈춘다(stdout, stderr, 종료 코드).
- 공용 모듈 회귀: `java-pool-shorts`, `java-stop-shorts`를 다시 빌드해 `git status`에 차이가 없어야 한다.
- `tools/verify-video.sh java-thread-exception-shorts`: check 오류 0건, 자막 공백 0초, snapshot 확인(가장 빽빽한 future 장면), 렌더링 후 1080×1920·오디오.
- 독립 사실 검토: 새 에이전트가 Java SE API(`Thread`, `Thread.UncaughtExceptionHandler`, `Future`, `ExecutionException`), JLS 11장(예외), `System.exit`·`Runtime.exit` 문서를 근거로 스펙·티켓·구현을 검토한다.

## Out of Scope

- `setUncaughtExceptionHandler` 실행 예제(메모만) — 장면이 하나 더 필요하고 입문 우선순위가 낮음
- 스레드 이름 규칙(`Thread-1`) — 29편 기초 보충에서 다룸
- `submit` 대신 `execute`로 맡겼을 때의 차이(풀 스레드의 잡지 않은 예외가 stderr로 나옴) — 비교 장면이 하나 더 필요
- `CompletableFuture.exceptionally`, 체크 예외를 `Callable`에서 던지기
- 스택 트레이스 읽는 법(첫 줄만 보여 줌)

## Further Notes

- 기획 중 OpenJDK 25.0.4에서 확인: 서준 스레드 예외 시 stderr에 `Exception in thread "Thread-1" java.lang.IllegalArgumentException: 점수 오류: 120` + 스택, stdout은 `main 끝`까지 나오고 종료 코드 0. `start`를 감싼 `try-catch`는 잡지 못함.
- 유튜브 제목(안): "자바 입문 27편: 스레드 안의 예외 | Exception in thread · try-catch · Future · ExecutionException #shorts".
- 커밋·푸시는 사용자가 요청할 때만 한다.
