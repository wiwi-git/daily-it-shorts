# 스레드 마무리 3편 제작 보고서 (27·28·29편)

작성일 2026-11-28 · 요청: A(스레드 안의 예외)·B(스레드 안전 더 깊이)·D(스레드 기초 보충) 세 편을 내용 결정 → 스펙 → 티켓 → 구현 → 새 에이전트 검증까지 진행하고, 검토용 보고서 제출.

## 한눈에 보기

| 편 | 주제 | 길이 | 영상 | 썸네일 | 독립 검토 | 상태 |
|---|---|---|---|---|---|---|
| 27 | 스레드 안의 예외 | 1:40 | `output/java-thread-exception-shorts.mp4` | `output/java-thread-exception-shorts-thumb.png` | 오류 1(문서) · 오해 소지 4 · 불일치 4 · 제안 3 → 모두 반영 | 업로드 대기 |
| 28 | 스레드 안전 더 깊이 | 1:43 | `output/java-concurrent-map-shorts.mp4` | `output/java-concurrent-map-shorts-thumb.png` | 오해 소지 1 · 제안 3 → 모두 반영 | 업로드 대기 |
| 29 | 스레드 기초 보충 (시리즈 마무리) | 1:48 | `output/java-thread-basics-shorts.mp4` | `output/java-thread-basics-shorts-thumb.png` | 오류 1(설명란) · 불일치 2 · 오해 소지 1 · 제안 4 → 모두 반영 | 업로드 대기 |

- 영상 주소: 아직 업로드 전이라 로컬 파일 경로입니다(저장소 루트 기준, `output/`은 git 제외). 업로드하시면 URL을 README·not-covered에 넣겠습니다.
- 세 편 모두 `tools/verify-video.sh` 전체 통과: HyperFrames check 오류 0건, 대사 중 자막 공백 0초, 1080×1920·오디오 트랙 확인, 장면 스냅샷 직접 확인.
- 화면의 모든 자바 예제는 빌드가 OpenJDK 25로 실제 컴파일·실행해 대본의 기대 결과와 대조했습니다(실행마다 다른 예제는 20회).
- 편마다 스펙·티켓·검토 기록: `.scratch/<폴더>/spec.md`, `issues/`, `review.md`, 업로드 문구 `youtube.md`.
- 아무것도 커밋하지 않았습니다.

---

## 27편 · 스레드 안의 예외 (`java-thread-exception-shorts`)

![27편 썸네일](../output/java-thread-exception-shorts-thumb.png)

**제목(안)**: 자바 입문 27편: 스레드 안의 예외 | Exception in thread · try-catch · Future · ExecutionException #shorts

**다룬 내용** (예시: 20편 `checkScore` + 민수 85·서준 120)
1. 잡지 않은 예외는 **그 스레드만** 끝낸다 — 서준 스레드는 stderr에 `Exception in thread "Thread-1" …`를 남기고 끝나지만 민수와 `main`은 계속, 이 프로그램은 **종료 코드 0**
2. `start()`·`join()`을 `main`의 `try-catch`로 감싸도 **못 잡는다** — try-catch는 자기 스레드에서 난 예외만 받음
3. 해결 ①: 람다식 **안에서** `try-catch` + `e.getMessage()` (메모: `setUncaughtExceptionHandler`)
4. 해결 ②: 풀에 `submit`하면 `Future.get()`이 `ExecutionException`으로 감싸 던지고, `getCause()`로 원래 예외를 꺼냄(24편 연결)

**제외한 내용과 이유**
- `setUncaughtExceptionHandler` 실행 예제 — 장면이 하나 더 필요하고 입문 우선순위가 낮아 메모 한 줄로
- `submit` 대신 `execute`로 맡겼을 때의 차이 — 비교 장면이 하나 더 필요(정리 문구를 "submit하면"으로 범위 한정)
- 스레드 이름 규칙(`Thread-1`) — 29편에서 다룸
- `CompletableFuture.exceptionally`, `Callable`의 체크 예외, 스택 트레이스 읽는 법 — 입문 범위 밖, 첫 줄만 보여 줌

