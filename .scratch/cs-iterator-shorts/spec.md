# 스펙: CS — 이터레이터 패턴 (자바스크립트)

Status: resolved

## Problem Statement

시청자는 `for...of`나 자바의 향상된 for문을 매일 쓰지만, 그 뒤에 있는 이터레이터 패턴이 무엇이고 왜 필요한지 모른다.

- 데이터가 어떻게 저장되어 있는지(배열인지, 노드가 다음 노드를 가리키는 연결 리스트인지)를 쓰는 쪽이 알아야 반복할 수 있다고 생각한다. 그래서 저장 방식이 바뀌면 반복하는 코드를 모두 고쳐야 한다
- GoF 정의의 핵심인 "집합 객체의 내부 표현을 드러내지 않고 원소에 차례대로 접근한다"가 코드에서 어떤 모양인지(이터레이터 · 구체 이터레이터 · 집합 객체 · 구체 집합 객체 · 클라이언트) 모른다
- 자바스크립트의 반복 프로토콜(`[Symbol.iterator]`, `next()` → `{ value, done }`)이 이 패턴을 언어에 넣은 것이고, 그래서 `for...of`와 전개(`...`)가 내가 만든 객체에도 동작한다는 것을 모른다
- 제너레이터(`function*` / `yield`)가 이터레이터를 몇 줄로 만드는 도구라는 것을 모른다
- 이터레이터가 원소를 필요할 때 하나씩 만들기 때문에 끝없는 수열도 다룰 수 있다는 것(지연 평가)을 모른다
- `forEach`(내부 반복자)와 `next()`(외부 반복자)가 "반복을 누가 제어하느냐"에서 다르다는 것을 모른다
- 자바의 향상된 for문이 `Iterable`/`Iterator`로 동작하고, 반복 중에 리스트를 직접 고치면 `ConcurrentModificationException`이 난다는 함정을 모른다

이것을 실제로 실행한 결과와 공식 문서 근거로, 3분 이하 세로 쇼츠 한 편에 정확히 보여 줄 영상이 필요하다. CS 시리즈 영상이며 편 번호는 매기지 않는다. **CS 편은 기본적으로 한 편 한 편이 독립된 강의**다. 이전 편을 전제하거나 다음 편을 예고하지 않는다.

## Solution

"CS: 이터레이터 패턴"을 기존 영상과 같은 디자인·제작 방식으로 만든다. 언어는 **자바스크립트**이며, `tools/nodeshorts.py`로 Node.js에서 실제로 실행한다. 자바는 실행하지 않는 표시용 코드 한 장면만 둔다.

- 영상 규격: 1080×1920, 3분 이하(목표 2:30 안팎), 1.2배 템포(TTS `ko-KR-SunHiNeural`, rate `+34%`)
- 예시는 영상 전체를 **연결 리스트로 저장한 플레이리스트**로 통일한다
  - 구체 집합 객체: `Playlist`. 노래를 배열이 아니라 노드(`{ title, next }`)가 다음 노드를 가리키는 연결 리스트로 저장하고, 맨 앞 노드를 `head`에 둔다
  - 노래 세 곡(지어낸 제목): `봄비`(k1) · `여름밤`(k2) · `가을길`(k3). 모든 장면에서 같은 순서·같은 색
- 장면 10개, 진행 표시 5칸

