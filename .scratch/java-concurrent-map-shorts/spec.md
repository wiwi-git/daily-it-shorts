# 스펙: 자바 입문 스물여덟 번째 — 스레드 안전 더 깊이 (volatile · ConcurrentHashMap)

Status: resolved

## Problem Statement

23편에서 `AtomicInteger`·`Collections.synchronizedList`로, 25편에서 멈춤 신호에 `volatile`을 붙였다. 두 편에서 미룬 질문이 남아 있다.

- `volatile`을 붙이면 `count++`도 안전한가? (25편에서 "다른 스레드가 바꾼 값을 보게 해 준다"까지만 말함) → 아니다. 가시성만 주고 원자성은 주지 않는다
- 리스트는 23편에서 다뤘는데, 맵(`HashMap`)은? → 역시 스레드 안전하지 않다. `ConcurrentHashMap`을 쓴다(23편에서 뺀 주제)
- `ConcurrentHashMap`이면 무엇을 해도 안전한가? → 메소드 하나하나는 안전하지만, 꺼내고(`get`) 넣는(`put`) 두 동작 사이에는 끼어들 수 있다

기준 자료: [../java-thread-shorts/not-covered.md](../java-thread-shorts/not-covered.md)의 "`volatile`이 경쟁 조건을 못 막는다는 비교"(25편에서 뺌)와 "`ConcurrentHashMap`"(23편에서 뺌). 2026-11-28 사용자가 A·B·D 세 편 제작을 맡기며 내용 결정을 위임했다.

## Solution

시리즈 스물여덟 번째 영상을 기존 영상과 같은 디자인·제작 방식으로 만든다. 썸네일도 하나 만든다.

- 영상 규격: 1080×1920, 2분 30초 이하, 1.2배 템포
- 핵심 메시지: `volatile`은 **보이게** 할 뿐 **한 번에** 해 주지 않는다. 여러 스레드가 함께 쓰는 맵은 `ConcurrentHashMap`이고, 그래도 **꺼내고 넣기를 따로** 하면 경쟁 조건이 다시 생긴다 → `merge`처럼 한 번에 처리하는 메소드
- 예시: 22·23편과 같은 "두 스레드 × 만 번" 구조. STEP 1은 공유 변수 `count`, STEP 2~4는 맵의 키 `"민수"`(k1) 값을 1씩 올린다

| id | 장면 | 진행 표시 | 내용 |
|---|---|---|---|
| hook | 도입 | — | 150px "스레드 안전 <em>더 깊이</em>" + 23편·25편 되짚기 카드 두 장 |
| vol | 1. volatile로는 못 막아요 | 1 | `static volatile int count` + `inc()`(만 번 `count++`) → 결과 예시 `14106`. `.note` volatile = 보이게 · 한 번에 X. 카운터는 23편 `AtomicInteger`·`synchronized` |
| hm | 2. HashMap도 깨져요 | 2 | `HashMap` + `merge("민수", 1, Integer::sum)` 만 번씩 → `map.get("민수")` 예시 `11917` |
| chm | 3. ConcurrentHashMap | 3 | `new ConcurrentHashMap<>()`만 바꿈 → 20회 모두 `20000`. `.note` `merge` 한 번은 원자적으로 실행 |
| trap | 4. 꺼내고 넣기는 따로 | 4 | `ConcurrentHashMap`인데 `put("민수", getOrDefault("민수", 0) + 1)` → 예시 `10894`. `.warn` 사이에 끼어들 수 있음 → `merge` |
| outro | 정리 | — | 5줄 + 👍 구독 · 좋아요 |

## User Stories

1. 시청자로서, 23편·25편에서 배운 도구를 다시 보며 시작하고 싶다. 오늘 질문이 어디서 나왔는지 알 수 있기 때문이다.
2. 시청자로서, `volatile`만 붙인 카운터가 여전히 2만보다 적게 나오는 것을 보고 싶다. `volatile`을 만능으로 오해하지 않기 위해서다.
3. 시청자로서, `volatile`이 하는 일(다른 스레드가 바꾼 값을 보게)과 안 하는 일(읽기·더하기·쓰기를 한 번에)을 한 문장으로 듣고 싶다.
4. 시청자로서, 카운터라면 23편의 `AtomicInteger`·`synchronized`를 쓰면 된다는 안내를 듣고 싶다.
5. 시청자로서, `HashMap`도 여러 스레드가 함께 바꾸면 값이 사라지는 것을 보고 싶다. 23편 리스트와 같은 문제라는 것을 알 수 있기 때문이다.
6. 시청자로서, `merge`가 무엇을 하는지(값에 더하기, 없으면 넣기) 짧게 듣고 싶다.
7. 시청자로서, `new HashMap<>()`을 `new ConcurrentHashMap<>()`으로만 바꾸면 항상 2만이 나오는 것을 보고 싶다.
8. 시청자로서, `ConcurrentHashMap`이어도 `get` 후 `put`은 다시 깨지는 것을 보고 싶다. 가장 흔한 실수이기 때문이다.
9. 시청자로서, 그 이유(두 호출 사이에 다른 스레드가 끼어듦)와 해결(`merge`처럼 한 번에)을 듣고 싶다.
10. 시청자로서, 정리 장면과 단어 단위 자막, 모바일에서 읽히는 화면을 원한다.
11. 제작자로서, "실행할 때마다 다르고 2만보다 적다"는 예제는 20번 실행해 매번 2만 이하이고 한 번 이상 2만 미만인지 확인하길 원한다.
12. 제작자로서, "항상 2만"인 예제는 20번 모두 2만인지 확인하길 원한다.

