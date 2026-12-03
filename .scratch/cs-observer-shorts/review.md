# 내용 검토: cs-observer-shorts (옵저버 패턴)

검토일: 2026-12-03 · 대상: `script.json`, `build.py`(화면·EXEC), `examples.txt`, `.scratch/cs-observer-shorts/youtube.md`, `GLOSSARY.md`(옵저버 관련 항목)
실행 확인 환경: Node.js v24.11.1, OpenJDK 25.0.4.1 (scratchpad 폴더에서 `examples.txt`의 실행 예제 7개를 다시 실행)

## 요약

| 심각도 | 건수 |
|---|---|
| 수정 필요 | 2 |
| 선택 개선(근거 있음) | 4 |
| 의견(근거 없음) | 2 |

- 정의(GoF Intent)·분류·출간 정보·Also Known As·Node `emit`/`maxListeners`/`off` 설명·Java `Observable` 권장 중단 이유와 대안은 모두 1차 출처와 맞다.
- 화면 코드와 `examples.txt`는 일치하고, 다시 실행한 7개 결과 모두 기대 출력과 같다. 나레이션의 "열한 번 열면 열한 개, 그리고 경고", "끝이 맨 마지막에", "리스너는 0개"도 실제 출력과 맞다.
- 고칠 곳은 두 군데다: 비교 표의 "메시지 큐"(발행-구독의 예로 들기엔 보통 대비되는 모델), 자바 장면의 "원래 옵저버블 클래스가 있었지만"(지금도 JDK에 있다).

---

## 수정 필요

### 1. 비교 표 "발행-구독 예"에 "메시지 큐"

- **위치**: `compare` 장면 표 마지막 줄 `("예", "EventEmitter<br/>addEventListener", "Redis Pub/Sub<br/>메시지 큐")` (`build.py` 259행)
- **현재 내용**: 발행-구독의 예 = "Redis Pub/Sub · 메시지 큐"
- **문제**: 메시지 큐(점대점, 한 메시지를 한 소비자가 꺼내 처리)는 발행-구독과 **대비되는** 모델로 흔히 설명된다. 같은 칸에 나란히 두면 "메시지 큐 = 발행-구독"으로 읽힌다. 큐와 토픽을 모두 지원하는 제품(JMS, Kafka 등)이 있을 뿐, "메시지 큐" 자체를 발행-구독의 예로 드는 것은 부정확하다.
- **근거**:
  - Wikipedia Publish–subscribe pattern — https://en.wikipedia.org/wiki/Publish%E2%80%93subscribe_pattern : "The publish–subscribe model is commonly contrasted with message queue-based and point-to-point messaging models"
  - AWS What is Pub/Sub Messaging — https://aws.amazon.com/what-is/pub-sub-messaging/ ("What is the difference between message queues and pub/sub messaging?"): "Messages are stored in the queue until they are processed and deleted." / "In contrast, the publish-subscribe (pub/sub) pattern allows for more flexibility."
- **수정 제안**: "메시지 큐" → "MQTT 브로커" 또는 "Kafka 토픽"(둘 다 토픽 기반 발행-구독). 나레이션은 "레디스 펍섭"만 말하므로 대본 수정은 필요 없다.

### 2. "자바에는 원래 옵저버블 클래스가 **있었지만**"

- **위치**: `java` 나레이션 첫 문장
- **현재 내용**: "자바에는 원래 옵저버블 클래스가 있었지만, 자바 9부터 권장 중단됐어요."
- **문제**: "있었지만"은 지금은 없어진 것(삭제)으로 들린다. 실제로는 `forRemoval=false`로 권장 중단만 되었고 JDK 25에도 그대로 있으며 컴파일·실행된다. 화면의 "권장 중단"과도 어긋나는 뉘앙스다.
- **근거**: 실행 결과 (OpenJDK 25.0.4.1, `javac -Xlint:deprecation` 후 `java`)
  ```
  T.java:2: warning: [deprecation] Observable in java.util has been deprecated
  @java.lang.Deprecated(forRemoval=false, since="9")
  ```
  Java SE 21 API — https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Observable.html : "@Deprecated(since="9") public class Observable" (forRemoval 표기 없음)