| id | 장면 | 진행 칸 | 내용 |
|---|---|---|---|
| hook | 도입 | — | pill `CS · 디자인 패턴`, 150px 제목 `이터레이터 <em>패턴</em>`. GoF 정의(우리말 풀이): 집합 객체의 내부 표현을 드러내지 않고, 그 원소들에 차례대로 접근하는 방법을 제공한다. 분류: 행위 패턴 칩 11개(책임 연쇄 · 커맨드 · 인터프리터 · **이터레이터** · 중재자 · 메멘토 · 옵저버 · 상태 · 전략 · 템플릿 메서드 · 비지터, 이터레이터만 주황). 출처 `GoF, 『Design Patterns』(1994)` |
| problem | 1. 문제 | 1 | `Playlist`(연결 리스트)를 보여 주고, 클라이언트가 `list.head`에서 시작해 `node.next`를 따라가는 while 루프로 세 곡을 출력한다. `.warn`: 저장 방식을 배열로 바꾸면 `head`·`next`가 없어져 쓰는 쪽 코드를 모두 고쳐야 한다 |
| roles | 2. 구조 | 2 | 역할 다섯 개를 그림으로 보여 준다: 클라이언트 → 집합 객체(`createIterator()`) → 이터레이터(`hasNext()`·`next()`). 구체 집합 객체 `Playlist`, 구체 이터레이터 `PlaylistIterator`를 각 칸에 적는다. 처음 한 번 "이터레이터(반복자)", "집합 객체(Aggregate)"로 풀어 쓴다. 핵심: 클라이언트는 이터레이터만 알고 저장 방식은 모른다 |
| impl | 2. 직접 구현 | 2 | `PlaylistIterator`가 지금 노드를 기억하고 `hasNext()`·`next()`를 제공한다. 클라이언트는 `list.createIterator()`로 받은 이터레이터로 while 루프를 돈다. `.note`: 저장 방식이 바뀌면 이터레이터만 고치고, 클라이언트 루프는 그대로 |
| protocol | 3. JS 프로토콜 | 3 | `Playlist`에 `[Symbol.iterator]()`를 넣는다. `next()`가 `{ value, done }`을 돌려준다. 그러면 `for...of`와 `[...list]`가 바로 동작한다. 처음 한 번 이터러블(`[Symbol.iterator]`가 있는 객체)과 이터레이터(`next()`가 있는 객체)를 구분해 보여 준다. `.note`: 자바스크립트의 반복 프로토콜은 이터레이터 패턴을 언어에 넣은 것 |
| generator | 3. 제너레이터 | 3 | 같은 `[Symbol.iterator]`를 `*`와 `yield`로 다시 쓴다. `next()`·`{ value, done }`을 직접 만들지 않아도 같은 결과가 나온다 |
| lazy | 4. 지연 평가 | 4 | `repeat(list)` 제너레이터가 플레이리스트를 끝없이 반복 재생한다(`while (true)` + `yield*`). `for...of`에서 5곡이 되면 `break`. `.warn`: 무한 이터레이터에 `[...repeat(list)]`를 쓰면 끝나지 않는다. 핵심: 이터레이터는 원소를 필요할 때 하나씩 만든다 |
| inout | 4. 내부·외부 반복자 | 4 | `.vs` 카드 두 장. 내부 반복자 `list.forEach(...)`: 반복을 집합 객체가 제어해서 중간에 멈출 수 없다(`break` 불가) → 세 곡 모두 출력. 외부 반복자 `next()`: 클라이언트가 제어해서 두 번째 곡에서 멈춘다 → 두 곡만 출력 |
| java | 5. 자바 | 5 | 자바의 `Iterator`(`hasNext()`·`next()`)와 `Iterable`. 향상된 for문(`for (String s : list)`)은 이터레이터를 쓴다. JS의 `for...of`와 같은 원리. `.warn`: 향상된 for문으로 돌면서 `list.remove()`를 부르면 기본적으로 `ConcurrentModificationException`. `.note` 한 줄: 반복 중에 지우려면 `it.remove()` |
| outro | 정리 | — | 목록 전체를 먼저 보여 주고 나레이션에 맞춰 줄을 강조한다. 마지막에 👍 구독 · 좋아요 |

## User Stories

