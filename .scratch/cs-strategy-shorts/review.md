# 내용 검토: cs-strategy-shorts (전략 패턴)

검토일: 2026-12-02 · 대상: `script.json`, `build.py`(화면·EXEC), `examples.txt`, `.scratch/cs-strategy-shorts/spec.md`
실행 확인 환경: Node.js v24.11.1 (scratch 폴더에서 `examples.txt`의 예제 7개를 다시 실행)

## 참고한 출처

- GoF 책 HTML판 Strategy — https://people.csail.mit.edu/addy/pattern/pat5i.htm (Intent · Applicability · Participants · Collaborations · Consequences)
- GoF 책 HTML판 Behavioral Patterns 도입 — https://people.csail.mit.edu/addy/pattern/chap5-0.htm , 장 목록 https://people.csail.mit.edu/addy/pattern/ (`pat5a`~`pat5k` 11개)
- 출판 정보 — InformIT https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780201633610 (팩토리 편 review와 같은 페이지), Wikipedia https://en.wikipedia.org/wiki/Design_Patterns (1994-10-21 출간·판권 1995, 저자 4명, 생성 5 · 구조 7 · 행위 11 = 23)
- MDN `Array.prototype.sort` — https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort

## 요약

| 심각도 | 건수 |
|---|---|
| 오류 | 0 |
| 오해 소지 | 1 |
| 개선 제안 | 3 |

- 사실이 틀린 곳은 찾지 못했다. 정의·분류·출간 정보·`sort` 설명·비교 표 모두 근거와 맞다.
- 화면 코드와 `examples.txt`는 일치하고, 다시 실행한 결과도 7개 모두 기대 출력과 같다. 나레이션 숫자(5만 → 4만 5천 / 4만 7천 / 3만 5천 / 4만, `[ 1, 2, 3 ]`)도 실제 출력과 맞다. 코드 최장 줄 32자.

---

## 지적 사항

### 1. [오해 소지] together에서 `if` 분기가 다시 나온다

- **위치**: `together` 화면 `createDiscount`의 `if (type === 'member') … if (type === 'coupon')`, 나레이션 "심플 팩토리인 크리에이트 디스카운트가 타입을 보고 전략 객체를 골라 만들고"
- **문제**: problem 장면이 "할인마다 if"를 문제로 내세웠는데, 마지막 해결 장면에서 같은 모양의 분기가 다시 보인다. 또 add 장면에서 추가한 `SaleDiscount`가 팩토리에는 없어서, 세일을 쓰려면 `createDiscount`를 고쳐야 한다는 것이 화면에 그대로 드러난다. 입문자는 "결국 if로 돌아온 것 아닌가?"라고 느낄 수 있다. 실제로 달라진 점은 (1) 분기가 계산(`pay`)이 아니라 **고르는 곳 한 곳**에만 남고, (2) `Order`는 여전히 0줄 수정이라는 것인데, 나레이션이 이를 말하지 않는다.
- **근거**: GoF Strategy Consequences "Clients must be aware of different Strategies": "a client must understand how Strategies differ before it can select the appropriate one" — 누군가는 전략을 골라야 하고, 그 일을 맡는 곳이 팩토리다. Collaborations: "Clients usually create and pass a ConcreteStrategy object to the context".
- **수정 제안**: together 나레이션 끝을 "…오더는 받은 전략으로 계산만 해요. 분기는 고르는 곳 한 곳에만 남고, 오더는 그대로예요. 고르고 만드는 건 팩토리, 받아서 계산하는 건 전략이에요."로 바꾼다(화면 `.roles` 그대로). 이 한 문장이 spec에서 미정이던 "전략 패턴의 대가(쓰는 쪽이 어떤 전략이 있는지 알아야 한다)"도 자연스럽게 짚는다.

### 2. [개선 제안] 공통 인터페이스(`apply`라는 같은 이름)가 왜 중요한지

- **위치**: `strategy` 나레이션 "멤버 디스카운트와 쿠폰 디스카운트는 둘 다 어플라이 메서드로 금액을 계산해요. 이렇게 바꿔 끼울 방법 하나하나가 전략이에요."
- **문제**: GoF에서 Strategy는 "declares an interface common to all supported algorithms"이고, 각 할인은 ConcreteStrategy다. 자바스크립트 코드엔 인터페이스가 없으니 "같은 이름의 메서드를 가진다"는 약속이 그 역할을 한다. 지금 문장도 틀리지 않지만, 바꿔 끼울 수 있는 **이유**(이름이 같다)가 한 단어만 더하면 드러난다. GLOSSARY "전략"(바꿔 끼울 수 있는 알고리즘 하나)과는 맞으므로 용어는 그대로 둔다.
- **근거**: pat5i.htm Participants — Strategy: "declares an interface common to all supported algorithms." · ConcreteStrategy: "implements the algorithm using the Strategy interface."
- **수정 제안**: "…둘 다 **같은 이름의** 어플라이 메서드로 금액을 계산해요." (화면 수정 없음)

### 3. [개선 제안] func의 화살표 함수 매개변수 `p`

- **위치**: `func` 화면 `const p = discount(price);` 와 `pay(50000, p => p - 10000);`
- **문제**: 같은 화면에서 `p`가 "할인된 금액"(`pay` 안)과 "넘겨받는 정가"(화살표 함수)를 함께 뜻한다. 스코프가 달라 동작은 맞지만, 입문자는 두 `p`가 같은 것으로 읽을 수 있다.
- **수정 제안**: 마지막 줄을 `pay(50000, x => x - 10000);`(27자)로 바꾼다. 출력은 그대로 `키보드: 40000원`.

