# 사실 확인: CS 절차형 프로그래밍

2026-12-14 웹 검색으로 확인. 결론과 대본·화면 반영만 적는다.

| 항목 | 판정 | 반영 |
|---|---|---|
| 절차형은 명령형의 한 갈래로 분류되고, 프로그램을 서로 부르는 프로시저(함수 · 서브루틴)로 짠다 | 맞음(위키백과: "classified as imperative", 프로시저가 서로를 호출) | 대본 "흔히 명령형의 한 갈래로 분류해요". "차례로 호출"보다 "프로시저들이 서로를 부르며"가 정의에 가깝다 |
| Fortran · Pascal · C가 대표적인 절차형 언어 | 맞음(위키백과가 Fortran · ALGOL · COBOL · PL/I · BASIC을 초기 주요 절차형 언어로, Pascal · C를 1970~72년 언어로 듦). FORTRAN II(1958)가 SUBROUTINE · FUNCTION · CALL · RETURN을 추가 | 칩 `Fortran · Pascal · C` 그대로. "최초의 절차형 언어" 같은 말은 하지 않는다(처음 FORTRAN(1957)엔 사용자 서브루틴이 없었음) |
| Dijkstra 1968년 편지 "Go To Statement Considered Harmful"(CACM 1968년 3월호) — 제목은 편집자 Niklaus Wirth가 붙임 | 맞음(원제 "A Case Against the Goto Statement"). 발표 제목 표기는 "Go To"(띄어 씀) | 칩 `"Go To Statement Considered Harmful" (1968)`. Wirth 이야기는 넣어도 되지만 "편집자가 제목을 바꿨다" 정도로 |
| 그 편지가 구조적 프로그래밍의 계기가 됐다 | 대체로 맞음. 편지 본문은 "구조적 프로그래밍"을 직접 말하지 않고, 이후 "Notes on Structured Programming"과 함께 goto 자제 = 구조적 프로그래밍으로 굳어짐 | "구조적 프로그래밍이 널리 퍼지는 계기가 됐어요"처럼 완화. "편지에서 구조적 프로그래밍을 제안했다"는 피한다 |
| Böhm · Jacopini(CACM 1966): 순차 · 선택 · 반복만으로 모든 계산 가능한 함수를 표현할 수 있다(구조적 프로그램 정리) | 맞음. 단 보조 변수(플래그)가 더 필요할 수 있고, 실용적인 변환 방법은 아님 | "이 셋만으로 어떤 흐름이든 만들 수 있다"는 입문용 단순화로 허용. 더 정확히는 "이 셋만으로 어떤 계산이든 표현할 수 있다는 게 증명됐어요". "goto 없이도 똑같이 읽기 쉽게"라는 함의는 넣지 않는다 |
| 하향식 설계(단계적 세분화, Wirth 1971 CACM "Program Development by Stepwise Refinement") = 큰 문제를 작은 단계로 계속 나누고, 각 단계가 프로시저가 된다 | 맞음(위키백과: 메인 프로시저가 주요 함수를 이름으로 부르고, 각 함수에 같은 과정을 반복) | 대본 그대로. 연도 · 이름 칩을 넣는다면 `단계적 세분화: Wirth (1971)` |
| JS: 함수 안에서 선언한 `const`를 바깥에서 읽으면 ReferenceError | 맞음(MDN "X is not defined", 실행 확인: `ReferenceError: x is not defined`) | 화면 오류 문구 `x is not defined` 형식 그대로 |
| JS: 없는 속성 `price`는 `undefined`, `undefined * 1`은 `NaN` | 맞음(실행 확인) | 대본 "없는 값을 곱하면 NaN(낸)이 나와요" |

## 출처

- [Procedural programming — Wikipedia](https://en.wikipedia.org/wiki/Procedural_programming), [Fortran — Wikipedia (FORTRAN II)](https://en.wikipedia.org/wiki/Fortran)
- [Considered harmful — Wikipedia](https://en.wikipedia.org/wiki/Considered_harmful), [EWD215 원문 전사 (UT Austin)](https://www.cs.utexas.edu/~EWD/transcriptions/EWD02xx/EWD215.html), [Structured programming — Wikipedia](https://en.wikipedia.org/wiki/Structured_programming)
- [Structured program theorem — Wikipedia](https://en.wikipedia.org/wiki/Structured_program_theorem) (Böhm · Jacopini, CACM 9(5), 1966, doi:10.1145/355592.365646)
- [Top-down and bottom-up design — Wikipedia](https://en.wikipedia.org/wiki/Top-down_and_bottom-up_design)
- [MDN ReferenceError: "x" is not defined](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Not_defined)