1. 시청자로서, 첫 화면에서 "CS · 디자인 패턴 / 이터레이터 패턴"이라는 주제를 바로 알고 싶다. 무엇을 배우는 영상인지 알 수 있기 때문이다.
2. 시청자로서, 이터레이터 패턴의 GoF 정의를 우리말 한 줄로 듣고 싶다. 근거 있는 정의로 시작할 수 있기 때문이다.
3. 시청자로서, 이터레이터가 행위 패턴에 속하고 행위 패턴이 무엇인지 한 줄로 듣고 싶다. 패턴의 위치를 알 수 있기 때문이다.
4. 시청자로서, 행위 패턴 열한 개가 칩으로 나열되고 그중 이터레이터가 강조되는 화면을 보고 싶다. 다른 행위 패턴의 이름도 함께 알 수 있기 때문이다.
5. 시청자로서, 이전 영상을 보지 않고도 이 영상만으로 모든 내용을 이해하고 싶다. 쇼츠는 어떤 편부터 볼지 모르기 때문이다.
6. 시청자로서, 노래가 연결 리스트로 저장된 플레이리스트를 보고 싶다. 배열이 아닌 저장 방식도 있다는 것을 알 수 있기 때문이다.
7. 시청자로서, 이터레이터 없이 `head`와 `next`를 직접 따라가는 반복 코드를 보고 싶다. 패턴이 왜 필요한지 문제부터 이해할 수 있기 때문이다.
8. 시청자로서, 그 코드가 실제로 세 곡을 차례대로 출력하는 것을 보고 싶다. 코드가 동작한다는 것을 믿을 수 있기 때문이다.
9. 시청자로서, 저장 방식을 바꾸면 쓰는 쪽 코드를 모두 고쳐야 한다는 경고를 보고 싶다. 다음 장면의 해결이 무엇을 푸는지 알 수 있기 때문이다.
10. 시청자로서, 이터레이터 · 구체 이터레이터 · 집합 객체 · 구체 집합 객체 · 클라이언트 다섯 역할을 그림으로 보고 싶다. GoF 자료의 용어를 이해할 수 있기 때문이다.
11. 시청자로서, "이터레이터(반복자)", "집합 객체(Aggregate)"처럼 용어를 쉬운 풀이와 함께 처음 듣고 싶다. 영어 용어에 막히지 않기 때문이다.
12. 시청자로서, 클라이언트가 이터레이터만 알고 저장 방식은 모른다는 핵심을 듣고 싶다. "내부 표현을 드러내지 않는다"는 정의를 이해할 수 있기 때문이다.
13. 시청자로서, 지금 노드를 기억하는 `PlaylistIterator`의 `hasNext()`·`next()` 코드를 보고 싶다. 정의가 코드로 어떤 모양인지 알 수 있기 때문이다.
14. 시청자로서, `createIterator()`로 받은 이터레이터로 세 곡이 출력되는 실행 결과를 보고 싶다. 같은 결과를 더 나은 구조로 얻었다는 것을 확인할 수 있기 때문이다.
15. 시청자로서, 저장 방식이 바뀌어도 이터레이터만 고치면 된다는 메모를 보고 싶다. 패턴의 장점을 정리할 수 있기 때문이다.
16. 시청자로서, `[Symbol.iterator]`와 `next()` → `{ value, done }`으로 이루어진 자바스크립트 반복 프로토콜을 보고 싶다. 언어가 정한 약속을 알 수 있기 때문이다.
17. 시청자로서, 내가 만든 `Playlist`에서 `for...of`와 `[...list]`가 바로 동작하는 실행 결과를 보고 싶다. 프로토콜을 따르면 언어 기능을 그대로 쓸 수 있다는 것을 확인할 수 있기 때문이다.
18. 시청자로서, 이터러블과 이터레이터의 차이를 한 번 구분해 듣고 싶다. 두 말을 섞어 쓰지 않기 때문이다.
19. 시청자로서, 반복 프로토콜이 이터레이터 패턴을 언어에 넣은 것이라는 연결을 듣고 싶다. 패턴과 언어 기능의 관계를 알 수 있기 때문이다.
20. 시청자로서, 제너레이터로 같은 이터레이터를 몇 줄로 다시 쓰는 코드를 보고 싶다. 실무에서 쓰는 짧은 방법을 알 수 있기 때문이다.
21. 시청자로서, 제너레이터 버전도 같은 세 곡을 돌려주는 실행 결과를 보고 싶다. 두 방법이 같은 일을 한다는 것을 확인할 수 있기 때문이다.
22. 시청자로서, 플레이리스트를 끝없이 반복 재생하는 이터레이터에서 5곡만 꺼내는 실행 결과를 보고 싶다. 지연 평가가 무엇인지 바로 이해할 수 있기 때문이다.
23. 시청자로서, 무한 이터레이터를 전개하면 끝나지 않는다는 경고를 보고 싶다. 같은 실수를 피할 수 있기 때문이다.
24. 시청자로서, `forEach`(내부 반복자)와 `next()`(외부 반복자)를 나란히 비교하는 카드를 보고 싶다. "반복을 누가 제어하느냐"의 차이를 알 수 있기 때문이다.
25. 시청자로서, 외부 반복자는 두 번째 곡에서 멈추고 내부 반복자는 끝까지 도는 실행 결과를 보고 싶다. 차이를 결과로 확인할 수 있기 때문이다.
26. 시청자로서, 자바의 향상된 for문도 `Iterable`/`Iterator`로 동작한다는 것을 보고 싶다. 다른 언어에서도 같은 패턴이 쓰인다는 것을 알 수 있기 때문이다.
27. 시청자로서, 반복 중에 `list.remove()`를 부르면 `ConcurrentModificationException`이 나는 함정을 경고로 보고 싶다. 실무와 면접에서 같은 실수를 피할 수 있기 때문이다.
28. 시청자로서, 반복 중에 안전하게 지우는 방법(`it.remove()`)을 한 줄로 알고 싶다. 경고만 듣고 끝나지 않기 때문이다.
29. 시청자로서, 같은 노래(봄비 · 여름밤 · 가을길)가 모든 장면에서 같은 색이길 원한다. 장면이 바뀌어도 데이터를 바로 알아볼 수 있기 때문이다.
30. 시청자로서, 정리 장면에서 핵심을 한 화면에 보고 나레이션에 맞춰 강조되는 줄을 따라가고 싶다. 복습하기 쉽기 때문이다.
31. 시청자로서, 모든 대사가 단어 단위로 맞춰진 한국어 자막으로 나오길 원한다. 소리 없이 봐도 이해할 수 있기 때문이다.
32. 시청자로서, 가장 빽빽한 장면(impl, protocol)도 모바일에서 읽히는 크기이길 원한다. 쇼츠는 휴대폰으로 보기 때문이다.
33. 시청자로서, 화면의 코드를 그대로 따라 치면(보이지 않는 앞 코드 포함) 같은 결과가 나오길 원한다. 영상을 믿고 따라 할 수 있기 때문이다.
34. 제작자로서, 결과가 있는 모든 JS 예제가 빌드에서 실행·대조되고 기대와 다르면 빌드가 멈추길 원한다. "실행한 결과로만 보여 준다"는 원칙을 지키기 위해서다.
35. 제작자로서, 영상에 나오는 사실(GoF 정의·분류, MDN 반복 프로토콜·제너레이터, 자바 `Iterator`·향상된 for문·`ConcurrentModificationException`)이 공식 문서에 근거하고 출처가 남아 있길 원한다. 틀린 내용을 내보내지 않기 위해서다.
36. 제작자로서, 디자인·템포·자막 방식이 기존 시리즈와 같길 원한다. 채널의 일관성을 지키기 위해서다.
37. 제작자로서, 업로드용 제목·설명이 CS 시리즈 형식을 따르길 원한다. 시리즈가 일관되게 보이기 때문이다.

