# 유튜브 업로드: 자바 입문 27편 스레드 안의 예외

## 제목

```
자바 입문 27편: 스레드 안의 예외 | Exception in thread · try-catch · Future · ExecutionException #shorts
```

## 설명

```
자바 입문 스물일곱 번째, 스레드 안의 예외! 다른 스레드에서 난 예외는 main의 try-catch로 잡을 수 없어요. 어디서, 어떻게 잡아야 하는지 알아봐요.

📌 오늘 배우는 것
1. 잡지 않은 예외는 그 스레드만 끝냄: 서준 스레드(checkScore(120))는 오류 메시지(Exception in thread "Thread-1" …)를 남기고 끝나지만, 민수 스레드와 main은 계속 실행. 이 프로그램은 종료 코드 0(성공)으로 끝남
2. main에서는 못 잡음: start()와 join()을 try-catch로 감싸도 "main이 잡음"은 출력되지 않음. try-catch는 자기 스레드에서 난 예외만 잡음
3. 스레드 안에서 잡기: 람다식 안에 try-catch를 넣고 e.getMessage()로 출력 → 오류 메시지 대신 "서준 점수 오류: 120"
4. 스레드 풀에서는 Future: submit한 작업에서 예외가 나면 get()이 ExecutionException으로 감싸서 던짐 → getCause()로 원래 예외(IllegalArgumentException)를 꺼냄

📖 용어 정리
· 종료 코드: 프로그램이 끝날 때 운영체제에 알리는 숫자. 0은 성공이에요
· ExecutionException: 풀에 맡긴 작업이 예외로 끝났을 때 get()이 던지는 예외. 원래 예외를 안에 담고 있어요

💡 그 스레드에서 잡지 못한 예외를 받으려면 setUncaughtExceptionHandler를 써요(모든 스레드에 한 번에 정하려면 Thread.setDefaultUncaughtExceptionHandler)
💡 Thread-1은 이름을 정하지 않은 스레드에 자동으로 붙는 이름이에요

✅ 영상 속 예제는 모두 실제로 컴파일·실행해서 확인한 결과예요 (OpenJDK 25). 20번씩 실행해 화면의 출력, 오류 메시지(stderr), 종료 코드 0을 확인했어요

#자바 #java #자바입문 #스레드 #예외처리 #멀티스레드 #ExecutorService #shorts
```

## 썸네일

`output/java-thread-exception-shorts-thumb.png` (1080×1920). 다시 만들기: [issues/05-thumbnail.md](issues/05-thumbnail.md)의 렌더링 명령.

## README 영상 목록 행 (업로드 후 URL을 넣어 추가)

```
| (업로드일) | 자바 입문: 스레드 안의 예외 (Exception in thread · 종료 코드 0 · main의 try-catch · 람다 안 try-catch · setUncaughtExceptionHandler · Future · ExecutionException · getCause) | 1:40 | [java-thread-exception-shorts](java-thread-exception-shorts) | [YouTube](https://www.youtube.com/watch?v=) |
```
