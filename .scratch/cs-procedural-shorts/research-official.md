# 공식 출처 재검증: CS 절차형 프로그래밍

2026-12-14. 대상: `cs-procedural-shorts/script.json`·`build.py`·`examples.txt`. JS 동작은 ECMAScript 최신 초안(tc39.es/ecma262, 2027 편집본)·MDN·Node.js 공식 문서, 역사는 원문(EWD215 전사, CACM 서지)으로 확인했다. 예제는 Node v24.11.1에서 다시 실행했다.

## 판정표

| 항목 | 영상 속 표현 | 판정 | 공식 근거 | 고칠 문장 제안 |
|---|---|---|---|---|
| 절차형의 정의·분류 | (hook) "절차형은 명령형의 한 갈래로, 프로그램을 프로시저라는 작은 단계로 나누고 차례대로 불러서" / 화면 "**명령형**의 한 갈래" | 완화 필요 | **공식 정의를 찾지 못했다.** ISO/IEC 2382-15(프로그래밍 언어 용어)에 "procedure-oriented language" 항목이 있다고 알려져 있으나 원문이 유료라 문구를 확인하지 못했다. ISO/IEC 8631:1989는 "procedure-oriented algorithms"의 제어 구조를 다룰 뿐 패러다임 정의가 아니다. "명령형의 하위 갈래"는 교과서·강의 노트의 관례적 분류이고, 절차형을 명령형과 같은 말로 쓰는 문헌도 있다 | "절차형은 흔히 명령형의 한 갈래로 봐요. 프로그램을 프로시저라는 작은 단계로 나누고 차례대로 불러서 문제를 풀어요." (정리 장면의 "명령형의 한 갈래로"는 도입에서 완화했으면 그대로 둬도 됨) |
| 대표 언어 | "포트란, 파스칼, 씨 같은 언어가 대표적" / 칩 Fortran · Pascal · C | 맞음 | FORTRAN II(IBM 704, 1958, C28-6000-2)가 `SUBROUTINE`·`FUNCTION`·`CALL`·`RETURN`을 추가(CHM 소장 목록). Pascal(ISO 7185 §6.6 procedure/function declarations), C(ISO/IEC 9899 §6.9.1 function definitions) | — ("최초의 절차형 언어"라고 하지 않은 것 유지) |
| 다익스트라 편지 | "1968년 다익스트라의 '고투문은 해롭다'는 편지가 구조적 프로그래밍이 널리 퍼지는 계기" / 화면 `"Go To Statement Considered Harmful" · Dijkstra, 1968` | 맞음 | CACM 11(3):147–148, 1968년 3월, doi:10.1145/362929.362947. 원고 제목은 "A Case against the GO TO Statement"(EWD215). 편지 본문에 "structured programming"이라는 말은 없고 용어는 이후 EWD249(1969~70)에서 나온다 — 그래서 "제안했다"가 아니라 "퍼지는 계기"라는 현재 표현이 정확하다 | — |
| 구조적 프로그램 정리 | (structured) "이 셋만으로 어떤 계산이든 표현할 수 있다는 게 증명되면서, 고투로 아무 데나 건너뛰지 않는 구조적 프로그래밍이 자리 잡았어요" | 완화 필요 | Böhm & Jacopini, CACM 9(5):366–371, 1966, doi:10.1145/355592.365646: 임의의 흐름도를 합성·선택·반복만 쓰는 흐름도로 바꿀 수 있음(보조 변수 추가 허용). **내용은 맞지만 인과가 과장**이다. 다익스트라 편지(EWD215)는 Jacopini가 goto의 "논리적 불필요성"을 증명했다고 인정하면서도, 흐름도를 기계적으로 goto 없는 형태로 옮기는 것은 권하지 않는다고 썼다. 구조적 프로그래밍이 자리 잡은 이유는 증명보다 읽기·검증 쉬움이라는 주장이었다(Harel, CACM 23(7) 1980, doi:10.1145/358886.358892도 이 정리를 "folk theorem"으로 다룸) | "이 셋만으로 어떤 계산이든 표현할 수 있다는 게 1966년에 증명됐고, 고투로 아무 데나 건너뛰지 않는 구조적 프로그래밍이 자리 잡았어요." ("증명되면서"의 인과를 "증명됐고"의 나열로) |
| 화면 출처 줄 | `셋으로 어떤 계산이든 표현: Böhm · Jacopini, 1966` | 맞음 | 위 논문. 이름 표기(Corrado Böhm, Giuseppe Jacopini)·연도 맞음 | — |
| 함수 안의 흐름 | (structured) "함수 안의 흐름은 세 가지예요" | 완화 필요 | 화면 `discount`·`shipping`은 `if` 안의 이른 `return`(출구가 둘)을 쓴다. 엄격한 구조적 프로그래밍(단일 입구·단일 출구)에서는 벗어나는 형태이고, JS에는 `return`·`break`·`throw`(try 문, ECMA-262 §14.15) 같은 다른 흐름도 있다. "세 가지면 된다"(화면 제목)는 맞지만 "세 가지다"는 단정 | "함수 안의 흐름은 기본적으로 세 가지예요." |
| 하향식 설계 | (topdown) "큰 문제를 먼저 두고 작은 단계로 쪼개요 … 쪼갠 단계가 그대로 메인의 호출 순서가 돼요" | 맞음 | Wirth, "Program Development by Stepwise Refinement", CACM 14(4):221–227, 1971, doi:10.1145/362575.362577 — 과제를 하위 과제로 단계적으로 나누는 방법. 이 예제에서 호출 순서와 일치 | — |
| 명령형·호출 숫자 | 59000 → 53100 → 56100, "오만 원 이상 10퍼센트", "육만 원 미만 배송비 삼천 원" | 맞음 | 재실행: `59000*0.9` = 53100, `59000-59000*0.1` = 53100, `59000-59000*0.5` = 29500, +3000 = 32500 — 모두 정확한 정수(부동소수점 오차 없음). 조건 `>= 50000`·`< 60000`이 나레이션과 같음 | — |
| 전역 변수 `rate` | (scope) "함수 밖에 둔 레이트는 전역 변수라서 어느 함수에서나 읽어요" / 코드 주석 `// 전역 변수` / desc "**전역** = 어느 함수에서나" | 완화 필요 | **예제는 `node main.js`(package.json 없음) → CommonJS 모듈로 실행된다**(Node.js 문서 "Enabling": type 없는 `.js`는 ES 모듈 문법이 없으면 CommonJS). CommonJS는 파일을 함수로 감싸므로 맨 위 `let`은 "전역 객체가 아니라 모듈 범위"(Node.js "The module wrapper"). 실행 확인: `globalThis.rate` → `undefined`. 따라서 이 예제에서 `rate`는 ECMA-262의 전역 환경 레코드([[DeclarativeRecord]], §9.1.1.4·§16.1.7)에 있는 것도 아니다 — 그건 브라우저 클래식 스크립트나 `vm.runInThisContext`일 때다(그 경우도 `globalThis` 속성은 아님). MDN Scope도 스크립트는 global scope, 모듈은 module scope로 구분한다. 입문용 CS 용어("함수 바깥 = 전역")로는 통하지만 "어느 함수에서나"는 "이 파일의" 범위로 한정해야 정확하다 | 나레이션: "함수 밖에 둔 레이트는 전역 변수라서 이 파일의 어느 함수에서나 읽어요." 화면 desc: `<b>전역</b> = 함수 바깥 · 이 파일 어디서나` (주석 `// 전역 변수`는 유지 가능) |
| 지역 변수·레퍼런스 에러 | "함수 안에서 만든 오프는 지역 변수라서, 바깥에서 읽으면 레퍼런스 에러가 나요" / `// 지역` / 출력 `ReferenceError` | 맞음 | `const`는 블록 범위(ECMA-262 §14.3.1, MDN Scope "Block scope"). 여기서 블록은 함수 본문이라 "함수 안에서만"이 맞다. 해석 불가 참조는 GetValue에서 ReferenceError(§6.2.5.5). 실행 메시지 `ReferenceError: off is not defined`(MDN "x is not defined"). `e.name`이 "ReferenceError"인 근거: NativeError.prototype.name(§20.5.6.3.3) | — |
| 전역 변경 함정 | (trap-global) "쿠폰 함수가 전역 변수 레이트를 영 점 오로 바꿨어요 … 삼만 이천오백으로 바뀌어요" | 맞음(전역 표현은 위 항목과 같은 주의) | 재실행 56100 / 32500. 함수에서 바깥 `let` 재할당 가능 | 위 scope 문장을 고치면 여기는 그대로 둬도 됨 |
| 순수 함수 | "같은 입력에 다른 출력이라, 함수형의 순수 함수와는 달라요" / 화면 `같은 입력에 다른 출력 → 순수 함수가 아니다` | 맞음 | MDN·ECMA-262에는 "순수 함수" 정의가 없다(공식 문서 없음). 통상 정의는 "같은 입력→같은 출력 + 부수 효과 없음"이므로, 같은 입력에 다른 출력이면 순수 함수가 아니라는 것은 충분조건으로 맞다(`discount`가 바뀌는 바깥 값을 읽음) | — |
| 인자로 넘기기 | (fix) "기본 주문은 오만 육천백, 쿠폰 주문만 삼만 이천오백" | 맞음 | 재실행 56100 / 32500 | — |
| `undefined * 숫자` | (trap-data) "프라이스를 읽던 섭토탈은 난을 내요" | 맞음 | 없는 속성은 `undefined`. `*`는 ApplyStringOrNumericBinaryOperator(§13.15.3)에서 ToNumeric → ToNumber(undefined) = NaN(§7.1.4), Number::multiply(§6.1.6.1.4)는 NaN 결과, `0 + NaN` = NaN. 재실행 `NaN` | — |
| 객체지향 대비 | (trap-data-oop) "객체지향은 데이터와 동작을 한 객체로 묶어서 이런 문제를 줄여요" / 정리 "데이터와 함수가 떨어져 있다는 한계" | 맞음 | "없앤다"가 아니라 "줄인다"라 단정 아님. 절차형 언어도 모듈·추상 자료형으로 데이터를 숨길 수 있으나, 입문용 대비로는 관례적 설명 | — |
| 함수 선언 호이스팅 | (해당 장면 없음) | 해당 없음 | 모든 예제가 함수를 쓰기 전에 선언한다. 호이스팅(§16.1.7·FunctionDeclarationInstantiation)에 기대는 코드·주장이 없어 확인할 것 없음 | — |

