# cs-strategy-shorts 내용 검토 (2차, 독립 검토)

검토 대상: `cs-strategy-shorts/script.json`, `cs-strategy-shorts/build.py`, `cs-strategy-shorts/examples.txt`,
`.scratch/cs-strategy-shorts/youtube.md`, 기준 `.scratch/cs-strategy-shorts/spec.md`, `GLOSSARY.md`.
1차 검토(`review.md`·`report.md`)는 읽지 않았다.

## 참고한 자료 (모두 2026-12-02 조회)

| # | URL | 확인한 내용 |
|---|---|---|
| S1 | https://people.csail.mit.edu/addy/pattern/pat5i.htm (GoF Strategy 원문 사본) | Intent "Define a family of algorithms, encapsulate each one, and make them interchangeable." · Also Known As "Policy" · Applicability 4번째 "a class defines many behaviors, and these appear as multiple conditional statements in its operations" · Participants: Strategy(모든 알고리즘에 공통인 인터페이스 선언), ConcreteStrategy(그 인터페이스로 알고리즘 구현), Context(ConcreteStrategy 객체로 구성되고 Strategy 참조를 유지) · Collaborations "Clients usually create and pass a ConcreteStrategy object to the context" · Consequences 7개(Families of related algorithms / An alternative to subclassing / Strategies eliminate conditional statements / A choice of implementations / Clients must be aware of different Strategies / Communication overhead / Increased number of objects) · 서브클래싱은 "can't vary the algorithm dynamically" |
| S2 | https://people.csail.mit.edu/addy/pattern/chap5-0.htm (GoF 5장 도입) | "Behavioral patterns are concerned with algorithms and the assignment of responsibilities between objects." (행위 패턴은 책 전체에서 11개: 도입부 요약에는 Memento를 뺀 10개가 이름으로 나온다) |
| S3 | https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780201633610 (출판사 Addison-Wesley) | 1994-10-31 출간(판권 연도 1995), 저자 Gamma·Helm·Johnson·Vlissides 4명, 23개 패턴 |
| S4 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort | 제자리 정렬, 같은 배열 참조 반환 · compareFn 반환값 음수면 a가 앞, 양수면 뒤, 0/NaN이면 순서 유지 · 비교 함수가 없으면 문자열로 바꿔 UTF-16 순서 비교 · ES2019부터 안정 정렬 · 원본을 바꾸지 않으려면 `toSorted()` |
| S5 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/Arrow_functions | 매개변수가 하나뿐이면 괄호 생략 가능(`x => x - 10000` 유효) · 식 본문은 그 값을 암묵적으로 반환 |
| S6 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/EPSILON | 이진 부동소수점은 0.1을 정확히 표현할 수 없다(`0.1 + 0.2` → `0.30000000000000004`) |
| S7 | https://nodejs.org/api/util.html | `console.log`가 쓰는 `util.inspect` 예시에서 배열은 `[ 2, 3, 1 ]`처럼 괄호 안쪽에 공백. 출력 형식은 "may change at any time" |
| S8 | https://nodejs.org/en/about/previous-releases | v26 "Lithium" Latest LTS(v26.14.0), v24 "Krypton" LTS(최신 v24.23.0), v25 EOL, v27 Alpha |
| S9 | https://github.com/nodejs/Release | v24: 2026-10-20부터 **Maintenance LTS**, EOL 2028-04-30 · v26: 2026-10-28부터 **Active LTS** · v27부터 연 1회 릴리스, 모든 라인 LTS |
| 로컬 | `node -v` → v24.11.1 | `50000*0.9`=45000, `50000*0.7`=35000 정확 · `[3,1,2].sort((a,b)=>a-b)` → `[ 1, 2, 3 ]` · 1000~100000원(1000원 단위) 중 22개 가격은 `*0.7`이 소수 오차(예: 11000 → `7699.999999999999`) |

클래스·생성자·메서드·`this`·템플릿 리터럴은 ES2015 기본 문법이고 화면 코드는 모두 MDN 설명대로 쓰였다. 실행 결과(examples.txt)와 나레이션 숫자(5만 → 4만 5천 / 4만 7천 / 3만 5천 / 4만, `[ 1, 2, 3 ]`)는 전부 일치한다. 화면 코드 줄은 모두 33자 이하(최장 32자).

## [오류]

없음. 정의·분류·출간 사실·자바스크립트 동작·실행 결과에서 사실과 다른 내용을 찾지 못했다.

