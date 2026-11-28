# 29편 독립 검토 기록 (2026-11-28)

새 에이전트가 스펙·티켓·구현·설명란을 공식 문서와 직접 실행(OpenJDK 25.0.4.1)으로 검토했다. 결과: 오류 1 · 불일치 2(+진행 상태 1) · 오해 소지 1 · 제안 4. 모두 반영했다.

| # | 구분 | 내용 | 반영 |
|---|---|---|---|
| 1 | 오류 | 유튜브 설명에 `->`의 `>`(꺾쇠 금지 규칙 위반) | "22편부터 new Thread에 넘겨 온 람다식"으로 말로 풂 |
| 2 | 불일치 | 스펙의 "람다식 = `run()`을 구현한 객체" 설명이 대본·화면에 없음 | 나레이션 한 문장 + 메모 "람다식 = run() 구현 · 19편" |
| 3 | 불일치 | `Thread-0`을 22편은 "스레드 영"으로 읽었는데 29편은 "스레드 제로"(제로·일 혼용) | "스레드 영, 스레드 일"로 통일, 음성 재생성 |
| 4 | 오해 소지 | 가상 스레드는 기본 이름이 없는데 "이름을 정하지 않으면 자동으로 붙는다"가 모든 스레드처럼 들림 | 나레이션 "뉴 스레드로 만들 때", GLOSSARY·설명란 보완 |
| 5 | 제안 | 정리 "이름이 없으면 Thread-0"(자동 이름도 이름) | "이름을 안 정하면 Thread-0" |
| 6 | 제안 | RUNNABLE을 "실행 중"이라 부름(공식: 실행 가능, CPU 대기 포함) | 나레이션은 입문용 단순화로 두고 메모에 "RUNNABLE(실행 가능)" |
| 7 | 제안 | `Thread-0`부터 시작은 OpenJDK 구현 동작(API는 형식만 보장) | 스펙 문구 정정(나레이션은 "~처럼"으로 이미 완화) |
| 8 | 제안 | Runnable 권장 이유 하나 더(스레드 풀 같은 고수준 API에 그대로 씀) | 메모 "24편 스레드 풀에도 Runnable", 나레이션 "보통은 러너블을 넘겨요"로 줄임 |
| 9 | 진행 상태 | 검토 시점에 렌더링 전 | 반영 후 렌더링·검증 통과(1:48) |

확인된 주장(근거): Runnable은 `run()`이 functional method인 함수형 인터페이스(Runnable API, JLS 9.8) · 람다식 평가 결과는 함수형 인터페이스의 인스턴스(JLS 15.27) · 서브클래스가 `run()`을 오버라이드, `run()`은 직접 부르는 용도가 아님(Thread API) · `Thread(Runnable, String)` · 자동 이름 `"Thread-"+n` · 22편 `Thread-0`, 27편 `Thread-1` 연결이 실제 예제와 일치 · NEW/TERMINATED 시점(Thread.State) · 상태 상수 정확히 6개 · "A thread can be started at most once … can not be restarted"(Thread.start) · `IllegalThreadStateException`은 unchecked.

공식 문서
- https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Runnable.html
- https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html
- https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.State.html
- https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/IllegalThreadStateException.html
- https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.8
- https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27
- https://docs.oracle.com/javase/tutorial/essential/concurrency/runthread.html