## Implementation Decisions

- **새 영상 프로젝트**: `cs-iterator-shorts`. 가장 최근 CS 영상(`cs-proxy-shorts`)의 `gen_vo.py`·`build.py`(`N.load(speed=1.2)`, TTS `+34%`) 구조를 복사해 장면만 바꾼다. 디자인 토큰·글꼴·화면 구성·모션은 바꾸지 않는다.
- **상단 바 브랜드**: `이터레이터 <em>패턴</em> 정리`. 진행 5칸: problem → 1, roles·impl → 2, protocol·generator → 3, lazy·inout → 4, java → 5. hook·outro는 칸 없음.
- **독립 편**: 대본·화면에서 이전 편을 언급하지 않는다("지난 영상", "앞에서 본 ○○ 패턴" 금지). 도입 분류는 "행위 패턴"과 그 열한 이름만 보여 주고 다른 분류와 비교하지 않는다. 다음 편 예고도 하지 않는다. 다른 패턴(컴포지트 등)과의 비교 장면은 두지 않는다.
- **도입은 학술적으로**: 질문형 훅 대신 정의와 분류. 나레이션 초안: "씨에스, 이터레이터 패턴! 집합 객체의 내부 구조를 드러내지 않고, 원소에 차례대로 접근하게 해 주는 패턴이에요. 1994년 갱 오브 포의 디자인 패턴 책에 실렸고, 객체들이 일을 나누고 협력하는 방법을 다루는 행위 패턴 열한 개 중 하나예요."
- **GoF 정의**: Intent 원문("Provide a way to access the elements of an aggregate object sequentially without exposing its underlying representation")을 우리말로 풀어 쓴다(직역 인용 아님). 대본 단계에서 GoF 원서나 원서를 인용한 신뢰할 만한 자료와 문구를 대조한다. 행위 패턴 11개 목록과 내부·외부 반복자 구분(GoF Implementation 절)도 같은 단계에서 확인한다. 확인되지 않으면 Wikipedia·refactoring.guru 수준의 표현으로 낮춘다.
- **용어** (기획 때 GLOSSARY에 등록함): 이터레이터 패턴, 이터레이터, 구체 이터레이터, 집합 객체, 구체 집합 객체, 이터러블, 내부 반복자, 외부 반복자. 기존 용어 디자인 패턴·행위 패턴을 그대로 쓴다.
  - 분류 이름은 GLOSSARY의 "행위 패턴"이다("행동 패턴" 금지)
  - "반복자" 단독 표기, "반복자 패턴"은 쓰지 않는다. 처음 한 번만 "이터레이터(반복자)"
  - 나레이션은 "Aggregate"를 "집합 객체"로 읽는다. 화면에는 처음 한 번 "집합 객체(Aggregate)"
  - 이터러블과 이터레이터를 섞어 쓰지 않는다. `for...of`는 이터러블을 받는다