- hook의 정의는 GoF Intent(S1)를 정확히 옮겼고, "1994년 갱 오브 포", "생성 패턴이 아니라 … 행위 패턴"도 S2·S3와 맞다.
- `sort`는 제자리 정렬이라 `nums.sort(...)` 뒤에 `console.log(nums)`를 찍는 코드가 맞다(S4). 출력 `[ 1, 2, 3 ]`도 현재 Node 형식(S7)과 같다.

## [오해 소지]

### 1. problem — "이프로"가 "2프로(2%)"로 들린다
- 인용: "오더의 페이는 할인 종류를 받아서, **이프로** 회원이면 10퍼센트, 쿠폰이면 3천 원을 빼요."
- 이유: 한국어에서 "이프로"는 "2%"를 뜻하는 흔한 구어다. 바로 뒤에 "10퍼센트"가 나오므로 "2% 회원이면 10%"처럼 들려 할인 조건으로 오해할 수 있다. 자막도 같은 글자라 화면으로도 풀리지 않는다.
- 수정(나레이션): "오더의 페이는 할인 종류를 받아서, **이프 문으로** 회원이면 10퍼센트, 쿠폰이면 3천 원을 빼요."

### 2. strategy — "같은 오더로"는 같은 객체로 들린다
- 인용: "**같은 오더로** 4만 5천 원과 4만 7천 원이 나오죠."
- 이유: 화면 코드는 `new Order(...)`를 두 번 불러 **서로 다른 두 객체**를 만든다. 바로 다음 swap 장면이 "같은 오더 객체에 …"를 핵심으로 내세우므로, 여기서 "같은 오더"라고 하면 두 장면의 차이(클래스는 그대로 vs 객체도 그대로)가 흐려진다.
- 수정(나레이션): "**오더 코드는 그대로인데** 4만 5천 원과 4만 7천 원이 나오죠."

### 3. strategy — CouponDiscount의 apply가 화면에 없다
- 인용(나레이션): "멤버 디스카운트와 쿠폰 디스카운트는 **둘 다 같은 이름의 어플라이 메서드로** 금액을 계산해요."
- 화면: `// CouponDiscount: price - 3000`
- 이유: 핵심 주장(두 전략이 같은 이름의 메서드를 가진다 = GoF의 Strategy 공통 인터페이스, S1)이 쿠폰 쪽에서는 화면에 보이지 않는다. "말한 것은 화면에도 보여준다" 원칙에 걸린다.
- 수정(화면, 31자): `// CouponDiscount도 apply(price)` 로 바꾸거나, 두 줄로 `// CouponDiscount도 apply(price)` / `//   → price - 3000` (20자).

### 4. together — 3단계에서 만든 SaleDiscount가 팩토리에 없다
- 인용(화면): `createDiscount`는 `'member'`·`'coupon'`만 처리. 나레이션 "분기는 고르는 곳 한 곳에만 남고, 오더는 그대로예요."
- 이유: 바로 앞(add)에서 SaleDiscount를 추가했는데 팩토리에는 빠져 있어, 입문자는 "세일은 어떻게 고르지?", "그럼 할인을 추가할 때 결국 이프를 고쳐야 하잖아?"라고 묻게 된다. 실제로 `createDiscount('sale')`은 `undefined`를 돌려주고 `pay()`에서 TypeError가 난다. add 장면의 "기존 코드는 고치지 않는다"(개방-폐쇄 원칙)와도 얼핏 부딪쳐 보인다. 사실 관계는 "고칠 곳이 팩토리 한 곳으로 모인다"이고, 이것을 한 문장으로 말해 주면 두 장면이 자연스럽게 이어진다.
- 수정(나레이션): "… 분기는 고르는 곳 한 곳에만 남고, 오더는 그대로예요. **세일 할인을 고르려면 여기에 이프 한 줄만 더하면 돼요.** 고르고 만드는 건 팩토리, 받아서 계산하는 건 전략이에요."
- 수정(화면, 선택): `.roles` 팩토리 칸 small을 `if 분기는 여기 한 곳` → `할인 추가도 여기 한 곳`.

## [개선]

