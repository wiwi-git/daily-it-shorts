# 내용 검토: cs-iterator-shorts (이터레이터 패턴)

검토일: 2026-12-04 · 대상: `cs-iterator-shorts/script.json`, `cs-iterator-shorts/build.py`(화면·EXEC), `cs-iterator-shorts/examples.txt`, `.scratch/cs-iterator-shorts/spec.md`("사실 표현 주의"), `GLOSSARY.md`(이터레이터 패턴 ~ 외부 반복자, 행위 패턴)
실행 확인: 자바 표시 코드를 scratchpad에서 `ArrayList("봄비","여름밤","가을길")`로 실제 실행(OpenJDK 25). `forEach` 콜백 안 `break`는 Node.js v24.11.1에서 `SyntaxError: Illegal break statement` 확인.
출처는 모두 2026-12-04에 새로 받아 원문 문장을 검색해 대조했다. GoF 원문은 UNC 미러(GoF 책 CD 판 HTML)를 썼다.

## 요약

| 심각도 | 건수 |
|---|---|
| 오류 | 0 |
| 개선 | 4 |
| 참고 | 6 |

- 맞는 것: GoF Intent 풀이(hook), 1994년·23개, 행위 패턴 11개 목록과 칩 순서, 행위 패턴 설명, MDN 이터러블/이터레이터 정의·`{ done: true }`에서 `value` 생략, `for...of`·전개는 이터러블을 받음, 제너레이터·`yield*` 설명, "값은 필요할 때 하나씩"(MDN "consumed only as necessary"), `forEach`는 `break`로 못 멈춤, JLS 14.14.2 번역(`iterator()`/`hasNext()`/`next()`), ArrayList fail-fast·best-effort, `it.remove()` 루프.
- 자바 표시 코드 실행 결과: `for (String s : list) list.remove(s);`는 3개짜리 ArrayList에서 **CME 발생**(첫 삭제 뒤 `next()`에서). 반면 끝에서 두 번째(`여름밤`)를 지우면 예외 없이 끝난다 → "기본적으로"라는 완화가 정확하다. `it.remove()` 루프 결과 `[여름밤, 가을길]`로 올바르다.
- 나레이션 수치("다섯 곡이 되면", "두 곡만 꺼냈어요", 세 곡 출력)는 `examples.txt`와 일치. 이전·다음 편 언급 없음.
- 고칠 만한 곳: 내부 반복자의 제어 주체(GoF는 "이터레이터가 제어"), 화면에 안 보이는 `Playlist.forEach`, "이터레이터만 고치면"(구체 집합 객체도 바뀜), "클라이언트는 이터레이터만 안다"(`createIterator()`로 집합 객체도 부름).

---

## 개선

### 1. 내부 반복자: "반복을 집합 객체가 맡아서"

- **장면**: `inout` 나레이션, 화면 카드 `<small>내부 반복자 · 집합 객체가 제어</small>` (GLOSSARY `내부 반복자`도 "반복을 집합 객체가 제어")
- **현재 문구**: "포 이치는 내부 반복자예요. 반복을 집합 객체가 맡아서, 브레이크로 멈출 수 없어요."
- **근거**: GoF Iterator Implementation "Who controls the iteration?" — https://www.cs.unc.edu/~stotts/GOF/hires/pat5d.htm : "When the client controls the iteration, the iterator is called an external iterator, and when the iterator controls it, the iterator is an internal iterator." / "the client hands an internal iterator an operation to perform, and the iterator applies that operation to every element". 같은 절에서 순회 알고리즘을 집합 객체가 갖는 경우는 따로 "cursor"라 부른다.
- **판단**: GoF 구분은 "클라이언트 대 이터레이터"다. 이 영상의 `forEach`가 `Playlist`의 메소드라 "집합 객체"가 틀린 말은 아니지만, GoF 용어를 소개하면서 제어 주체를 원문과 다르게 적었다. "브레이크로 못 멈춘다"는 MDN과 맞다.
- **제안 수정**: 나레이션 "포 이치는 내부 반복자예요. 할 일만 넘기면 반복은 포 이치가 맡아서, 브레이크로 멈출 수 없어요." 화면 `<small>내부 반복자 · forEach가 제어</small>` (외부 카드는 그대로 "클라이언트가 제어"). GLOSSARY `내부 반복자`: "반복을 이터레이터(예: `forEach`)가 제어하고, 쓰는 쪽은 원소마다 할 일만 넘기는 방식."

### 2. `forEach`가 `Playlist`의 메소드라는 것이 화면·나레이션에 없다