- **읽는 법**: 씨에스, 갱 오브 포, 이터레이터, 이터러블, 플레이리스트, 헤드, 넥스트, 해즈 넥스트, 크리에이트 이터레이터, 심볼 닷 이터레이터, 밸류, 던, 포 오브, 전개, 제너레이터, 일드, 일드 스타, 리피트, 브레이크, 포 이치, 콘커런트 모디피케이션 익셉션, 리무브. TTS로 들어 보고 어색한 것만 고친다.
- **색**: 노래는 봄비 k1 · 여름밤 k2 · 가을길 k3(결과 상자·roles 그림·inout 카드에서 같은 색). 역할 그림에서는 클라이언트 · 집합 객체 · 이터레이터를 서로 다른 색으로 구분하되, 노래 색(k1~k3)과 겹치지 않게 한다(예: 집합 객체 파랑, 이터레이터 주황, 클라이언트 회색 계열). 최종 배정은 구현 때 화면을 보고 정한다.
- **코드를 나눠 싣는 방식** (헬퍼 모듈 수정 없음)
  - 실행 예제는 모두 `jsrun`. `pre`에는 `Playlist` 클래스의 **앞부분**(필드 `head`와 생성자)만 넣고 클래스를 닫지 않는다. 장면의 보이는 코드(`lines`)가 이번 장면에서 더하는 메소드부터 시작해 `}`로 클래스를 닫고, 리스트 생성과 클라이언트 코드로 이어진다. 그래서 장면마다 "이번에 더한 메소드"만 보인다
  - 보이는 코드 첫 줄 위에 `// class Playlist { …` 같은 주석을 두어 메소드가 클래스 안이라는 것을 알린다(최종 문구는 구현 때 정한다)
  - 생성자는 가변 인자(`new Playlist('봄비', '여름밤', '가을길')`)로 받는다. 33자를 넘으므로 화면에서는 인자 앞에서 두 줄로 나눈다
  - impl은 `createIterator()`를 `pre`에 넣고, 보이는 코드는 `PlaylistIterator`와 클라이언트 루프다(`list.createIterator()` 호출은 보이는 코드에 있다)
  - lazy·inout은 제너레이터 버전 `[Symbol.iterator]`와 `forEach(fn)`(`for...of`로 원소마다 `fn` 호출)을 `pre`에 넣는다. inout에서 `forEach`가 `Playlist`의 메소드라는 것은 나레이션과 화면 주석으로 밝힌다
  - inout의 `.vs` 카드는 카드마다 실행 예제를 하나씩 두어 각각 대조한다
  - java 장면은 실행하지 않는 표시용(`jcode`·`jce` 또는 `jsshow`)으로 두고 `examples.txt`에 "실행하지 않음"으로 남긴다
