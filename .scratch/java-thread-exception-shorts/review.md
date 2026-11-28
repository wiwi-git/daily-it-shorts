# 27편 독립 검토 기록 (2026-11-28)

새 에이전트가 스펙·티켓·구현·설명란을 공식 문서와 직접 실행(OpenJDK 25.0.4.1)으로 검토했다. 결과: 오류 1 · 오해 소지 4 · 불일치 4 · 제안 3. 모두 반영했다.

| # | 구분 | 내용 | 반영 |
|---|---|---|---|
| 1 | 오류 | GLOSSARY·스펙의 종료 코드 0 이유가 틀림("main과 다른 스레드가 정상으로 끝나면") → 실제는 `java` 런처가 `main` 메소드가 예외 없이 끝나면 0, 다른 스레드의 예외는 영향 없음 | GLOSSARY·스펙 문장 정정 (영상 화면·나레이션은 원래 "이 프로그램은"으로 한정돼 문제없었음) |
| 2 | 오해 소지 | `setUncaughtExceptionHandler`를 "한곳에서 받는"이라 설명 → 그 스레드 하나의 핸들러. 전체는 `setDefaultUncaughtExceptionHandler` | 나레이션·메모·설명란 "그 스레드에서 잡지 못한 예외를 받는"으로, 설명란에 default 버전 추가 |
| 3 | 오해 소지 | 정리 "스레드에서 난 예외는 그 스레드만 끝낸다"에 "잡지 않은"이 빠짐(STEP 3과 앞뒤가 안 맞음) | 정리·STEP 1 부제·나레이션에 "잡지 않은" 추가 |
| 4 | 오해 소지 | 도입 경고 "main의 try-catch로는 못 잡아요"에 범위 없음 | "스레드에서 난 예외는 main의 try-catch로 못 잡아요" |
| 5 | 오해 소지 | 정리 "풀에서는 get()이 ExecutionException으로"가 `execute()`까지 포함하는 것처럼 들림 | "풀에 submit하면 get()이 …" |
| 6 | 불일치 | 티켓 04 완료 조건에 `main 끝`이 남아 있음 | 티켓 정정 |
| 7 | 불일치 | 티켓 04의 import 라벨이 구현에 없음 | 높이 때문에 뺐다고 티켓에 기록 |
| 8 | 불일치 | 도입 `.big` 130px(규칙은 150px) | 150px로 되돌림(겹침 없음 확인) |
| 9 | 불일치 | 티켓 상태 미갱신 | 렌더링 후 resolved 처리 |
| 10 | 제안 | `LAST["err"]`가 이전 값으로 남을 수 있음 | `jmulti` 시작 때 비우고, `eterm`은 없으면 빌드 중단 |
| 11 | 제안 | `eterm`이 공백을 모두 무시하고 비교 | 줄 사이에 "공백 없음 또는 한 칸"만 허용하는 정확한 비교로 |
| 12 | 제안 | `runs <= 0`, `note=`와 함께 쓸 때 "종료 코드 0" 표기 누락 | `assert runs >= 1`, note에도 표기 |

확인된 주장(근거): 잡지 않은 예외는 그 스레드만 끝냄(JLS 11.3) · try-catch는 그 try를 실행하는 스레드의 예외만 받음(JLS 11.3, 14.20.1) · stderr 출력(ThreadGroup.uncaughtException) · 다른 스레드가 다 끝나면 JVM 종료(JLS 12.8) · `Thread-n` 자동 이름(Thread 생성자) · `Future.get`의 `ExecutionException`, `getCause()`(Future, ExecutionException API).

공식 문서
- https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html
- https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/ThreadGroup.html
- https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Runtime.html
- https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Future.html
- https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ExecutionException.html
- https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ExecutorService.html
- https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html
- https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html (12.8)
- https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html (14.20.1)
- https://github.com/openjdk/jdk/blob/jdk-25%2B36/src/java.base/share/native/libjli/java.c
