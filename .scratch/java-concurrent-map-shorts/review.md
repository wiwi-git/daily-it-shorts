# 28편 독립 검토 기록 (2026-11-28)

새 에이전트가 스펙·티켓·구현·설명란을 공식 문서와 직접 실행(OpenJDK 25.0.4.1, 예제마다 30회, HashMap은 200회 추가)으로 검토했다. 결과: 오해 소지 1 · 제안 3. 모두 반영했다.

| # | 구분 | 내용 | 반영 |
|---|---|---|---|
| 1 | 오해 소지 | HashMap 예제가 200회 중 9회(약 4.5%) 한 스레드가 `ConcurrentModificationException`으로 끝나는데(출력 정확히 10000) 영상은 "값이 사라지기도"만 말함. 23편 리스트는 "예외가 나기도"까지 말했음 | 나레이션·경고·설명란·스펙에 "예외가 나기도" 추가 |
| 2 | 제안 | vol "결과는 여전히 이만보다 적다"가 단정적(검사 조건은 "매번 ≤ 20000, 한 번 이상 < 20000") | "대부분 20000보다 적다" |
| 3 | 제안 | `synchronized`를 23편 출처로만 표기(메소드는 22편) | 메모 "22·23편", 나레이션에서 편 번호 뺌 |
| 4 | 제안 | 정리 "볼라타일은 경쟁 조건을 막지 못해요"가 volatile의 쓸모까지 부정하는 것처럼 읽힘 | "볼라타일만으로는 …" |

확인된 주장(근거): volatile은 모든 스레드가 일관된 값을 보게 함(JLS 8.3.1.4, 17.4.5) · `c++`는 세 단계로 나뉨(Tutorial Thread Interference) · volatile은 읽기·쓰기 하나하나만 원자적(Tutorial Atomic Access) · HashMap은 동기화되지 않음(HashMap API) · `ConcurrentHashMap.merge`는 "The entire method invocation is performed atomically"(CHM API) · get은 보통 막지 않아 갱신과 겹칠 수 있음(CHM 클래스 문서) · ConcurrentHashMap은 HashMap의 동시성 버전(Tutorial Concurrent Collections) · 검사 조건 "매번 ≤ 20000"은 구조적으로 맞고, chm "20회 모두 20000"도 merge 원자성 + join 순서 보장으로 맞음.

공식 문서
- https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.3.1.4
- https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html (17.4.4, 17.4.5)
- https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html
- https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html
- https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.html (merge)
- https://docs.oracle.com/javase/tutorial/essential/concurrency/interfere.html
- https://docs.oracle.com/javase/tutorial/essential/concurrency/atomic.html
- https://docs.oracle.com/javase/tutorial/essential/concurrency/collections.html