- **장면별 기대 결과** (2026-12-04, Node.js v24.11.1에서 초안 코드로 확인함. 최종 문자열은 빌드 대조로 확정)
  - problem: `봄비` / `여름밤` / `가을길`
  - impl: `봄비` / `여름밤` / `가을길`
  - protocol: `봄비` / `여름밤` / `가을길` / `[ '봄비', '여름밤', '가을길' ]`
  - generator: `[ '봄비', '여름밤', '가을길' ]`
  - lazy: `봄비 → 여름밤 → 가을길 → 봄비 → 여름밤`
  - inout 내부(`forEach`): `봄비` / `여름밤` / `가을길`
  - inout 외부(`next()` 두 번): `봄비` / `여름밤`
  - hook·roles·java: 실행하지 않는다
- **초안 코드** (보이는 줄은 모두 33자 이하로 확인함. `pre`의 긴 줄은 화면에 나오지 않는다)

  ```js
  // pre (모든 장면 공통, 클래스를 닫지 않음)
  class Playlist {
    head = null;
    constructor(...titles) {
      let next = null;
      for (const title of
        titles.reverse())
        next = { title, next };
      this.head = next;
    }

  // problem (보이는 코드. problem만 생성자까지 보여 준다)
  }
  const list = new Playlist(
    '봄비', '여름밤', '가을길');
  let node = list.head;
  while (node) {
    console.log(node.title);
    node = node.next;
  }

  // impl (pre에 createIterator()와 list 생성까지)
  class PlaylistIterator {
    #node;
    constructor(head) {
      this.#node = head;
    }
    hasNext() {
      return this.#node !== null;
    }
    next() {
      const t = this.#node.title;
      this.#node = this.#node.next;
      return t;
    }
  }
  const it = list.createIterator();
  while (it.hasNext())
    console.log(it.next());

  // protocol
    [Symbol.iterator]() {
      let node = this.head;
      return {
        next() {
          if (!node)
            return { done: true };
          const value = node.title;
          node = node.next;
          return {
            value, done: false };
        },
      };
    }
  }
  const list = new Playlist(
    '봄비', '여름밤', '가을길');
  for (const t of list)
    console.log(t);
  console.log([...list]);

  // generator
    *[Symbol.iterator]() {
      let node = this.head;
      while (node) {
        yield node.title;
        node = node.next;
      }
    }
  }
  const list = new Playlist(
    '봄비', '여름밤', '가을길');
  console.log([...list]);

  // lazy (pre에 제너레이터 버전·forEach·list 생성까지)
  function* repeat(list) {
    while (true)
      yield* list;
  }
  const out = [];
  for (const t of repeat(list)) {
    out.push(t);
    if (out.length === 5) break;
  }
  console.log(out.join(' → '));

  // inout — 내부 반복자
  list.forEach(t =>
    console.log(t));

  // inout — 외부 반복자
  const it =
    list[Symbol.iterator]();
  console.log(it.next().value);
  console.log(it.next().value);
  ```

  ```java
  // java (표시용, 실행 안 함)
  for (String s : list) { … }
  // ↑ 안에서 iterator() 사용

  for (String s : list)
    list.remove(s); // ✗ CME

  Iterator<String> it =
    list.iterator();
  while (it.hasNext())
    if (…) it.remove(); // ✓
  ```

  protocol은 메소드·클래스 닫기·리스트 생성·출력까지 19줄로 가장 빽빽하다. `sm` 크기로 넣고, 넘치면 `for...of` 출력을 `console.log(t)` 대신 한 줄로 줄이거나 `[...list]` 줄을 결과 상자에만 남기는 쪽으로 줄인다. impl도 17줄이라 같은 기준을 적용한다.