**제작 중 바꾼 것**
- 공용 헬퍼에 `jmulti(err=)`·`eterm()` 추가: 스레드 예외는 stderr로만 나오고 종료 코드가 0이라 기존 헬퍼로는 검증할 수 없었음. 기본값은 기존과 같고, 24·25·26편을 다시 빌드해 결과물에 차이가 없음을 확인
- STEP 4는 화면 높이 때문에 `main 끝` 줄과 import 라벨을 뺌

**검토에서 바로잡은 핵심**: 용어집·스펙의 "종료 코드 0인 이유"가 틀렸음(실제 기준은 `main` 메소드가 예외 없이 끝났는가). `setUncaughtExceptionHandler`를 "한곳에서 받는"이라 한 것 → 그 스레드 하나 대상. 정리 문구에 "잡지 않은" 추가.

**결론**: 핵심 주장(그 스레드만 끝남·main에서 못 잡음·종료 코드 0·ExecutionException)을 빌드가 stdout·stderr·종료 코드까지 실행으로 확인했습니다. 업로드해도 된다고 판단합니다.

**공식 문서**
- Thread · ThreadGroup.uncaughtException · Runtime.exit — https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html · …/ThreadGroup.html · …/Runtime.html
- Future · ExecutionException · ExecutorService — https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Future.html · …/ExecutionException.html · …/ExecutorService.html
- JLS 11.3(예외 처리), 12.8(프로그램 종료), 14.20.1(try-catch) — https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html · jls-12.html · jls-14.html
- OpenJDK 런처 종료 코드 — https://github.com/openjdk/jdk/blob/jdk-25%2B36/src/java.base/share/native/libjli/java.c

---

## 28편 · 스레드 안전 더 깊이 (`java-concurrent-map-shorts`)

![28편 썸네일](../output/java-concurrent-map-shorts-thumb.png)

**제목(안)**: 자바 입문 28편: 스레드 안전 더 깊이 | volatile · HashMap · ConcurrentHashMap · merge #shorts

**다룬 내용** (예시: 22·23편의 "두 스레드 × 만 번", 맵의 키 `"민수"`)
1. `volatile`만으로는 경쟁 조건을 못 막는다 — `volatile int count`도 결과가 대부분 20000보다 적음. volatile은 "바뀐 값을 보게" 할 뿐 읽기·더하기·쓰기를 한 번에 해 주지 않음 → 카운터는 `AtomicInteger`·`synchronized`
2. `HashMap`도 깨진다 — 동시 `merge`로 값이 사라지거나 예외가 나기도 함
3. `ConcurrentHashMap`으로 한 줄만 바꾸면 20회 모두 20000 — `merge` 한 번의 호출은 원자적
4. 함정: `ConcurrentHashMap`이어도 `getOrDefault` 후 `put`은 다시 깨짐 → `merge`처럼 한 번에 처리

**제외한 내용과 이유**
- happens-before·메모리 모델 용어 — 입문 범위를 넘어 "바뀐 값을 보게"로 풂(25편 표현과 같게)
- `compute`·`computeIfAbsent`·`putIfAbsent` — `merge` 하나로 원리를 보여 주면 충분
- `Collections.synchronizedMap`·`Hashtable` — 23편 리스트와 같은 방식이라 중복
- `ConcurrentHashMap`의 null 금지·반복 중 수정, `LongAdder`, 성능 비교 — 이 예제와 무관

**검토에서 바로잡은 핵심**: HashMap 예제가 실제로 약 4.5% 확률로 `ConcurrentModificationException`을 던지는데 말하지 않았음 → "예외가 나기도" 추가(23편 표현과 맞춤). "20000보다 적다"를 "대부분"으로 완화, 정리 문구 "volatile만으로는".

**결론**: 23·25편에서 두 번 미룬 질문을 정리했고, "매번 ≤ 20000 / 20회 모두 20000" 검사가 구조적으로도 맞다는 검토를 받았습니다. 업로드해도 된다고 판단합니다.

**공식 문서**
- JLS 8.3.1.4(volatile), 17.4(메모리 모델) — https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.3.1.4 · jls-17.html
- HashMap · ConcurrentHashMap · Map.merge — https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html · …/java/util/concurrent/ConcurrentHashMap.html · …/java/util/Map.html
- Oracle Tutorials: Thread Interference · Atomic Access · Concurrent Collections — https://docs.oracle.com/javase/tutorial/essential/concurrency/interfere.html · atomic.html · collections.html

