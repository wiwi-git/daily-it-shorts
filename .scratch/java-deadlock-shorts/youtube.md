# 유튜브 업로드: 자바 입문 26편 데드락

## 제목

```
자바 입문 26편: 데드락 | synchronized · 잠금 순서 · ReentrantLock · tryLock #shorts
```

## 설명

```
자바 입문 스물여섯 번째, 데드락! 잠금 객체가 두 개가 되면, 프로그램이 오류도 없이 영원히 멈출 수 있어요. 직접 만들어 보고, 왜 멈추는지, 어떻게 막는지 알아봐요.

📌 오늘 배우는 것
1. 데드락 만들기: work 메소드가 synchronized 블록 두 겹으로 잠금 객체 두 개를 차례로 잡음 → 민수는 A 다음 B, 서준은 B 다음 A 순서로 넘기면 거의 매번 "첫 번째 잡음"까지만 출력하고 멈춤
2. 왜 멈출까: 민수는 A를 잡은 채 B를, 서준은 B를 잡은 채 A를 기다림 → 서로 상대가 잡은 잠금 객체를 기다리며 둘 다 멈추는 것이 데드락(교착 상태). 자바가 알아서 풀어 주지 않음
3. 같은 순서로 잡기: 서준도 A 다음 B로 바꾸면, 먼저 A를 잡은 쪽이 B까지 잡고 끝내고 다른 쪽은 A부터 기다림 → 항상 끝남
4. ReentrantLock + tryLock(): lock()으로 잡고 unlock()으로 직접 푸는 잠금 객체. tryLock()은 바로 잡을 수 없으면 기다리지 않고 false → "포기"를 출력. 잠금 객체는 모두 finally에서 풂. 반대 순서 그대로여도 프로그램이 끝남

📖 용어 정리
· 잠금 객체: 한 번에 한 스레드만 들어가게 하는 기준이 되는 객체. synchronized ( ) 괄호 안의 객체도, ReentrantLock 객체도 잠금 객체예요
· 데드락(교착 상태): 두 스레드가 서로 상대가 잡고 있는 잠금 객체를 기다리느라 둘 다 영원히 멈추는 것
· tryLock(): 바로 잡을 수 있으면 잡고 true, 아니면 기다리지 않고 false를 돌려줘요

💡 rest()는 Thread.sleep(100)으로 0.1초 쉬는 메소드예요. 데드락이 잘 보이도록 넣었어요(인터럽트 상태는 25편처럼 되살려요)
💡 tryLock(1, TimeUnit.SECONDS)처럼 기다릴 시간을 정하는 버전도 있어요(InterruptedException 처리 필요). 실제로는 포기한 뒤 스레드마다 조금씩 다른 시간을 기다렸다가 다시 시도해요. 똑같은 간격으로 다시 시도하면 계속 함께 포기하는 라이브락이 생길 수 있어요

✅ 영상 속 예제는 모두 실제로 컴파일·실행해서 확인한 결과예요 (OpenJDK 25). 멈춘다고 한 예제는 3초 동안 실행해 끝나지 않는 것을, 해결한 예제는 20번씩 실행해 매번 끝나는 것을 확인했어요

#자바 #java #자바입문 #스레드 #데드락 #교착상태 #멀티스레드 #ReentrantLock #shorts
```

## 썸네일

`output/java-deadlock-shorts-thumb.png` (1080×1920). 다시 만들기: [issues/05-thumbnail.md](issues/05-thumbnail.md)의 렌더링 명령.

## README 영상 목록 행 (업로드 후 URL을 넣어 추가)

```
| 2026-11-28 | 자바 입문: 데드락 (데드락 · 교착 상태 · 잠금 객체 두 개 · 잠금 순서 · ReentrantLock · tryLock · finally unlock) | 2:07 | [java-deadlock-shorts](java-deadlock-shorts) | [YouTube](https://www.youtube.com/watch?v=S5TONXc9EAE) |
```