- **사실 표현 주의** (공식 문서 기준. 기억에 의존해 쓰지 않는다. 대본 단계에서 원문과 대조한다)
  - MDN Iteration protocols: 이터러블은 `[Symbol.iterator]()`가 이터레이터를 돌려주는 객체, 이터레이터는 `next()`가 `{ value, done }`을 돌려주는 객체. `for...of`와 전개 문법은 이터러블을 받는다. `done`이 `true`면 `value`는 생략할 수 있다
  - MDN `function*` / `yield*`: 제너레이터 함수는 제너레이터 객체(이터레이터이면서 이터러블)를 돌려준다. `yield*`는 다른 이터러블의 값을 차례로 넘긴다
  - `forEach` 콜백 안에서는 `break`를 쓸 수 없다(문법 오류). 예외를 던지는 방법은 다루지 않고 "멈출 수 없다"는 "`break`로 멈출 수 없다"는 뜻으로 말한다
  - 자바: 향상된 for문은 `Iterable`의 `iterator()`로 동작한다(JLS 14.14.2). `ArrayList` 등의 이터레이터는 fail-fast라서 반복 중 구조가 바뀌면 `ConcurrentModificationException`을 던지지만, 문서상 "최선을 다해(best-effort)" 감지하는 것이라 항상 보장되지는 않는다. 그래서 "기본적으로 예외가 난다"로 완화한다. 반복 중 삭제는 `Iterator.remove()`가 안전한 방법이다
  - GoF: 1994년, 저자 4명, 23개 패턴. 행위 패턴 11개(책임 연쇄 · 커맨드 · 인터프리터 · 이터레이터 · 중재자 · 메멘토 · 옵저버 · 상태 · 전략 · 템플릿 메서드 · 비지터). 칩 이름은 GLOSSARY에 있는 표기(전략 패턴·옵저버 패턴 등)와 맞춘다

## Testing Decisions

- **좋은 테스트의 기준**: 시청자가 화면에서 보는 결과를 검사한다. 즉 실제로 실행한 예제의 출력이 대본의 기대 결과와 같은지 본다. 헬퍼 내부나 HTML 마크업은 검사하지 않는다.
- **테스트 지점은 하나**: 빌드 자체. `jsrun`이 출력을 대조하고 기대와 다르면 빌드를 멈춘다. 33자 초과 줄도 실행 전에 빌드가 멈춘다. 기존 지점을 그대로 쓰고 새 지점은 만들지 않는다(프록시·옵저버·전략 편과 같은 방식).
- **대조 항목**: problem, impl, protocol, generator, lazy, inout(내부·외부 각각). 실행하지 않는 hook·roles·java와 나레이션 문장("다섯 곡만 꺼내요", "두 번째 곡에서 멈춰요" 등)은 수동 검토 대상이다.
- **헬퍼 회귀**: 헬퍼를 고치지 않으므로 회귀 확인은 필요 없다. 고치게 되면 `cs-proxy-shorts`·`cs-observer-shorts`를 다시 빌드해 `index.html`·`examples.txt`에 `git diff`가 없어야 한다.
- **빌드 이후 검증** (`tools/verify-video.sh cs-iterator-shorts`)
  - HyperFrames check: 오류 0건, 레이아웃 겹침·넘침 없음. `line_unread` 경고는 허용
  - snapshot 시트를 직접 열어 모든 장면을 확인하고, protocol·impl을 390px 폭으로 줄여 모바일 가독성을 확인한다
  - 자막: 대사 중 자막 없는 시간 0초
  - 길이 3분 이하
  - 렌더링 후 ffprobe: 1080×1920, 오디오 트랙 존재

## Out of Scope

- 자바 이터레이터 구현 코드와 그 실행 대조. 자바는 표시용 코드 한 장면만 둔다
- 컴포지트 패턴 등 다른 패턴과의 비교, 트리 순회(깊이 우선·너비 우선)
- 이터레이터의 `return()`·`throw()` 메소드, 비동기 이터레이터(`for await...of`, `Symbol.asyncIterator`)
- `Iterator.prototype`의 헬퍼 메소드(`take`, `map` 등)와 별도 `take` 제너레이터
- 이터레이터 무효화·동시 수정의 일반론(자바 CME 경고 한 줄 밖)
- 자바의 `ListIterator`, `Spliterator`, 스트림
- 이전·다음 CS 편과의 연결(예고, "지난 영상" 언급)

## Further Notes

- 업로드용 제목·설명은 `docs/youtube-upload.md`의 "CS 시리즈" 형식을 따른다. 제목·설명에 꺾쇠(`<`, `>`)를 쓰지 않는다.
- 참고 문서
  - MDN Iteration protocols: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Iteration_protocols
  - MDN function*: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/function*
  - MDN yield*: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/yield*
  - Java `Iterator`: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Iterator.html
  - Java `ConcurrentModificationException`: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/ConcurrentModificationException.html
  - JLS 14.14.2 향상된 for문: https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.14.2
  - Iterator pattern (Wikipedia): https://en.wikipedia.org/wiki/Iterator_pattern