## Implementation Decisions

- **새 영상 프로젝트**: `java-concurrent-map-shorts`. 27편 스크립트를 복사해 장면만 바꾼다. 공용 모듈은 바꾸지 않는다.
- **상단 바 브랜드**: `자바 <em>스레드 안전</em> 정리`. 진행 표시: vol 1 · hm 2 · chm 3 · trap 4.
- **용어**: 경쟁 조건, 원자적 연산, 스레드 안전(GLOSSARY 기존). "가시성"이라는 말은 쓰지 않고 "다른 스레드가 바꾼 값을 보게"로 푼다(25편과 같은 표현). 새 용어 등록 없음.
- **읽는 법**: 볼라타일, 해시맵, 컨커런트 해시맵, 머지, 인티저 점 섬(`Integer::sum`은 화면에만, 나레이션은 "더하기"로), 겟 오어 디폴트, 풋.
- **예제 구조** (23편과 같은 방식): 스레드 두 개(`Thread a = new Thread(Main::inc)` …)와 출력 줄은 보이지 않게 실행하고, 라벨 "main: 두 스레드가 만 번씩 · 22편과 같음"으로 알린다. 공유 변수·맵과 메소드는 `members`로 화면에 그린다. `J.IMPORTS = ["import java.util.*;", "import java.util.concurrent.*;"]`(STEP 2부터 라벨로 표시).
  - vol: `static volatile int count = 0;` / `static void inc() {` / `for (int i = 0; i < 10000; i++)` / `count++;` / `}`
  - hm·chm: `static Map<String, Integer> map =` / `new HashMap<>();`(chm은 `new ConcurrentHashMap<>();`) / `static void add() {` / `for …` / `map.merge("민수", 1,` / `Integer::sum);` / `}`
  - trap: chm의 `merge` 두 줄을 `map.put("민수",` / `map.getOrDefault(` / `"민수", 0) + 1);`로
- **장면별 기대 결과** (`jmulti` 20회)
  - vol·hm·trap: 매 실행 한 줄 정수 ≤ 20000, 20회 중 한 번 이상 < 20000. 화면 예시 고정(vol `14106`, hm `11917`, trap `10894`), 라벨 "실행 결과 예시 · 매번 다름"
  - chm: 20회 모두 `20000`, 라벨 "실행 결과 · 20회 모두"
- **사실 표현의 정확성**
  - `volatile`: "다른 스레드가 바꾼 값을 보게 해 줄 뿐, 읽기·더하기·쓰기를 한 번에 해 주지는 않는다"
  - `HashMap`: "스레드 안전하지 않다"(API 문서: 여러 스레드가 동시에 구조를 바꾸면 외부에서 동기화해야 함). 값이 사라지거나 한 스레드가 `ConcurrentModificationException`으로 끝나기도 하므로 "값이 사라지기도 하고 예외가 나기도 한다"로 말한다(23편 리스트 표현과 같게, 독립 검토 반영)
  - `ConcurrentHashMap.merge`: "한 번의 호출이 원자적으로 실행된다"(API 문서 "performed atomically")
  - `get`·`put`: "각각은 안전하지만 그 사이에 끼어들 수 있다"
- **썸네일**: "JAVA 입문 · 28편" → 큰 "스레드 안전<br/><em>더 깊이</em>" → "volatile로는 못 막아요" → 칩 `volatile · ConcurrentHashMap · merge`.

## Testing Decisions

- 빌드가 위 기대 결과를 대조하고 다르면 멈춘다.
- `tools/verify-video.sh java-concurrent-map-shorts`: check 오류 0건, 자막 공백 0초, snapshot(가장 빽빽한 trap), 렌더링 1080×1920·오디오.
- 독립 사실 검토: 새 에이전트가 JLS 17.4(메모리 모델, volatile), Java SE API(`HashMap`, `ConcurrentHashMap`의 `merge`·`getOrDefault`·`put`, `Map.merge`), Oracle Tutorials(Atomic Access, Concurrent Collections)를 근거로 스펙·티켓·구현을 검토한다.

## Out of Scope

- happens-before·메모리 모델 용어 — 입문 범위를 넘음, "보이게"로 풂
- `compute`·`computeIfAbsent`·`putIfAbsent` 등 다른 원자적 메소드 — `merge` 하나로 충분
- `Collections.synchronizedMap`, `Hashtable` — 23편 리스트와 같은 방식이라 중복, `ConcurrentHashMap`을 권장
- `ConcurrentHashMap`이 `null` 키·값을 허용하지 않는 점, 반복(iteration) 중 수정 — 이 예제와 무관
- `LongAdder`, 성능 비교

## Further Notes

- 기획 중 OpenJDK 25.0.4에서 20회씩 확인: volatile 카운터 14106~19028(모두 < 20000), HashMap merge 11667~12407(독립 검토 200회 중 9회는 한 스레드가 `ConcurrentModificationException`으로 끝나 정확히 10000), ConcurrentHashMap merge 20회 모두 20000, ConcurrentHashMap get→put 10484~11097.
- 유튜브 제목(안): "자바 입문 28편: 스레드 안전 더 깊이 | volatile · HashMap · ConcurrentHashMap · merge #shorts".
- 커밋·푸시는 사용자가 요청할 때만 한다.