### 5. strategy — setDiscount가 생략됐다는 표시가 없다
- 화면: `class Order {` / `  // 생성자: price·discount 저장` / pay…
- 이유: 이 장면에서 실행되는 `Order`에는 `setDiscount`가 있지만 화면에는 생략 표시가 없다. swap 장면이 "Order에 있는 메서드 (앞에서 생략)"이라고 말하는데, 앞 장면에서 생략 사실을 본 적이 없어 어긋난다.
- 수정(화면, 30자): `  // 생성자·setDiscount 생략` 또는 두 줄 `  // 생성자: price·discount 저장` / `  // setDiscount (뒤에서)`.

### 6. compare — "결과: 일의 결과"는 반환값이 있는 전략만 해당
- 인용: "결과는 할인된 금액 같은 일의 결과예요." / 표 `일의 결과(할인된 금액)`
- 이유: GoF 원문 예(Compositor, 줄바꿈 배치)처럼 전략은 값을 돌려주지 않고 일을 해 주기만 할 수도 있다(S1). "같은"으로 완화돼 있어 틀린 말은 아니고, 대비용 요약으로는 충분하다. 바꾼다면 다음 정도.
- 수정(선택, 표): `일의 결과` → `일을 한 결과`, 나레이션은 그대로 두어도 된다.

### 7. together — "함께 쓰는 경우가 많아요"는 근거 없는 빈도 주장
- 인용: "둘은 함께 쓰는 경우가 많아요."
- 이유: GoF는 "Clients usually create and pass a ConcreteStrategy object to the context"(S1)라고만 하고, 팩토리와 함께 쓰는 빈도는 말하지 않는다. 흔한 조합이긴 하지만 입문자 대상이라면 단정하지 않는 편이 낫다. 오히려 GoF Consequence "Clients must be aware of different Strategies"(S1)를 팩토리가 덜어 준다는 점이 조합의 근거가 된다.
- 수정(나레이션): "둘은 **함께 쓸 수도 있어요.**" (또는 "둘은 경쟁이 아니라 함께 쓰기 좋아요.")

### 8. youtube.md — Node.js v24.11.1 표기
- 인용: "영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1)"
- 이유: 실제로 이 버전으로 실행했으므로 사실이다. 다만 2026-12-02 기준 v24는 2026-10-20부터 **Maintenance LTS**이고 같은 라인 최신은 v24.23.0, Active LTS는 v26(v26.14.0)이다(S8·S9). 예제는 ES2015 문법과 ES2019 안정 정렬만 써서 버전에 따라 결과가 달라지지 않으므로 고치지 않아도 된다.
- 수정(선택): v26 LTS로 다시 실행해 같은 출력을 확인했다면 "(Node.js v26 LTS)"로 적거나, 지금 표기를 그대로 둔다.

### 9. add·strategy — 다른 가격에서는 소수 오차 (화면 밖, 참고)
- 화면 코드 `price * 0.9`, `price * 0.7`은 50000원에서는 정확히 45000·35000이 나온다(로컬 실행). 하지만 시청자가 가격을 바꿔 따라 하면 11000원에서 `7699.999999999999`처럼 나온다(S6). 영상의 숫자는 틀리지 않으므로 화면은 그대로 둔다.
- 수정(선택): 고정 댓글이나 설명에 "다른 가격으로 해 보면 소수 오차가 생길 수 있어요(부동소수점)" 정도. 코드를 바꾸려면 `return price * 7 / 10;` (22자) 형태가 정수 결과에서는 오차가 없다.

## 용어(GLOSSARY) 대조

문제 없음. 스트래티지는 첫 한 번만 덧붙였고("영어로는 스트래티지 패턴"), 컨텍스트는 "전략을 쓰는 쪽, 오더를 컨텍스트라고 해요"로 처음 풀어 썼다. 개방 폐쇄 원칙(나레이션)·개방-폐쇄 원칙(화면), 심플 팩토리, 팩토리 메서드, 팩토리 패턴(통칭), 행위 패턴 모두 사전 표기와 같고 _Avoid_ 표기(행동 패턴, 정책 패턴, 단순 팩토리, OCP 단독 등)는 쓰이지 않았다.

## 나레이션 ↔ 화면, 숫자 대조

- 숫자: 모든 나레이션 금액이 examples.txt의 실제 출력과 같다.
- 말로만 나오는 것: 위 3번(CouponDiscount의 apply) 하나. 나머지(오더·페이·셋 디스카운트·소트·크리에이트 디스카운트·개방 폐쇄 원칙)는 모두 화면에 있다.
- youtube.md 설명: 장면 순서·용어·결과가 영상과 일치하고 꺾쇠(< >)가 없다. 제목 끝 `#shorts` 형식도 맞다.