### 4. [개선 제안] compare "고르는 때" 칸 — "가능"으로 완화

- **위치**: `compare` 표 "고르는 때: 보통 만들 때 한 번 / 실행 중에도 교체", 나레이션 "전략은 실행 중에도 바꿀 수 있죠"
- **문제**: 나레이션은 "바꿀 수 있죠"(가능)인데, 표의 "실행 중에도 교체"는 늘 교체하는 것처럼 읽힐 수 있다. 실제로 전략도 보통은 컨텍스트를 만들 때(생성자) 한 번 넣는다(이 영상의 `new Order(50000, d)`도 그렇다). 주장 자체는 GoF와 맞다.
- **근거**: chap5-0.htm "Strategy makes it easy to specify and change the algorithm an object uses." · pat5i.htm Consequences "Alternative to subclassing": 상속으로 하면 "you can't vary the algorithm dynamically".
- **수정 제안**: 표 오른쪽 칸을 "실행 중에도 교체 가능"으로 바꾼다(나레이션 그대로).

---

## 확인된 사실

| 영상의 주장 (장면) | 판정 | 근거 |
|---|---|---|
| 1994년 GoF 『Design Patterns』, 23개 패턴 (hook) | 맞음. 1994-10 출간(판권 1995), 저자 4명 | InformIT · Wikipedia(위 URL) |
| 정의: 같은 일을 하는 여러 알고리즘을 각각 감싸 서로 바꿔 쓸 수 있게 (hook) | 맞음(충실한 풀이) | pat5i.htm Intent: "Define a family of algorithms, encapsulate each one, and make them interchangeable." |
| 행위 패턴 = 객체들이 일을 어떻게 나눌지 다룸, 전략은 행위 패턴 (hook) | 맞음. 행위 패턴 11개 중 하나(`pat5i`) | chap5-0.htm: "Behavioral patterns are concerned with algorithms and the assignment of responsibilities between objects." |
| 싱글톤·팩토리 메서드·추상 팩토리 = 생성 패턴 (hook 표) | 맞음 | Wikipedia Design Patterns(생성 5개) |
| if 분기가 늘면 `Order`를 고쳐야 한다 (problem) | 맞음 | pat5i.htm Applicability: "a class defines many behaviors, and these appear as multiple conditional statements in its operations" · Consequences "Eliminating conditional statements" |
| 전략을 쓰는 쪽 = 컨텍스트, 어떤 할인인지 모름 (strategy) | 맞음. GLOSSARY "컨텍스트"와 일치 | pat5i.htm Participants Context: "is configured with a ConcreteStrategy object" · Collaborations: "A context forwards requests from its clients to its strategy." |
| 세일 추가 시 `Order` 0줄 수정, 개방-폐쇄 원칙 (add) | 맞음. add 예제는 strategy와 같은 `STRATS`를 `pre`로 쓰고 `SaleDiscount`만 더함. 풀이는 GLOSSARY와 일치 | `build.py` `add_scene` · 직접 실행 |
| 같은 객체에서 전략 교체 45000 → 47000 (swap) | 맞음. `setDiscount`는 swap 화면에 보여 줌(나레이션에서 말한 메서드가 화면에 있음) | 직접 실행 |
| `sort`에 비교 함수를 넘기는 것도 "같은 모양" (func) | 맞음. "구현이 전략 패턴"이라고 단정하지 않음(spec 주의 사항 준수) | MDN: compareFn "A function that determines the order of the elements" · `(a, b) => a - b` 오름차순. 비교 함수 없이 `[10, 9, 1].sort()`는 `[ 1, 10, 9 ]`(문자열 비교) — 비교 방법이 바꿔 끼울 대상이라는 점이 실제로 드러남 |
| 팩토리 = 생성/만들 클래스/새 객체, 전략 = 행위/할 방법/일의 결과 (compare) | 맞음. "보통 만들 때 한 번"도 완화 표현으로 적절(표현은 지적 4) | GoF 분류 · pat5i.htm Intent |
| `createDiscount`를 "심플 팩토리"로 부름 (together) | GLOSSARY 규칙과 일치(단독 "팩토리 패턴" 아님) | GLOSSARY "심플 팩토리" |
| 화면 코드 = 실제 실행 코드 | 일치. `// 생성자: …`, `// CouponDiscount: price - 3000`, `// …` 주석 자리는 실행 때 실제 코드로 채워짐 | `examples.txt` 7개 재실행, 모두 기대 출력과 같음 |

## 근거 미확보 의견

- compare 표의 "팩토리 패턴 = 생성 패턴"은 세 가지 통칭(심플 팩토리는 GoF 23개에 없음)에 분류를 붙인 것이라 엄밀하지는 않지만, 팩토리 편과 같은 관용 용법이고 GLOSSARY 정의와도 어긋나지 않아 그대로 둬도 된다.
- spec은 "회원 할인 k1 파랑"이라고 적었지만, 저장소 공통 규칙(`tools/javashorts.py`)은 k1 = 주황이고 영상도 회원 금액을 주황으로 일관되게 칠한다. 영상은 문제없고 spec 문구만 다르다.
