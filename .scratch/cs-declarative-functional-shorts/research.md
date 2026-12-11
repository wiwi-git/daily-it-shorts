# 사실 검토: 선언형 vs 함수형 (cs-declarative-functional-shorts)

조사일: 2026-12-11 · 실행 환경: Node `v24.11.1` (V8 13.6)

## 실제로 가져온 페이지

- 성공(1차): MDN `const`, `Array`(복사/변경 메서드 절), `Array.prototype.sort`, `toSorted`, `reduce`, Spread syntax, `Number`, Glossary `First-class_Function` · ECMAScript 2023 명세(tc39.es/ecma262/2023) · tc39 `proposal-change-array-by-copy`, tc39 `finished-proposals.md` · MDN browser-compat-data `Array.json` · Node.js `CHANGELOG_V20.md` · mdn/content 원본(`array/index.md`, glossary 폴더 목록)
- 성공(2차): Wikipedia `Declarative_programming`, `John_Backus`, `Pure_function` · 검색 결과로 확인한 IEEE Computer Society Backus 프로필
- 실패: amturing.acm.org (403), dl.acm.org (403), MDN Glossary `Pure_function`·`Side_effect`·`Higher-order_function`·`Declarative_programming`·`Imperative_programming` (404 — **MDN에 해당 용어집 항목이 없음**. mdn/content glossary 폴더에도 관련 항목은 `callback_function`, `first-class_function`, `immutable`, `mutable`뿐)

---

## 1. Backus 튜링상 강연

- **판정**: 출처 칩 "John Backus, 튜링상 강연 (1978)" — **맞음**(출판 연도 기준). "함수형을 널리 알렸다" — **완화 필요**
- **근거**
  - 상은 1977년, 강연 논문은 *Communications of the ACM* 21(8), 1978년 8월, doi:10.1145/359576.359579 (Wikipedia John_Backus 참고문헌에서 확인, ACM DL 직접 접근은 403)
  - 연도 표기가 1977/1978로 엇갈리는 자료가 있음. 칩에 "(1978)"을 쓰면 "1978년 발표 논문"을 뜻하므로 정확. 대본에서 "1977년 튜링상"이라 말하면 그것도 맞음
  - 수상 사유(IEEE CS 프로필·Wikipedia가 ACM 문구 인용): 실용적 고급 프로그래밍 시스템 설계, 특히 **FORTRAN**, 그리고 언어 명세의 형식적 절차(=BNF) 발표. 즉 **상 자체는 함수형 때문이 아님**
  - Wikipedia(2차): 이 논문은 FP 언어 자체보다 함수형 프로그래밍 전반의 연구를 촉발했다고 서술 — "spark research into functional programming in general"
- **권장 문구**: "1977년 튜링상을 받은 존 배커스는 수상 강연에서 함수형 스타일을 제안해, 함수형 프로그래밍에 대한 관심을 크게 높였어요." (FORTRAN 개발자라는 점을 덧붙이면 대비가 좋음: "포트란을 만든 존 배커스가…")
- **출처**: https://doi.org/10.1145/359576.359579 · https://amturing.acm.org/award_winners/backus_0703524.cfm (403, 인용 문구는 아래 2차로 확인) · https://www.computer.org/profiles/john-backus · https://en.wikipedia.org/wiki/John_Backus (2차)

## 2. 선언형 = "무엇", 명령형 = "어떻게"

- **판정**: **완화 필요** ("흔히" 붙이기 권장)
- **근거**: 단일 표준 정의 없음. MDN에는 용어집 항목 자체가 없음(404). Wikipedia(2차, Sebesta 교재 인용)는 선언형을 "제어 흐름을 다 기술하지 않고 계산의 논리를 표현"하는 패러다임으로, 무엇(what)을 기술하고 어떻게(how)는 구현에 맡긴다고 설명. 명령형은 알고리즘을 명시적 단계로 구현. 외부 링크에 Robert Harper의 "What, If Anything, Is A Declarative Language?"가 있을 만큼 경계 논쟁이 있음
- **권장 문구**: "선언형은 흔히 '어떻게'보다 '무엇을' 원하는지 적는 방식이라고 해요. 명령형은 상태를 바꿔 가며 단계를 하나하나 지시하고요."
- **출처**: https://en.wikipedia.org/wiki/Declarative_programming (2차)