- **장면**: `inout` (보이는 코드 `INNER`), `lazy`도 `pre`에만 있음
- **현재 상태**: `forEach(fn) { for (const t of this) fn(t); }`는 `pre`(`WITH_GEN`)에만 있고, 보이는 코드는 `list.forEach(t => console.log(t));`뿐. 나레이션은 "포 이치는"만 말한다.
- **근거**: 스펙 Implementation Decisions — "inout에서 `forEach`가 `Playlist`의 메소드라는 것은 나레이션과 화면 주석으로 밝힌다". CLAUDE.md "나레이션에서 말한 것은 화면에도 보여준다". 입문자는 `Array.prototype.forEach`로 오해하기 쉽다(MDN 기준 `forEach`는 배열 메소드 — https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/forEach).
- **제안 수정**: `INNER` 첫 줄에 주석 추가 `"// Playlist의 forEach (for...of로 fn 호출)"`(33자 확인 필요, 길면 `"// Playlist에 만든 forEach"`). 나레이션 "플레이리스트의 포 이치는 내부 반복자예요."

### 3. "저장 방식이 바뀌어도 이터레이터만 고치면 되죠"

- **장면**: `impl` 나레이션, 화면 `.note` "저장 방식이 바뀌면 **이터레이터만** 수정 / 클라이언트 루프는 그대로"
- **근거**: GoF Iterator Participants — https://www.cs.unc.edu/~stotts/GOF/hires/pat5d.htm : ConcreteAggregate "implements the Iterator creation interface to return an instance of the proper ConcreteIterator". 저장 방식(연결 리스트→배열)을 바꾸면 그 데이터를 가진 `Playlist`(구체 집합 객체)의 생성자·`createIterator()`도 바뀐다. 같은 영상 `roles` 메모도 "저장 방식은 **Playlist와 이터레이터만** 안다"라고 적어 서로 어긋난다.
- **제안 수정**: 나레이션 "저장 방식이 바뀌어도 플레이리스트와 이터레이터만 고치면 되죠." 화면 "저장 방식이 바뀌면<br/><b>Playlist·이터레이터만</b> 수정<br/>클라이언트 루프는 그대로".

### 4. "클라이언트는 이터레이터만 알고"

- **장면**: `roles` 나레이션·desc "클라이언트는 **이터레이터만** 안다", `outro` 나레이션 "클라이언트는 이터레이터만 알아서", EXEC 2번 "클라이언트는 이터레이터만 안다"
- **근거**: GoF Motivation — https://www.cs.unc.edu/~stotts/GOF/hires/pat5d.htm : "we make the list objects responsible for creating their corresponding iterator ... an operation like CreateIterator through which clients request an iterator object." 같은 영상 그림도 클라이언트 → `createIterator()` → Playlist 화살표를 그리고, impl 코드도 `list.createIterator()`를 부른다.
- **판단**: 핵심("저장 방식은 모른다")은 맞지만 "이터레이터만 안다"는 화면과 모순된다.
- **제안 수정**: roles 나레이션 "클라이언트는 이터레이터로만 원소를 꺼내고, 저장 방식은 몰라요." desc "클라이언트는 <b>이터레이터로만</b> 꺼낸다". outro "클라이언트는 이터레이터로만 꺼내서, 저장 방식이 바뀌어도 그대로예요." EXEC "클라이언트는 이터레이터로만 꺼낸다\n→ 저장 방식이 바뀌어도 그대로" (EXEC_SAID "클라이언트는" 그대로).

---

## 참고

### 5. "역할이 다섯"과 GoF 참여자

- **장면**: `roles` "이터레이터 패턴엔 역할이 다섯 있어요", title "다섯 가지 역할"
- **근거**: GoF Participants — https://www.cs.unc.edu/~stotts/GOF/hires/pat5d.htm : Iterator, ConcreteIterator, Aggregate, ConcreteAggregate 넷만 나열. 클라이언트는 참여자 목록에 없다.
- **판단**: 영상은 "역할"이라 했으니 틀리진 않다(프록시 편 검토 5번과 같은 상황). 바꾸려면 "참여자 넷에 쓰는 쪽 클라이언트까지, 역할이 다섯이에요."

### 6. java 화면 제목 "향상된 for문 = 이터레이터로 도는 반복"

- **근거**: JLS 21 §14.14.2 — https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.14.2 : "If the type of Expression is a subtype of Iterable" 일 때만 `iterator()`/`hasNext()`/`next()`로 번역되고, 배열은 인덱스 `for`로 번역된다.
- **판단**: 나레이션은 "이터러블의 이터레이터로"라고 범위를 밝혀 정확하다. 화면 desc만 조건이 없다. 제안: "Iterable의 향상된 for문 = <b>이터레이터</b>로 도는 반복".

### 7. `it.remove()`는 선택 연산

- **근거**: Iterator.remove — https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Iterator.html : "(optional operation)". `List.of(...)`처럼 수정 불가 리스트에선 `UnsupportedOperationException`.
- **판단**: 표시 코드에 `list` 선언이 없어 ArrayList라고 가정하는 셈이다. 스펙 범위 밖이므로 유지 가능. 원하면 코드 위 주석 `// list: ArrayList<String>` 한 줄.

### 8. 칩 표기 "템플릿 메서드"

- GLOSSARY와 나레이션은 일관되게 "메소드"를 쓴다(`추상 메소드`, _Avoid_ "추상메서드"). 스펙은 칩 이름을 GLOSSARY 표기에 맞추라고 했다. 제안: `BEHAV`의 "템플릿 메서드" → "템플릿 메소드".

