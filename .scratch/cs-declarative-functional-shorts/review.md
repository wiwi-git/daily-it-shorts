# 내용 검토: 선언형과 함수형 프로그래밍 (cs-declarative-functional-shorts)

검토일: 2026-12-11 · 대상: `script.json`, `build.py`(화면), `examples.txt`(Node v24.11.1 실행 결과)
기준: MDN · ECMAScript 명세 · Node.js 문서(1차). 1차 문서가 없는 항목만 2차 출처로 표시함.

## 먼저 확인된 것 (문제 없음)

- 나레이션 숫자가 실행 결과와 모두 같다: 24300(명령형·선언형·조합), 10800/21600, 10800/10800, 4/5/5, `true`·`[ 12000, 15000 ]`, sort/toSorted 출력
- research.md 권고 반영 확인: Backus "관심을 크게 높였어요", 정의에 "흔히/보통", reduce를 "새 배열"이라 하지 않음("리듀스로 더해요"), 출처 칩에 "MDN 용어집" 없음
- 용어: "부수 효과"만 쓰고 "부작용" 없음. "클로저"라는 말 없음. 다른 편 언급·다음 편 예고 없음 → 독립 편 조건 충족
- `const`는 다시 대입만 막는다 — MDN과 일치. `sort`는 원본을 바꾸고 `toSorted`는 새 배열 — MDN·명세와 일치
- 일급 함수("값처럼 넘기고 돌려받는다")·고차 함수("함수를 받거나 돌려주는 함수") — MDN First-class function 정의·Note와 일치
- `for...of` 명령형 대표 예시: **적절함**. 반복자를 쓰긴 하지만 반복 제어를 직접 쓰고, 누적 변수 `total`을 문장으로 바꿔 가는 전형적인 명령형 코드다. 인덱스 `for (let i…)`보다 짧아 33자 제한에도 맞는다. 바꿀 필요 없음
- SQL·HTML 칩: **대체로 괜찮음**. 둘 다 선언형의 대표 예로 널리 쓰인다. 다만 HTML은 MDN이 "Markup language"로 분류하므로, "프로그래밍 언어"라고 부르지만 않으면 된다(현재 대본은 "대표적인 선언형"이라 문제없음. 아래 참고 항목 참조)

## 지적 사항