## 3. 함수형 ⊂ 선언형, SQL·HTML은 선언형이지만 함수형 아님

- **판정**: **완화 필요**
- **근거**: Wikipedia(2차)는 선언형의 하위 패러다임으로 함수형·논리·제약 프로그래밍 등을 나열 → "함수형은 선언형의 한 갈래"는 통용되는 분류. 다만 같은 글이 순수 함수형 언어도 효과를 단계로 기술하는 수단을 둔다고 적고, 하이브리드 언어(Makefile 등)도 언급 — 분류가 절대적이지 않음. 실제로 JavaScript 같은 언어는 다중 패러다임. SQL·HTML을 선언형의 대표 예로 드는 것은 널리 쓰이는 설명이나, SQL도 절차형 확장(저장 프로시저 등)이 있음
- **권장 문구**: "함수형은 보통 선언형의 한 갈래로 분류해요. 반대로 SQL이나 HTML처럼 선언형이지만 함수형이라 부르지 않는 것도 있죠."
- **출처**: https://en.wikipedia.org/wiki/Declarative_programming (2차)

## 4. 순수 함수 · 부수 효과 · 일급 함수 · 고차 함수

- **판정**: 정의 자체는 **맞음**. 단 "MDN 용어집" 출처 표기는 **고쳐야 함**(Pure function·Side effect·Higher-order function 항목 없음)
- **근거**
  - 순수 함수(2차, Wikipedia): 같은 인자에 같은 값 반환 + 부수 효과 없음 — 두 조건 모두 필요
  - MDN Glossary "First-class function"(1차): 함수를 다른 변수처럼 취급 — 인자로 전달, 반환, 변수에 대입 가능
  - 같은 MDN 페이지 Note: 함수를 반환하거나 함수를 인자로 받는 함수를 *higher-order function*이라 부름 → 고차 함수의 1차 출처로 사용 가능
  - MDN `reduce`(1차): reduce를 함수형 프로그래밍의 핵심 개념으로 소개하고 `reduce`를 "higher-order function"이라 부름
- **권장**: 화면 출처 칩은 "MDN: First-class function"(일급·고차 함수용)으로, 순수 함수는 출처 칩 없이 설명하거나 2차 출처 사용
- **출처**: https://developer.mozilla.org/en-US/docs/Glossary/First-class_Function · https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/reduce · https://en.wikipedia.org/wiki/Pure_function (2차)

## 5. `const`는 재할당만 막고 배열 내용 변경은 못 막음

- **판정**: **맞음**
- **근거**: MDN — 대입 연산자로 재할당할 수 없지만, 값이 객체이면 속성 추가·수정·삭제는 가능. 배열도 객체이므로 `push`가 됨
- **출처**: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const

## 6. `sort` / `toSorted` / 스프레드

- **판정**: **맞음** (지원 버전 표기만 주의)
- **근거**
  - `sort`: MDN — 제자리(in place) 정렬 후 같은 배열의 참조를 반환, 복사본을 만들지 않음. 명세 23.1.3.30도 `obj`에 다시 써 넣고 `obj` 반환. Node에서 `a.sort() === a` → `true` 확인
  - `toSorted`: MDN — `sort()`의 복사 버전, 새 배열 반환. 명세 23.1.3.34는 `ArrayCreate`로 새 배열 `A`를 만들어 반환. Node에서 원본 `[3,1,2]` 그대로 확인
  - ES2023: tc39 finished-proposals에 "Change Array by Copy" 발행 연도 **2023**. ECMAScript 2023 명세에 `toSorted` 수록 확인
  - 지원: MDN BCD — Node.js `20.0.0`, Chrome `110`. Node 20 변경 로그에 V8 **11.3** (요청서의 "V8 11.0"은 부정확 → 11.3). MDN Baseline: 2023년 7월부터 브라우저 전반 지원
  - 스프레드: MDN — `[...arr]`은 **얕은 복사**, 요소는 복사되지 않고 그대로(한 단계만 복사)
