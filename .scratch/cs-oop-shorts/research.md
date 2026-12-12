# 사실 확인: CS 객체지향 프로그래밍

2026-12-12 웹 검색으로 확인. 결론과 대본·화면 반영만 적는다.

| 항목 | 판정 | 반영 |
|---|---|---|
| 객체 · 클래스 개념의 출발은 Simula 67(Dahl · Nygaard, 노르웨이 컴퓨팅 센터) | 맞음 | 출처 칩 `객체 · 클래스: Simula 67 (1967)` |
| "object-oriented"라는 이름은 Alan Kay가 붙였고, 그는 Smalltalk 개발을 이끌었다 | 맞음(Kay 본인 진술 · 위키백과가 일치) | 칩 `이름 "객체지향": Alan Kay · Smalltalk`. "Smalltalk가 최초의 OOP 언어"라는 말은 하지 않는다(Simula가 먼저) |
| Kay 자신은 OOP의 핵심을 "메시지 주고받기"라고 강조했다 | 참고 | 입문 영상 범위 밖이라 말하지 않는다 |
| "4대 특징(캡슐화 · 추상화 · 상속 · 다형성)"은 공식 표준이 아니라 교육에서 널리 쓰는 분류이고, 정의는 저자마다 조금씩 다르다 | 맞음 | 대본 "흔히 … 4대 특징으로 꼽아요"로 완화 |
| 캡슐화 = 데이터와 동작을 묶고 상태를 숨김 / 추상화 = 필요한 것만 드러냄 | 통용 정의(저자마다 다름) | 용어집 정의대로 "숨기고 지키기 / 필요한 것만 드러내기" |
| 다형성 = 같은 메서드 호출이 객체에 따라 다르게 동작 | 맞음 | poly 장면 |
| JS `#` 비공개 필드: 클래스 바깥에서 `#` 이름을 쓰면 SyntaxError. `#balance`만 있는 객체의 `a.balance`는 `undefined` | 맞음(MDN Private elements, 실행 확인) | encap 장면은 `a.balance` → `undefined`만 실행해 보여 준다 |
| `_name` 밑줄은 관례일 뿐 접근을 막지 않는다 | 맞음 | encap 메모 |
| 파생 클래스 생성자는 `this`를 쓰기 전에 `super()`를 불러야 한다(아니면 ReferenceError) | 맞음(MDN Super not called) | 대본 "슈퍼로 부모 생성자를 먼저 부르고" |
| 상속은 is-a일 때, 그렇지 않으면 조합(GoF "상속보다 객체 조합") | 통용 원칙 | trap 장면. GoF · 패턴 이름은 말하지 않는다(편 기획 결정) |

## 출처

- [Alan Kay — Wikipedia](https://en.wikipedia.org/wiki/Alan_Kay), [Dr. Alan Kay on the Meaning of OOP (2003 이메일)](https://userpage.fu-berlin.de/~ram/pub/pub_jf47ht81Ht/doc_kay_oop_en), [Smalltalk — Wikipedia](https://en.wikipedia.org/wiki/Smalltalk)
- [freeCodeCamp: Four Pillars of OOP](https://www.freecodecamp.org/news/four-pillars-of-object-oriented-programming/), [K-State CC 210 Object-Oriented Programming](https://textbooks.cs.ksu.edu/cc210/07-objects/02-object-oriented-programming/)
- [MDN Private elements](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Classes/Private_elements), [MDN SyntaxError: Unexpected '#' used outside of class body](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/hash_outside_class)
- [MDN ReferenceError: must call super constructor before using 'this'](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Super_not_called)