- **수정 제안**: "자바에도 옵저버블 클래스가 있지만, 자바 9부터 권장 중단됐어요." (화면 수정 없음)

---

## 선택 개선(근거 있음)

### 3. 권장 중단 대상은 `Observer` 인터페이스도 함께

- **위치**: `java` 장면(화면 `java.util.Observable`만), 설명란 5번
- **내용**: 공식 문서는 클래스와 인터페이스를 함께 권장 중단했다고 적는다. 영상의 직접 만든 `interface Observer`가 `import java.util.*` 아래에서 `java.util.Observer`와 같은 이름이라, "그럼 이 Observer도 권장 중단인가?" 하는 혼동이 생길 수 있다(직접 선언한 타입이 우선해 컴파일은 된다 — 빌드 실행 결과 정상).
- **근거**: Observable 문서 — "This class and the `Observer` interface have been deprecated." / 실행 결과 `java.util.Observer`: `@java.lang.Deprecated(forRemoval=false, since="9")`
- **제안**: 화면 desc를 `java.util.Observable · Observer`로, 또는 lab 아래 작은 글씨 "(java.util.Observer 인터페이스도 함께)". 나레이션은 그대로 둬도 된다.

### 4. "알림 순서가 정해져 있지 않음" → "명시돼 있지 않음"

- **위치**: `java` 장면 이유 2번, 나레이션 "알림 순서가 정해져 있지 않고"
- **내용**: 원문은 "unspecified"로, 명세가 순서를 보장하지 않는다는 뜻이지 실행마다 순서가 무작위라는 뜻이 아니다. 지금 표현도 틀리지는 않지만 "명세에 정해져 있지 않음"이 더 정확하다.
- **근거**: Observable 문서 — "the order of notifications delivered by `Observable` is unspecified"
- **제안**: 화면 "알림 순서가 명시돼 있지 않음"(TTS 재생성이 부담이면 화면만).

### 5. `off`는 한 번에 하나만 뺀다 — 누수 장면 보충

- **위치**: `leak` 장면, 나레이션 "닫을 때 오프로 빼면 리스너는 0개예요"
- **내용**: 예제는 열 때마다 닫는 짝을 맞춰서 0이 된다(정확). 다만 같은 함수를 11번 `on`한 뒤 `off`를 한 번만 하면 10개가 남는다. 누수 예제가 같은 참조(`onUpload`)를 반복 등록하는 구조라, "열고 닫기를 짝지어야 한다"는 점이 드러나면 더 좋다.
- **근거**: Node.js events — https://nodejs.org/api/events.html#emitterremovelistenereventname-listener : "`removeListener()` will remove, at most, one instance of a listener from the listener array." / 직접 실행: `on` 2번 + `off` 1번 → `after one off 1`
- **제안**: 화면 ok 카드 제목을 "닫을 때마다 off"로(나레이션 수정 불필요).

### 6. 발행-구독 "토픽" 용어 — Redis는 "채널"

- **위치**: `compare` 표 "토픽으로만 연결", 나레이션 "브로커가 토픽별로"
- **내용**: 일반 개념 설명으로는 맞다. 다만 바로 옆 예인 Redis Pub/Sub는 "channel"이라 부른다. 혼동 여지는 작다.
- **근거**: Redis 문서 — https://redis.io/docs/latest/develop/pubsub/ : "published messages are categorized into channels, without knowledge of what (if any) subscribers there may be" / Wikipedia: "Messages are published to named topics or channels."
- **제안**: 그대로 두거나 표 small을 "토픽(채널)으로만 연결"로.

---

## 의견(근거 없음)