---

## 29편 · 스레드 기초 보충 (`java-thread-basics-shorts`)

![29편 썸네일](../output/java-thread-basics-shorts-thumb.png)

**제목(안)**: 자바 입문 29편: 스레드 기초 보충 | Runnable · extends Thread · 스레드 이름 · getState #shorts

**다룬 내용** (예시: 민수 85·서준 92)
1. 람다의 정체 `Runnable` — `run()` 하나뿐인 함수형 인터페이스, 람다식은 `run()`을 구현한 객체를 짧게 쓴 것(19편 연결)
2. `extends Thread` — `run()` 오버라이딩, 그래도 `start()`를 불러야 함. 클래스는 하나만 물려받을 수 있어 보통은 `Runnable`
3. 스레드 이름 — `new Thread`로 만들 때 안 정하면 `Thread-0`, `Thread-1`(22편·27편 연결), `new Thread(task, "민수")` → `getName()`
4. 상태 — `getState()` NEW → TERMINATED, 끝난 스레드에 다시 `start()` → `IllegalThreadStateException`(메모: 그 사이 상태 4가지)
5. 정리 장면에서 "스레드 편은 여기까지예요"로 시리즈 마무리

**제외한 내용과 이유**
- 우선순위(`setPriority`) — 운영체제가 힌트로만 써서 실행으로 보여 줄 결과가 없음
- RUNNABLE·BLOCKED·WAITING으로 바뀌는 순간의 실행 예제 — 타이밍에 따라 달라 고정 결과로 검증할 수 없어 메모로 이름만
- `setName()`, `Thread.currentThread()`(22편에서 다룸), `ThreadGroup`, `Thread.ofPlatform()` 빌더, 가상 스레드(24편), `Callable` 비교(24편)

**검토에서 바로잡은 핵심**: 설명란의 `->`(꺾쇠 금지 위반), "람다식 = run() 구현"이 대본에 빠짐, `Thread-0` 읽기를 22편과 같은 "스레드 영"으로 통일, 가상 스레드는 기본 이름이 없다는 점 반영.

**결론**: 22편부터 설명 없이 넘어간 기초를 채우고 시리즈를 닫습니다. 업로드해도 된다고 판단합니다.

**공식 문서**
- Runnable · Thread · Thread.State · IllegalThreadStateException — https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Runnable.html · …/Thread.html · …/Thread.State.html · …/IllegalThreadStateException.html
- JLS 9.8(함수형 인터페이스), 15.27(람다식) — https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.8 · jls-15.html#jls-15.27
- Oracle Tutorial: Defining and Starting a Thread — https://docs.oracle.com/javase/tutorial/essential/concurrency/runthread.html

---

## 검토하실 때 참고할 점

- **세 편 공통 결정**: 내용 결정을 맡겨 주셔서 앞선 기획 질문의 추천안 기준으로 정했습니다. 다시 만들 때 손대기 쉬운 지점은 27편의 "종료 코드" 개념(입문자에게 새 개념), 28편의 `merge` 설명 길이, 29편의 "스레드 편은 여기까지" 마무리 멘트입니다.
- **길이**: 세 편 모두 1분 40초~1분 48초로, 지난 편들(2분 안팎)보다 조금 짧습니다. 장면 4개 구성이라 대본이 짧아졌습니다.
- **공용 헬퍼 변경**: `tools/javashorts.py`에 `jmulti(err=)`·`eterm()` 추가(문서 `docs/java-helpers.md`). 기존 영상 결과물은 그대로입니다.
- **용어집 추가**: 종료 코드, 스레드 이름, 스레드 상태.
- **이번 작업 밖에서 발견한 것** (고치지 않음)
  - 22편 `.scratch/java-thread-shorts/youtube.md` 설명란에 꺾쇠(`<`·`>`)가 있습니다(이미 업로드된 편).
  - `jhang` 헬퍼가 `examples.txt`에 실제 관찰한 출력 순서를 기록해서, 26편을 다시 빌드하면 줄 순서만 바뀔 수 있습니다(되돌려 둠).
- **기록**: `not-covered.md` 제작 현황 표에 27~29편 행("제작 완료·검토 대기")과 항목 표시(**[27·28·29편 예정]**, 우선순위 **[29편 제외]**)를 넣었습니다.