- **권장 문구**(필요 시): "투소티드는 ES2023에 추가됐고, Node 20부터 쓸 수 있어요." · 스프레드는 "새 배열을 만든다(얕은 복사)"로
- **출처**: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort · https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/toSorted · https://tc39.es/ecma262/2023/#sec-array.prototype.tosorted · https://github.com/tc39/proposal-change-array-by-copy · https://github.com/mdn/browser-compat-data/blob/main/javascript/builtins/Array.json · https://github.com/nodejs/node/blob/main/doc/changelogs/CHANGELOG_V20.md · https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Spread_syntax

## 7. `filter`/`map`/`reduce`는 원본을 바꾸지 않음 (MDN 분류)

- **판정**: **맞음**, 단 `reduce`는 "새 배열"이 아니라 "하나의 값"을 반환
- **근거**: MDN Array "Copying methods and mutating methods" 절
  - 새 배열을 만드는(복사) 메서드: `concat`, `filter`, `flat`, `flatMap`, `map`, `slice`, `splice`(제거 요소 배열) / `toReversed`, `toSorted`, `toSpliced`, `with`
  - 원본을 바꾸는(변경) 메서드 표: `push`(대안 `concat`), `sort`(대안 `toSorted`), `pop`, `shift`, `unshift`, `reverse`, `splice`, `fill`, `copyWithin`
  - `reduce`는 위 목록에 없는 반복(iterative) 메서드: 콜백을 돌려 **단일 값**으로 누적. 메서드 자체는 배열을 바꾸지 않지만, 콜백이 원본을 건드리면 바뀔 수 있음
  - 복사는 항상 얕음: 요소가 객체이면 참조만 복사됨
- **권장 문구**: "필터와 맵은 새 배열을, 리듀스는 값 하나를 돌려줄 뿐, 원래 배열은 그대로예요."
- **출처**: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array#copying_methods_and_mutating_methods · https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/reduce

## 8. 체이닝은 배열을 여러 번 돌고 중간 배열을 만든다

- **판정**: **맞음(명세상 동작)**, 성능 단정은 **완화 필요**
- **근거**: 명세상 `filter`·`map`은 호출마다 새 배열을 만들고(MDN 위 절: 새 배열을 생성) 각자 전체를 순회하므로, `filter().map().reduce()`는 3번 순회·중간 배열 2개. 다만 "느리다"는 공식 출처가 없고 엔진 최적화·데이터 크기에 따라 다름. MDN `reduce` 페이지는 가독성과의 트레이드오프를 따지라고 권함
- **권장 문구**: "체이닝은 단계마다 배열을 한 번씩 돌고 중간 배열도 만들어요. 보통은 문제없지만, 아주 큰 데이터라면 한 번에 도는 방법도 고려해요."
- **출처**: 위 MDN Array 절 · https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/reduce

## 9. 0.9 곱셈 부동소수점

- **판정**: **맞음** (예제 안전)
- **근거**: Node v24.11.1 실행 결과 `12000*0.9` → `10800`(`=== 10800` true), `15000*0.9` → `13500`(`=== 13500` true). 대조용 `0.1+0.2` → `0.30000000000000004`. MDN `Number`·명세 4.4.23: JS 숫자는 IEEE 754 배정밀도 64비트, 유효숫자 약 15~17자리 넘으면 반올림 발생 → 다른 금액·비율로 바꾸면 반드시 다시 실행 확인
- **출처**: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number · https://tc39.es/ecma262/2023/#sec-terms-and-definitions-number-value

---

## 대본에서 꼭 바꿀 것 요약

1. "함수형을 널리 알렸다" → "함수형 프로그래밍에 대한 관심을 크게 높였다". 튜링상 자체는 FORTRAN·BNF 공로임을 혼동하지 않게
2. 선언형/명령형 정의, "함수형 ⊂ 선언형"에 "흔히/보통" 붙이기
3. 순수 함수·부수 효과·고차 함수의 출처를 "MDN 용어집"으로 표기하지 말 것(항목 없음). 일급/고차 함수는 MDN First-class function 페이지 사용 가능
4. `reduce`는 "새 배열"이 아니라 "값 하나" 반환으로 말하기
5. `toSorted` 지원: Node 20+ (V8 11.3, "11.0" 아님)