- **Java 카드 "Channel은 JS와 같음"**: JS `unsubscribe`는 `filter`로 같은 객체를 모두 빼고, Java `list.remove(o)`는 첫 번째 하나만 뺀다. 이 영상 흐름(중복 등록 없음)에서는 결과가 같으므로 문제는 아니다. 또 Java 쪽은 람다를 바로 넘겨서 해제할 참조가 없다 — 해제까지 보여 줄 계획이 없다면 그대로 둬도 된다. (ArrayList 문서는 이번에 확인하지 않음)
- **"중간에 브로커가 있느냐"라는 기준**: GoF Observer의 Implementation에는 서브젝트와 옵저버 사이에 ChangeManager(Mediator)를 두는 변형도 나온다(pat5g.htm Related Patterns: "the ChangeManager acts as mediator between subjects and observers"). 화면 하단 각주("요즘은 브로커가 있는 방식을 따로 부르는 경우가 많다")가 이미 완화하고 있어서 수정까지는 필요 없다고 본다.

---

## 확인 완료 목록

| 주장 (위치) | 결과 | 출처 |
|---|---|---|
| 정의 "한 객체의 상태가 바뀌면 의존 객체들에게 자동으로 알려 갱신, 일대다 의존" (hook, 설명란 0) | 맞음 | GoF pat5g Intent: "Define a one-to-many dependency between objects so that when one object changes state, all its dependents are notified and updated automatically." |
| 행위 패턴, 전략과 같은 분류 (hook 표) | 맞음 | GoF 목차 Behavioral Patterns(pat5a~pat5k)에 Observer(pat5g)·Strategy(pat5i) |
| 1994년, 4명(GoF), 23개 패턴 (hook) | 맞음 | Wikipedia Design Patterns: "originally published on 21 October 1994, with a 1995 copyright", 4저자, "23 classic software design patterns" |
| GoF가 Publish-Subscribe를 다른 이름으로 적음 (compare 각주) | 맞음 | GoF pat5g Also Known As: "Dependents, Publish-Subscribe" |
| 요즘은 브로커 방식을 따로 부름 (compare 각주) | 맞음 | Wikipedia Pub/Sub History: "now typically distinguished from the observer pattern … early usage … used the terms interchangeably" |
| 옵저버를 넣고 빼도 서브젝트는 그대로 (add) | 맞음 | GoF Consequences: "It lets you add observers without modifying the subject or other observers." |
| "서브젝트는 옵저버 목록만 쥐고" (impl) | 맞음 | GoF Consequences: "All a subject knows is that it has a list of observers" |
| 메서드 하나인 인터페이스 → 람다 (impl) | 맞음 | JLS 21 §9.8: functional interface "has just one abstract method"; 람다로 인스턴스 생성 가능 |
| `emit`은 등록 순서대로 동기 호출, "끝"이 마지막 (emitter) | 맞음 | Node events `emit`: "Synchronously calls each of the listeners … in the order they were registered" + 실행 결과 `앱 알림 / 메일 / 끝` |
| 같은 함수를 `on` 반복 → 중복 등록돼 11개 (leak) | 맞음 | Node `on`: "No checks are made to see if the listener has already been added." + 실행 결과 `11` |
| 기본 10개, 넘어도 막지 않고 경고, 메모리 누수 가능성 (leak, 설명란 4) | 맞음 | Node `defaultMaxListeners`: "By default, a maximum of 10 listeners…", "This is not a hard limit … 'possible EventEmitter memory leak'" + 실행 결과 `MaxListenersExceededWarning: Possible EventEmitter memory leak detected. 11 upload listeners added…` |
| `off`로 빼면 0개 (leak) | 맞음 | Node `off`: "Alias for emitter.removeListener()" + 실행 결과 `0` |
| Observable Java 9부터 권장 중단, 이유 3가지, 대안 3가지 (java, 설명란 5) | 맞음(문구 충실) | Java SE 21 Observable: "quite limited", "order of notifications … unspecified", "not in one-for-one correspondence"; java.beans / java.util.concurrent / Flow API |
| 발행-구독: 브로커가 토픽으로 연결, 서로 모름 (compare) | 맞음 | AWS: "Publishers send messages through an intermediary message broker"; Redis: 발행자·구독자 모두 "without knowledge of" 상대 |
| Redis Pub/Sub = 발행-구독 (compare) | 맞음 | Redis 문서: SUBSCRIBE/PUBLISH "implement the Publish/Subscribe messaging paradigm" |
| `addEventListener`를 옵저버 쪽 예로 (compare) | 타당 | MDN: 대상(EventTarget)에 함수를 등록해 "called whenever the specified event is delivered to the target" — 대상이 리스너를 직접 쥐고 부르는 구조, 브로커 없음 |
| 설명란 실행 환경 "Node.js v24.11.1 · OpenJDK 25" | 맞음 | `node -v` → v24.11.1, `java -version` → openjdk 25.0.4.1 |
| 예제 7개 출력 | 모두 일치 | scratchpad 재실행 |
| GLOSSARY 용어(서브젝트·옵저버·리스너·발행 구독·펍섭·개방 폐쇄 원칙) | 일치 | 나레이션·화면에 Avoid 용어(관찰자, 주체, 발행자 등) 없음 |

