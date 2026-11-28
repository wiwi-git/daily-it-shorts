# 유튜브 업로드: 자바 입문 28편 스레드 안전 더 깊이

## 제목

```
자바 입문 28편: 스레드 안전 더 깊이 | volatile · HashMap · ConcurrentHashMap · merge #shorts
```

## 설명

```
자바 입문 스물여덟 번째, 스레드 안전 더 깊이! volatile만 붙이면 count++도 안전할까요? 그리고 여러 스레드가 함께 쓰는 맵은 어떻게 해야 할까요?

📌 오늘 배우는 것
1. volatile로는 못 막음: static volatile int count에 두 스레드가 만 번씩 count++ → 결과는 여전히 대부분 20000보다 적고 실행마다 다름. volatile은 다른 스레드가 바꾼 값을 보게 해 줄 뿐, 읽기·더하기·쓰기를 한 번에 해 주지는 않음 → 카운터는 AtomicInteger나 synchronized(22·23편)
2. HashMap도 깨짐: 두 스레드가 map.merge("민수", 1, Integer::sum)을 만 번씩 → 민수의 값이 20000보다 적음. HashMap은 스레드 안전하지 않음(값이 사라지거나 예외가 나기도 함)
3. ConcurrentHashMap: new HashMap을 new ConcurrentHashMap으로만 바꾸면 항상 20000. merge 한 번의 호출이 원자적으로 실행됨
   ⚠️ 함정: ConcurrentHashMap이어도 getOrDefault로 꺼내 1을 더하고 put으로 넣으면 다시 20000보다 적음. 꺼내기와 넣기 사이에 다른 스레드가 끼어들 수 있음 → merge처럼 한 번에 처리하는 메소드 쓰기

📖 용어 정리
· 경쟁 조건: 여러 스레드가 같은 값을 동시에 읽고 바꾸다가 실행 순서에 따라 결과가 달라지는(값이 사라지는) 문제
· 원자적 연산: 중간에 다른 스레드가 끼어들 수 없게 한 번에 끝나는 연산

✅ 영상 속 예제는 모두 실제로 컴파일·실행해서 확인한 결과예요 (OpenJDK 25). 20번씩 실행해 "매번 다르고 20000 이하"와 "20번 모두 20000"을 확인했어요

#자바 #java #자바입문 #스레드 #volatile #ConcurrentHashMap #멀티스레드 #shorts
```

## 썸네일

`output/java-concurrent-map-shorts-thumb.png` (1080×1920). 렌더링 명령은 [issues/05-thumbnail.md](issues/05-thumbnail.md).

## README 영상 목록 행 (업로드 후 URL을 넣어 추가)

```
| (업로드일) | 자바 입문: 스레드 안전 더 깊이 (volatile은 경쟁 조건을 못 막음 · HashMap · ConcurrentHashMap · merge · get 후 put 함정) | 1:43 | [java-concurrent-map-shorts](java-concurrent-map-shorts) | [YouTube](https://www.youtube.com/watch?v=) |
```
