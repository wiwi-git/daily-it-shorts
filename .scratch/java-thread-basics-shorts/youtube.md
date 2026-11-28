# 유튜브 업로드: 자바 입문 29편 스레드 기초 보충

## 제목

```
자바 입문 29편: 스레드 기초 보충 | Runnable · extends Thread · 스레드 이름 · getState #shorts
```

## 설명

```
자바 입문 스물아홉 번째, 스레드 기초 보충! 22편부터 new Thread에 넘겨 온 람다식은 무엇일까요? Thread-0이라는 이름은 어디서 왔을까요? 끝난 스레드는 다시 시작할 수 있을까요? 스레드 편을 마무리하며 짚어 봐요.

📌 오늘 배우는 것
1. 람다의 정체 Runnable: 스레드에 넘기는 할 일의 타입은 Runnable. run() 하나뿐인 함수형 인터페이스라 람다식으로 짧게 씀(람다식 = run()을 구현한 객체) → Runnable task에 담아 new Thread(task)로 넘겨도 같음
2. Thread 물려받기: class Worker extends Thread에서 run()을 오버라이딩. 이때도 run()이 아니라 start()를 불러야 새 스레드에서 실행됨. 클래스는 하나만 물려받을 수 있어서 보통은 Runnable을 넘김(24편 스레드 풀에도 그대로 씀)
3. 스레드 이름: 이름을 정하지 않으면 Thread-0, Thread-1처럼 자동으로 붙음(22편 Thread-0, 27편 오류 메시지의 Thread-1). new Thread(task, "민수")로 정하면 getName()이 "민수"
4. 상태와 start 두 번: getState()가 만들기만 하면 NEW, start·join 뒤에는 TERMINATED. 끝난 스레드에 start()를 다시 부르면 IllegalThreadStateException

📖 용어 정리
· 함수형 인터페이스: 추상 메소드가 하나뿐인 인터페이스. 람다식으로 구현할 수 있어요
· 스레드 이름: 스레드마다 붙는 이름. new Thread로 만들 때 정하지 않으면 Thread-번호
· 스레드 상태: NEW · RUNNABLE · BLOCKED · WAITING · TIMED_WAITING · TERMINATED 여섯 가지

✅ 영상 속 예제는 모두 실제로 컴파일·실행해서 확인한 결과예요 (OpenJDK 25)

#자바 #java #자바입문 #스레드 #Runnable #멀티스레드 #shorts
```

## 썸네일

`output/java-thread-basics-shorts-thumb.png` (1080×1920). 렌더링 명령은 [issues/05-thumbnail.md](issues/05-thumbnail.md).

## README 영상 목록 행 (업로드 후 URL을 넣어 추가)

```
| (업로드일) | 자바 입문: 스레드 기초 보충 (Runnable · 함수형 인터페이스 · extends Thread · 스레드 이름 · Thread-0 · getState · NEW · TERMINATED · IllegalThreadStateException) | 1:48 | [java-thread-basics-shorts](java-thread-basics-shorts) | [YouTube](https://www.youtube.com/watch?v=) |
```