## 확인한 출처

- GoF Observer (책 HTML판) — https://people.csail.mit.edu/addy/pattern/pat5g.htm (Intent · Also Known As · Consequences · Implementation · Related Patterns)
- GoF Behavioral Patterns 도입 — https://people.csail.mit.edu/addy/pattern/chap5-0.htm
- Wikipedia Design Patterns — https://en.wikipedia.org/wiki/Design_Patterns
- Node.js events (v26 문서, v24에서 실행 확인) — https://nodejs.org/api/events.html (`emit`, `on`, `removeListener`, `off`, `defaultMaxListeners`, `setMaxListeners`)
- Java SE 21 `java.util.Observable` — https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Observable.html
- JLS SE 21 §9.8 Functional Interfaces — https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html
- Redis Pub/Sub — https://redis.io/docs/latest/develop/pubsub/
- Wikipedia Publish–subscribe pattern — https://en.wikipedia.org/wiki/Publish%E2%80%93subscribe_pattern
- AWS What is Pub/Sub Messaging — https://aws.amazon.com/what-is/pub-sub-messaging/
- MDN `EventTarget.addEventListener()` — https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener

## 반영 결과 (2026-12-03, 제작 측)

| 항목 | 판단 | 반영 |
|---|---|---|
| 수정 1: 비교 표 "메시지 큐" | 타당 (메시지 큐는 발행-구독과 대비되는 모델로 설명됨) | "Kafka 토픽"으로 교체. Kafka 공식 소개(https://kafka.apache.org/intro): "Topics in Kafka are always multi-producer and multi-subscriber" |
| 수정 2: "옵저버블 클래스가 있었지만" | 타당 (JDK 25에도 존재, forRemoval=false) | 나레이션 "자바에도 옵저버블 클래스가 있지만, 자바 9부터 권장 중단됐어요." 설명란에 "삭제는 아님" 추가 |
| 선택 1: Observer 인터페이스도 권장 중단 | 타당 (원문 "This class and the Observer interface have been deprecated") | java 장면 부제 "java.util.Observable · Observer도 함께", 설명란 보강 |
| 선택 2: unspecified 번역 | 타당 | 화면·나레이션 "알림 순서가 명시돼 있지 않음" |
| 선택 3: off는 하나씩 | 타당 | leak 카드 제목 "닫을 때마다 off" |
| 선택 4: Redis는 "채널" | 타당 | 표 "토픽·채널로만 연결" |

반영 뒤 음성 재생성 → 빌드(예제 7개 재대조 통과) → `tools/verify-video.sh` 통과(check 오류 0, 자막 공백 0초, 1080×1920·오디오, 2:28).