## 요약

- 틀림: 없음.
- 완화 필요: 4건 — 도입의 분류 단정, 구조적 프로그램 정리의 인과("증명되면서"), "흐름은 세 가지예요" 단정, `rate`의 "어느 함수에서나"(Node CommonJS에서는 모듈 범위).
- 덧붙임: 요청에서 전제한 "전역 선언적 환경 레코드 바인딩"은 `node main.js`(CommonJS)에는 해당하지 않는다. CommonJS에서 `rate`는 모듈 래퍼 함수의 지역 변수이고, 전역 환경 레코드에 들어가는 것은 클래식 스크립트일 때다.

## 출처

- Dijkstra, "Go To Statement Considered Harmful", CACM 11(3):147–148, 1968 — https://doi.org/10.1145/362929.362947 · 원고 EWD215 전사 https://www.cs.utexas.edu/~EWD/transcriptions/EWD02xx/EWD215.html
- Böhm & Jacopini, "Flow diagrams, Turing machines and languages with only two formation rules", CACM 9(5):366–371, 1966 — https://doi.org/10.1145/355592.365646
- Harel, "On folk theorems", CACM 23(7), 1980 — https://doi.org/10.1145/358886.358892
- Wirth, "Program Development by Stepwise Refinement", CACM 14(4):221–227, 1971 — https://doi.org/10.1145/362575.362577 · ETH 사본 https://people.inf.ethz.ch/wirth/Articles/StepwiseRefinement.pdf
- IBM, FORTRAN II for the IBM 704 Reference Manual, C28-6000-2, 1958 — https://www.computerhistory.org/collections/catalog/102653989 · https://bitsavers.org/pdf/ibm/704/
- ISO/IEC 2382-15:1999 (용어, 프로그래밍 언어; 원문 미확인) — https://www.iso.org/standard/15968.html · ISO/IEC 8631:1989 — https://webstore.iec.ch/publication/11684
- ECMA-262 (tc39.es 최신 초안):
  - §6.1.6.1.4 Number::multiply — https://tc39.es/ecma262/#sec-numeric-types-number-multiply
  - §6.2.5.5 GetValue — https://tc39.es/ecma262/#sec-getvalue
  - §7.1.4 ToNumber — https://tc39.es/ecma262/#sec-tonumber
  - §9.1.1.4 Global Environment Records — https://tc39.es/ecma262/#sec-global-environment-records
  - §13.15.3 ApplyStringOrNumericBinaryOperator — https://tc39.es/ecma262/#sec-applystringornumericbinaryoperator
  - §14.3.1 Let and Const Declarations — https://tc39.es/ecma262/#sec-let-and-const-declarations
  - §14.15 The try Statement — https://tc39.es/ecma262/#sec-try-statement
  - §16.1.7 GlobalDeclarationInstantiation — https://tc39.es/ecma262/#sec-globaldeclarationinstantiation
  - §20.5.6.3.3 NativeError.prototype.name — https://tc39.es/ecma262/#sec-nativeerror.prototype.name
- Node.js 문서: The module wrapper — https://nodejs.org/api/modules.html#the-module-wrapper · Enabling(모듈 시스템 결정) — https://nodejs.org/api/packages.html#determining-module-system
- MDN: Scope — https://developer.mozilla.org/en-US/docs/Glossary/Scope · ReferenceError "x is not defined" — https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Not_defined