| # | 심각도 | 위치 | 내용 | 근거 URL | 제안 문구 |
|---|---|---|---|---|---|
| 1 | 필수 수정 | pure, outro | 순수 함수 정의가 "같은 입력 → 같은 출력" 한 조건으로만 끝난다. pure 나레이션 마지막 "세일은 같은 입력이면 늘 만 팔백. 이게 순수 함수예요"와 outro "순수 함수는 같은 입력에 같은 출력", 화면 EXEC 3번 줄이 모두 그렇다. 순수 함수는 **두 조건**(같은 입력 같은 출력 + 부수 효과 없음)이 다 필요하다. 예: `p => { console.log(p); return p * 0.9; }`는 늘 같은 값을 돌려주지만 순수하지 않다. 용어집 `paradigm.md`도 두 조건으로 정의한다. 입문자가 "출력만 같으면 순수"라고 가져갈 수 있다 | (2차, MDN 항목 없음) https://en.wikipedia.org/wiki/Pure_function | pure 끝: "세일은 바깥을 건드리지 않고, 같은 입력이면 늘 만 팔백. 이게 순수 함수예요." / outro: "순수 함수는 같은 입력에 같은 출력, 부수 효과는 없어요." / EXEC: `"순수 함수: 같은 입력 → 같은 출력\n부수 효과 없음"`(EXEC_SAID "순수"는 그대로) |
| 2 | 권장 | compose | "작은 순수 함수에 이름을 붙여 이어 붙이면 함수 조합"이라고 하면 `isBig → discount → sum`을 서로 이어 붙인 것처럼 들린다. 실제로 이어지는 것은 `filter(isBig)` → `map(discount)` → `reduce(sum)` **단계**이고, 앞 단계의 결과(배열)가 다음 단계의 입력이 된다. `isBig`의 결과(true/false)가 `discount`로 가지는 않는다. 엄밀한 함수 조합은 `f(g(x))`처럼 한 함수의 결과를 다음 함수에 넘기는 것이다 | (2차) https://en.wikipedia.org/wiki/Function_composition_(computer_science) · https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array#copying_methods_and_mutating_methods | "작은 순수 함수에 이름을 붙이고, 필터·맵·리듀스 단계를 이어 붙여요. 앞 단계의 결과가 다음 단계로 넘어가는 함수 조합이에요. 결과는 같은 이만 사천삼백이고, 코드가 문장처럼 읽혀요." |
| 3 | 권장 | hook | 강연은 **1977년 10월 17일**(ACM 연례 학회, 시애틀)에 했고, 논문은 1978년 8월 CACM 21(8)에 실렸다. "1978년 존 배커스의 튜링상 강연"은 강연 연도로 들려 부정확하다. 칩 "(1978)"은 출판 연도로 읽으면 맞다 | https://doi.org/10.1145/359576.359579 · (2차) https://www.cs.tufts.edu/~nr/backus-lecture.html | 나레이션: "1977년 존 배커스의 튜링상 강연이 함수형에 대한 관심을 크게 높였어요." 칩: `John Backus, 튜링상 강연 (1977, 논문 1978)` 또는 칩을 `(1977)`로 |
| 4 | 권장 | declarative → compare / higher | 선언형 예시(filter·map·reduce 체인)가 그대로 함수형의 대표 예이기도 한데, 둘의 관계를 말하지 않는다. "선언형 = 함수형"을 피하려는 영상인데, 같은 코드를 선언형으로 보여 준 뒤 함수형 핵심(고차 함수·조합)에서 다시 같은 체인을 쓰니 입문자가 둘을 같은 것으로 기억할 수 있다 | (2차) https://en.wikipedia.org/wiki/Declarative_programming | compare 끝: "함수형은 보통 이 선언형의 한 갈래예요. 앞의 필터·맵·리듀스 체인이 바로 함수형 스타일이고, 에스큐엘은 선언형이지만 함수형은 아니에요." (화면 note에도 한 줄) |
| 5 | 권장 | trap | 화면에 `toSorted`가 "(ES2023)"만 있고 실행 환경이 없다. 화면 코드를 그대로 따라 치는 시청자가 Node 18 이하에서 실행하면 `TypeError: prices.toSorted is not a function`이 난다. MDN 호환성 표 기준 Node.js 20.0.0부터 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/toSorted · https://tc39.es/ecma262/2023/#sec-array.prototype.tosorted | desc: `원본을 지키려면 <b>toSorted</b> (ES2023 · Node 20+)` |
| 6 | 권장 | pure | "이렇게 함수가 바깥에 남기는 변화를 부수 효과라고 해요. **그래서** 같은 만 이천을 넣어도 … 결과가 달라져요." — 결과가 달라지는 직접 원인은 바뀐 바깥 `total`을 **다시 읽어서**다. 부수 효과가 있다고 반드시 결과가 달라지지는 않는다(#1의 `console.log` 예). 인과를 "부수 효과 → 결과가 달라짐"으로 일반화하지 않게 | (2차) https://en.wikipedia.org/wiki/Pure_function · https://en.wikipedia.org/wiki/Side_effect_(computer_science) | "…부수 효과라고 해요. 게다가 바뀐 토탈을 다시 읽어서, 같은 만 이천을 넣어도 만 팔백, 이만 천육백으로 결과가 달라져요." |
| 7 | 참고 | immutable | 스프레드는 **얕은 복사**다. 숫자 배열이라 이 예제에선 차이가 없지만, "스프레드 = 원본을 완전히 보호"로 기억하면 객체 배열에서 틀린다. 짧게 덧붙일 여유가 있으면 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Spread_syntax | 화면 메모 한 줄: `스프레드는 한 단계만 복사(얕은 복사)` |
| 8 | 참고 | immutable | "콘스트는 다시 대입하는 것만 막거든요" — 값 변경 맥락에서는 맞다. 엄밀히는 재선언도 막고 초기값이 필수다. 지금 문장 유지 가능 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const | (유지) 또는 "콘스트는 변수에 다시 대입하는 것을 막을 뿐, 배열 안은 못 막아요" |
| 9 | 참고 | trap | `sort`는 원본을 바꿀 뿐 아니라 **같은 배열을 돌려준다**(`a.sort() === a`). `const sorted = prices.sort()`로 복사본을 얻었다고 착각하는 실수가 흔하다. 시간이 허락하면 언급 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort | "소트는 원본 자체를 정렬하고, 돌려주는 것도 그 원본이에요." |
| 10 | 참고 | trap | 체인 메모 "배열을 여러 번 돈다"에 중간 배열이 생긴다는 점이 빠졌다. "기본적으로는 읽기 쉬운 쪽"은 완화된 의견이라 괜찮다. 다만 sort 장면 안에 있어 주제가 섞인다 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array#copying_methods_and_mutating_methods · https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/reduce | note: `체인은 단계마다 배열을 돌고 중간 배열을 만든다` |
| 11 | 참고 | hook, declarative | HTML은 MDN이 "Markup language"로 분류한다. 지금은 "선언형"이라고만 해 문제없지만, hook의 중첩 상자(선언형 ⊃ 함수형 · SQL·HTML)가 HTML을 "프로그래밍 패러다임"의 형제처럼 보이게 한다. 바꾸지 않아도 되며, 바꾼다면 "선언형 언어"로 | https://developer.mozilla.org/en-US/docs/Web/HTML | (선택) note: `<b>SQL · HTML</b>도 대표적인 선언형 언어` |
| 12 | 참고 | hook | 화면 desc "어떻게는 언어에 맡긴다" — JS 예제에선 반복을 맡는 것이 언어 문법이 아니라 배열 **메서드**(내장 라이브러리)다. 용어집 정의도 "언어·라이브러리". 나레이션의 "흔히" 완화도 화면에는 없다 | (2차) https://en.wikipedia.org/wiki/Declarative_programming | desc small: `어떻게는 언어·라이브러리에 맡긴다` |
| 13 | 참고 | hook | 나레이션 "계산을 함수의 조합으로 표현해요"가 hook 화면에 없다(중첩 상자에 "함수형"만). "말한 것은 화면에도" 원칙에 약하게 걸린다 | CLAUDE.md 내용·대본 원칙 | `.fn` 칩 아래 작은 글씨: `계산 = 함수의 조합` |
| 14 | 참고 | pure | 용어집은 "화면에는 처음 한 번 `부수 효과(side effect)`"로 정했는데, 화면에서 먼저 나오는 것은 desc의 "부수 효과 없음"이고, 영어 병기는 그 아래 라벨에 있다 | docs/glossary/paradigm.md | desc: `바깥을 바꾸지 않는다 = <b>부수 효과(side effect)</b> 없음`, 라벨에서는 영어 생략 |
| 15 | 참고 | compare | "핵심 세 가지"·화면 "핵심 셋"은 함수형의 특징 전부처럼 들린다. 바로 뒤에 함수 조합도 나온다 | — | "대표적인 핵심 세 가지를 볼게요" |

## 요약

- 필수 수정 1건: 순수 함수 정의에서 "부수 효과 없음" 조건이 빠짐 (pure 나레이션 끝, outro 나레이션·화면)
- 권장 5건: 함수 조합 설명이 부정확함(compose), 강연 연도 1977(hook), 선언형 예시와 함수형의 관계 한 줄(compare), toSorted에 Node 20+ 표기(trap), "그래서" 인과 표현(pure)
- 사실 오류(숫자·API 동작)는 없음. `for...of` 대표성과 SQL·HTML 칩은 지금대로 괜찮음

## 반영 결과 (2026-12-11, 구현자)

| # | 처리 | 바뀐 곳 |
|---|---|---|
| 1 | 반영 | pure 나레이션 끝 "같은 입력에 같은 출력, 부수 효과도 없는 함수가 순수 함수예요", ✓ 라벨 "바깥을 건드리지 않는다". outro 나레이션·목록 3번에 "부수 효과 없음" |
| 2 | 반영 | compose 나레이션 "필터, 맵, 리듀스에 하나씩 넘기면 앞 단계의 결과가 다음 단계로 이어져요", 화면 desc "앞 단계 결과 → 다음 단계로" |
| 3 | 반영 | hook 나레이션 "1977년 … 튜링상 강연", 칩 "John Backus, 튜링상 강연 (1977 · 논문 1978)" |
| 4 | 반영 | compare 나레이션·메모 "filter · map 체인 = 함수형 스타일 / SQL은 선언형이지만 함수형은 아니다" |
| 5 | 반영 | trap 라벨 "toSorted: ES2023 · Node.js 20 이상" (desc에 넣으니 줄바꿈이 어색해 라벨로 옮김) |
| 6 | 반영 | pure "바뀐 토탈이 남아 있어서, 같은 만 이천을 넣어도 …"로 원인을 직접 말함 |
| 7 | 보류 | 숫자 배열이라 예제에선 차이가 없고, 얕은 복사 설명은 길이(2:48)와 범위상 뺐다 |
| 8 | 유지 | 지금 문장 유지 |
| 9 | 반영 | trap 나레이션 "소트는 원본 배열 자체를 정렬하고, 돌려주는 것도 그 원본이에요" |
| 10 | 반영 | trap 메모 "체인은 단계마다 배열을 돌고 중간 배열을 만든다" |
| 11 | 반영 | declarative 메모 "SQL · HTML도 대표적인 선언형 언어" |
| 12 | 반영 | hook desc "어떻게는 언어·라이브러리에 맡긴다" |
| 13 | 반영 | hook 함수형 칩 아래 "계산 = 함수의 조합" |
| 14 | 반영 | pure desc에 "부수 효과(side effect)"를 처음 등장 위치로 옮기고 라벨은 한글만 |
| 15 | 반영 | compare "대표적인 핵심 세 가지" |

반영 후 재빌드 · 재렌더링: check 오류 0건, 자막 공백 0초, 1080×1920 · 오디오 있음 · 2:48.
