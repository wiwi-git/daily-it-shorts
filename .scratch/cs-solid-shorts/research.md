# 사실 확인: CS SOLID 원칙

2026-12-12 웹 검색으로 확인. 결론과 대본·화면 반영만 적는다.

| 항목 | 판정 | 반영 |
|---|---|---|
| Robert C. Martin이 2000년 논문 "Design Principles and Design Patterns"에서 원칙들을 정리했다 | 맞음 | 출처 칩, 대본 "2000년 논문에서 정리" |
| SOLID라는 머리글자는 Michael Feathers가 2004년 무렵 붙였다(2000년이라는 자료도 일부 있으나 소수) | 대체로 맞음 | "2004년 무렵"으로 완화 |
| 원칙 하나하나가 모두 Martin이 처음 만든 것은 아니다(OCP는 Meyer, LSP는 Liskov) | 맞음 | "정리했다"로만 말하고 "만들었다"고 하지 않는다 |
| OCP: Bertrand Meyer, Object-Oriented Software Construction(1988). "확장에는 열려 있고 수정에는 닫혀 있다" | 맞음 | ocp 장면. 1990년대 Martin의 해석은 추상(약속)에 기대는 쪽이라 영상 예시(같은 `pay` 약속)와 맞는다 |
| LSP: Barbara Liskov, OOPSLA '87 기조연설 "Data Abstraction and Hierarchy"(1987, 출판 1988) | 맞음 | 영상에는 연도를 넣지 않는다(길이) |
| 직사각형 · 정사각형은 LSP 위반의 대표 예 | 맞음 | lsp 장면 |
| SRP: 처음엔 "클래스가 바뀌어야 할 이유는 하나", 이후 Clean Architecture(2017/2018)에서 "하나의 액터에 대해서만 책임" | 맞음 | 대본 "바뀌는 이유는 하나", "메서드가 하나라는 뜻이 아니다". 액터 표현은 입문 범위 밖 |
| ISP: "클라이언트가 쓰지 않는 메서드(인터페이스)에 의존하도록 강요받지 않아야" (Martin, C++ Report 1996, Xerox 상담에서 나옴) | 맞음 | 대본 "쓰지 않는 메서드에 기대게 만들지 말고". 예시는 구현하는 쪽(Point)이 억지로 갖추는 모습으로 보여 준다 — 흔한 교육용 설명이며 원문 취지(쓰는 쪽 기준)와 충돌하지 않게 "기대게"로 말한다 |
| DIP: 상위 모듈은 하위 모듈에 의존하지 말고 둘 다 추상에 의존한다. 추상은 세부에 의존하지 않는다 | 맞음 | dip 장면, 대본 "상위 규칙이 세부 구현에 묶여서" |
| 의존성 주입(DI)은 DIP를 지키는 기법 중 하나이고 같은 말이 아니다(Fowler 2004 글이 DI라는 이름을 정함) | 맞음 | dip-swap 메모 "흔한 방법 중 하나" |
| 원칙은 무조건 지키는 법칙이 아니라 지향점 | 통용 | 도입 "기본적으로 … 지향점" |

## 출처

- [SOLID — Wikipedia](https://en.wikipedia.org/wiki/SOLID)
- [Open–closed principle — Wikipedia](https://en.wikipedia.org/wiki/Open%E2%80%93closed_principle)
- [Liskov substitution principle (Duke 강의 자료, Martin 1996)](https://courses.cs.duke.edu/compsci307d/current/readings/lsp.pdf)
- [Uncle Bob, The Single Responsibility Principle (2014)](https://blog.cleancoder.com/uncle-bob/2014/05/08/SingleReponsibilityPrinciple.html), [Clean Architecture 7장 (O'Reilly)](https://www.oreilly.com/library/view/clean-architecture-a/9780134494272/ch7.xhtml)
- [Interface segregation principle — Wikipedia](https://en.wikipedia.org/wiki/Interface_segregation_principle), [ISP 1996 원문 PDF](https://cs.utexas.edu/~downing/papers/ISP-1996.pdf)
- [Martin Fowler, Inversion of Control Containers and the Dependency Injection pattern](https://www.martinfowler.com/articles/injection.html), [Dependency inversion principle — Wikipedia](https://en.wikipedia.org/wiki/Dependency_inversion_principle)