### 9. "집합 객체(Aggregate)" 첫 등장

- GLOSSARY: 처음 한 번 "집합 객체(Aggregate)". 화면 첫 등장은 hook desc("집합 객체의 내부 표현")이고 `(Aggregate)`는 roles에서 처음 붙는다. hook은 GoF 정의 소개라 roles에서 붙여도 무리는 없다. 엄격히 맞추려면 hook `<small>`을 "Iterator · 이터레이터(반복자) · 집합 객체(Aggregate)"로.

### 10. "무한 이터레이터를 전개하면 끝나지 않으니"

- 실제로는 끝없이 돌다가 메모리 부족(또는 배열 길이 한도 `RangeError`)으로 죽는다. 입문자용으로 "끝나지 않는다"는 충분하다. MDN 가이드도 이터레이터가 "sequences of unlimited size"를 표현할 수 있다고 설명 — https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Iterators_and_generators.

---

## 확인한 원문 (요지)

- GoF Intent: "Provide a way to access the elements of an aggregate object sequentially without exposing its underlying representation." → hook 풀이와 일치.
- GoF 5장 서두: "Behavioral patterns are concerned with algorithms and the assignment of responsibilities between objects." → "객체들이 일을 나누고 협력하는 방법"과 맞음. 5장 패턴 11개(pat5a~k 제목): Chain of Responsibility, Command, Interpreter, Iterator, Mediator, Memento, Observer, State, Strategy, Template Method, Visitor → 칩 순서와 일치.
- GoF는 연산 이름을 First/Next/IsDone/CurrentItem으로 든다. 영상의 `hasNext`/`next`는 자바식 이름이지만 패턴 설명엔 지장 없음.
- MDN Iteration protocols: `next()`가 `IteratorResult`를 돌려주고, `value`는 "Can be omitted when `done` is `true`" → protocol 코드의 `{ done: true }` 정당.
- MDN `yield*`: "delegate to another iterable object" → "일드 스타로 플레이리스트를 계속 넘겨요"와 맞음.
- MDN forEach: "There is no way to stop or break a `forEach()` loop other than by throwing an exception."
- ArrayList: fail-fast, "except through the iterator's own remove or add methods", "on a best-effort basis".

## 출처 (모두 2026-12-04 확인)

- GoF Iterator (UNC 미러, 책 CD 판 HTML): https://www.cs.unc.edu/~stotts/GOF/hires/pat5d.htm
- GoF 5장 Behavioral Patterns 서두: https://www.cs.unc.edu/~stotts/GOF/hires/chap5-0.htm (패턴 목록: 같은 폴더 pat5a.htm ~ pat5k.htm 제목)
- MDN Iteration protocols: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Iteration_protocols
- MDN Iterators and generators: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Iterators_and_generators
- MDN function*: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/function*
- MDN yield*: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/yield*
- MDN Array.prototype.forEach: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/forEach
- Java 21 Iterator: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Iterator.html
- Java 21 Iterable: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Iterable.html
- Java 21 ArrayList: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/ArrayList.html
- Java 21 ConcurrentModificationException: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/ConcurrentModificationException.html
- JLS 21 §14.14.2: https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.14.2

## 반영 결과 (2026-12-04)

- 개선 1 (inout, 내부 반복자 제어 주체): 반영. 나레이션 "할 일만 넘기면 반복은 포 이치가 맡아서", 카드 라벨 "내부 반복자 · forEach가 제어". GLOSSARY `내부 반복자` 정의도 "반복은 이터레이터(예: `forEach`)가 맡아 제어"로 고침
- 개선 2 (inout, forEach의 출처): 반영. 보이는 코드 첫 줄 `// Playlist에 만든 forEach`, 나레이션 "플레이리스트의 포 이치는"
- 개선 3 (impl, 고칠 범위): 반영. 나레이션 "플레이리스트와 이터레이터만 고치면", 메모 "Playlist·이터레이터만"
- 개선 4 (roles·outro, 클라이언트가 아는 것): 반영. "이터레이터로만 (원소를) 꺼낸다"로 나레이션·roles 설명·정리 2번을 바꿈
- 참고 "역할 다섯": 반영. 나레이션 "네 가지 역할 … 이걸 쓰는 쪽이 클라이언트", 제목 "네 역할 + 클라이언트"
- 참고 java desc: 반영. "Iterable의 향상된 for문 = 이터레이터로 반복"
- 참고 "집합 객체(Aggregate)" 첫 등장: 반영. hook 정의 문장에 병기
- 참고 "템플릿 메서드": 반영하지 않음. GLOSSARY의 패턴 이름 표기(`팩토리 메서드`)와 같은 "메서드"를 쓴다
- 참고 `it.remove()` 선택 연산, 무한 전개의 실제 결과: 반영하지 않음. 쇼츠 범위에서는 "반복 중 삭제는 it.remove()", "끝나지 않는다"로 충분하다고 판단
