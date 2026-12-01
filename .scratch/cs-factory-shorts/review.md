# 내용 검토: cs-factory-shorts (팩토리 패턴)

검토일: 2026-12-01 · 대상: `script.json`, `build.py`(화면·EXEC), `examples.txt`, `.scratch/cs-factory-shorts/spec.md`
실행 확인 환경: Node.js v24.11.1 (저장소 밖 scratch 폴더에서 `examples.txt`의 예제 7개를 다시 실행)

## 요약

| 심각도 | 건수 |
|---|---|
| 오류 | 0 |
| 오해 소지 | 2 |
| 개선 제안 | 4 |

- 사실이 틀린 곳은 찾지 못했다. GoF 사실(1994·4명·23개·생성 패턴), 두 GoF 정의의 우리말 풀이, 추상 팩토리의 한계("모든 키트 수정"), 자바스크립트 설명(클래스도 값, `new notis['sms']()`, `extends`)은 모두 근거와 맞다.
- 화면 코드와 `examples.txt`는 일치하고, 다시 실행한 결과도 7개 모두 같다(problem `메일: 주문 완료 / 배송 시작 / 환불 완료`, simple·객체 맵 `문자: 주문 완료`, method `메일: 키보드 주문 완료 / 문자: 마우스 주문 완료`, add `푸시: 모니터 주문 완료`, mix `문자: <b>주문 완료</b>`, abstract `메일: <b>주문 완료</b> / 문자: 주문 완료`).
- 나레이션 문장("문자에 에이치티엠엘 태그가 그대로 찍혀요", "샵은 한 줄도 안 고쳤어요", "같은 오더로 메일과 문자가 나가요")도 실제 출력·화면 코드와 맞다.
- 고칠 만한 곳은 두 가지 흐름이다: (1) problem 장면이 내세운 문제("문자로 바꾸려면 세 곳 수정")를 뒤 장면의 코드가 실제로 풀지 않는다, (2) "기존 코드는 그대로"가 `Shop`보다 넓게 들린다. 나머지는 단정 완화·용어 정확도.

---

## 지적 사항

### 1. [오해 소지] problem의 "문자로 바꾸려면 세 곳 수정"을 뒤 장면이 풀지 않는다

- **위치**: `problem` 나레이션 "알림을 문자로 바꾸려면 이 세 곳을 모두 고쳐야 하죠", 화면 desc "알림을 문자로 바꾸려면 **세 곳**을 모두 고쳐야 한다", `.warn` "문자로 바꾸려면 3곳 수정" → `simple` 나레이션 "이제 만드는 곳이 한 곳이에요"
- **문제**: 시청자는 "심플 팩토리를 쓰면 문자로 바꿀 때 한 곳만 고치면 된다"로 이어 듣는다. 그런데 화면의 심플 팩토리는 **호출하는 쪽이 타입을 넘긴다**(`createNoti('sms')`). 주문·배송·환불 세 곳이 `createNoti('email')`을 부르고 있다면, 문자로 바꿀 때 여전히 세 곳의 `'email'`을 고쳐야 한다. 팩토리 메서드도 마찬가지로 호출하는 쪽이 `new EmailShop()`을 고른다. 즉 화면 코드가 줄여 주는 것은 "`new`(클래스 이름을 아는 곳)가 흩어진 것"이지, "알림 종류를 바꾸는 수정 횟수"가 아니다. 나레이션 "만드는 곳이 한 곳"은 정확하지만, 앞의 문제 제기와 짝이 맞지 않는다.
- **근거**: 영상 자체 코드(`build.py` `SIMPLE`·`METHOD`, `examples.txt` [2]·[3]) — 타입·하위 클래스를 고르는 일은 호출하는 쪽에 남아 있다. refactoring.guru "Factory Comparison" — https://refactoring.guru/design-patterns/factory-comparison : 심플 팩토리는 "one creation method with a large conditional"이 어떤 클래스를 만들지 고르는 것. 즉 줄어드는 것은 "클래스를 고르고 `new`하는 코드"의 위치다.
- **수정 제안**: 문제를 "만드는 코드가 흩어져 있다"로 맞춘다.
  - 나레이션: "그런데 주문, 배송, 환불 코드마다 뉴 메일이 직접 박혀 있어요. 만드는 방식이 바뀌면 이 세 곳을 모두 고쳐야 하죠."
  - 화면 desc: "<b>new Email()</b>이 세 곳에 흩어져 있다", `.warn`: "만드는 코드가<br/><b>3곳에 흩어짐</b>"
  - (대안) 문자 전환 예를 살리고 싶다면, simple 장면에서 "타입을 한 곳(설정)에서 정하면 한 곳만 바꾸면 돼요"를 보여 줘야 하는데 코드가 늘어나므로 권하지 않는다.

### 2. [오해 소지] "종류를 추가해도 기존 코드는 그대로예요"

- **위치**: `outro` 나레이션 "팩토리 메서드는 하위 클래스가 정해서, 종류를 추가해도 기존 코드는 그대로예요", 정리 목록 EXEC[2] "→ 추가해도 기존 코드 그대로", `add` 나레이션 "푸시 샵 하나만 새로 만들면 끝이에요"
- **문제**: add 장면이 보여 주는 사실은 "`Shop`(상위 클래스)은 0줄 수정"이고, 이것은 정확하다. 하지만 푸시를 실제로 쓰려면 누군가 `new PushShop()`을 골라야 한다(화면 마지막 줄도 새로 쓴 호출이다). 실제 앱에서 어떤 `Shop`을 만들지 고르는 곳이 있다면 그곳은 고쳐야 한다 — 팩토리 메서드는 "선택"을 없애는 게 아니라 `Shop` 바깥(클라이언트)으로 옮긴다. "기존 코드는 그대로"·"하나만 만들면 끝"은 이 부분까지 0줄인 것처럼 들린다. add 장면 화면(`Shop 수정 0줄`, "Shop은 한 줄도 고치지 않는다")은 범위를 정확히 말하고 있어서, 나레이션·정리만 화면보다 넓다.
- **근거**: GoF Factory Method "Consequences" — https://people.csail.mit.edu/addy/pattern/pat3c.htm : "clients might have to subclass the Creator class just to create a particular ConcreteProduct object" — 새 종류를 쓰려면 클라이언트가 새 Creator 하위 클래스를 만들고 고른다. Robert C. Martin, "The Open-Closed Principle"(2014) — https://blog.cleancoder.com/uncle-bob/2014/05/12/TheOpenClosedPrinciple.html : "The system doesn't know about the plugins." — 닫혀 있는 것은 기존 시스템(여기서는 `Shop`)이다.
- **수정 제안**
  - outro 나레이션: "팩토리 메서드는 하위 클래스가 정해서, 종류를 추가해도 샵은 그대로예요." (`EXEC_SAID` "메서드는"은 그대로)
  - EXEC[2]: `"팩토리 메서드: 하위 클래스가 정함\n→ 추가해도 Shop은 그대로"` (둘째 줄 16자)
  - add 나레이션: "푸시 샵 하나만 새로 만들면 돼요. 샵은 한 줄도 안 고쳤어요." ("끝이에요" → "돼요")

### 3. [개선 제안] 상위 클래스가 `createNoti`를 "정하는" 모습이 화면에 없고, "재정의"가 문자 그대로는 아니다

- **위치**: `method` 나레이션 "객체를 만드는 메서드는 상위 클래스가 정하고…", "메일 샵과 문자 샵이 크리에이트 노티를 각자 재정의해서", 화면 `SHOP` 코드
- **문제**: 화면의 `Shop`은 `createNoti()`를 **선언하지 않고** `this.createNoti()`를 부르기만 한다. 그래서 `EmailShop`·`SmsShop`은 상위 메서드를 재정의(override)하는 것이 아니라 처음 정의하는 것이다. 또 `new Shop().order()`를 부르면 `TypeError: this.createNoti is not a function`이 난다(직접 실행해 확인). GoF에서는 상위 클래스(Creator)가 팩토리 메서드를 **선언**하거나 기본 구현을 둔다. 자바스크립트엔 추상 메서드 문법이 없으니 지금 코드도 동작은 맞지만, 정의 문장("상위 클래스가 정하고")과 "재정의"라는 말이 코드와 정확히 맞지 않는다.
- **근거**
  - GoF Factory Method — https://people.csail.mit.edu/addy/pattern/pat3c.htm "Intent": "Define an interface for creating an object, but let subclasses decide which class to instantiate." · "Implementation": "Creator may also define a default implementation of the factory method…"
  - MDN Classes — https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes : `extends`로 만든 `Dog`가 상위의 `speak()`를 다시 정의하는 예(상위에 메서드가 있어야 재정의가 성립).
- **수정 제안**(둘 중 하나)
  - (권장, 화면 수정 없음) 나레이션 "메일 샵과 문자 샵이 크리에이트 노티를 각자 **구현해서**, 같은 오더로 메일과 문자가 나가요." 정의 문장은 GoF 풀이라 그대로 둔다.
  - (화면까지) `Shop`에 한 줄 `  createNoti() { throw Error(); }`(33자) 또는 `  createNoti() {} // 하위가 구현`(27자)를 넣는다. method는 가장 빽빽한 장면이므로 넘침을 다시 확인하고, `mark=(2, 7, 8)` 줄 번호와 add 장면 `pre`(SHOP 공유)도 함께 바뀐다.

### 4. [개선 제안] 심플 팩토리 = "이프로 고른다"와 객체 맵

- **위치**: `simple` 나레이션 "…객체에 담아 두고 이름으로 꺼내 만들 수도 있어요. 다만 종류가 늘 때마다 이 함수를 고쳐야 해요.", `compare` "심플 팩토리는 이프로 고르고", `outro`·EXEC[1] "심플 팩토리: if로 고름", compare 표 "if 분기로 고름"
- **문제**: simple 장면이 바로 "if 없이 객체 맵으로 고를 수 있다"를 보여 준 뒤, 비교·정리는 "심플 팩토리 = if"로 정리한다. 또 객체 맵 설명 직후 "이 함수를 고쳐야 해요"라고 하면, 맵 방식에서는 "함수"가 아니라 "맵"을 고친다는 점이 어긋난다. 틀린 말은 아니지만(if 버전이 대표형), 입문자가 "맵으로 고르면 심플 팩토리가 아니다"로 받아들일 수 있다.
- **근거**: refactoring.guru — https://refactoring.guru/design-patterns/factory-comparison : 심플 팩토리를 "one creation method with a large conditional"로 설명(대표형이 조건 분기인 것은 맞다). 핵심은 "고르는 곳이 한 곳"이다.
- **수정 제안**
  - simple 나레이션 순서를 바꾼다: "…이제 만드는 곳이 한 곳이에요. 다만 종류가 늘 때마다 이 함수를 고쳐야 해요. 자바스크립트에서는 클래스도 값이라, 객체에 담아 두고 이름으로 꺼내 만들 수도 있어요." (한계 문장이 if 버전 바로 뒤에 오게)
  - compare·outro는 "이프로 고르고"를 그대로 둬도 된다. 바꾸려면 "한 곳에서 조건으로 고르고".

### 5. [개선 제안] "종류마다 하위 클래스가 하나씩 늘어나요" — "기본적으로"

- **위치**: `add` 나레이션 "대신 종류마다 하위 클래스가 하나씩 늘어나요", 화면 한계 "종류마다 하위 클래스가 늘어남"
- **문제**: 이 영상의 설계에서는 맞고, GoF도 같은 단점을 든다. 다만 GoF는 "might have to"로 쓰고, 같은 절에서 매개변수로 종류를 받는 변형(parameterized factory methods)을 소개한다(직접 실행해도 `createNoti(type)`을 가진 하나의 `Shop`으로 문자를 보낼 수 있었다). 변형 자체는 스펙상 범위 밖이므로 설명할 필요는 없고, 단정만 피하면 된다.
- **근거**: GoF Factory Method — https://people.csail.mit.edu/addy/pattern/pat3c.htm "Consequences": "clients might have to subclass the Creator class…" · "Implementation" 2: "Another variation on the pattern lets the factory method create multiple kinds of products."
- **수정 제안**: 나레이션 "대신 기본적으로 종류마다 하위 클래스가 하나씩 늘어나요." 화면은 그대로 둬도 된다.

### 6. [개선 제안] 개방-폐쇄 원칙의 풀이

- **위치**: `add` 나레이션 "기능을 더할 때 기존 코드를 고치지 않아도 되는 것, 이걸 개방 폐쇄 원칙이라고 해요.", 화면 좋은 점 "개방-폐쇄 원칙 / 기존 코드는 그대로"
- **문제**: 개방-폐쇄 원칙은 "그렇게 되도록 설계하라"는 **원칙**이다(확장에는 열려 있고 변경에는 닫혀 있어야 한다). 지금 문장은 "고치지 않아도 되는 상태"를 원칙의 이름으로 부른다. 뜻은 통하지만 GLOSSARY 정의("…설계해야 한다는 원칙")와 표현이 다르다. 또 지적 2와 같이 "기존 코드" 대신 화면의 범위(`Shop`)를 쓰면 더 정확하다.
- **근거**: Wikipedia "Open–closed principle" — https://en.wikipedia.org/wiki/Open%E2%80%93closed_principle : "software entities (classes, modules, functions, etc.) should be open for extension, but closed for modification" (Meyer 1988 『Object-Oriented Software Construction』에서 유래, Martin 1996 C++ Report). Robert C. Martin(2014) — https://blog.cleancoder.com/uncle-bob/2014/05/12/TheOpenClosedPrinciple.html : "You should be able to extend the behavior of a system without having to modify that system." · "In 1988 Bertrand Meyer defined…"
- **수정 제안**: "기능을 더할 때 기존 코드는 고치지 않게 설계하라는 것, 이걸 개방 폐쇄 원칙이라고 해요." 화면 좋은 점 둘째 줄 "기존 코드는 그대로" → "Shop은 그대로"(선택).

---

## 확인된 사실

| 주장 (위치) | 판정 | 근거 |
|---|---|---|
| 1994년 GoF 『Design Patterns』, 저자 4명 (hook 화면 출처) | 맞음. 출간 1994-10-31(판권 표기 1995) | 출판사 InformIT — https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780201633610 (Gamma, Helm, Johnson, Vlissides · Published Oct 31, 1994) |
| 23개 패턴 (hook) | 맞음 | 같은 페이지: "these 23 patterns allow designers to create more flexible, elegant…" |
| 팩토리 메서드·추상 팩토리는 GoF 생성 패턴 (hook 표) | 맞음 | GoF 책 HTML판 Creational Patterns 장의 pat3a(Abstract Factory)·pat3c(Factory Method). 생성 5개 목록은 2차 출처 https://en.wikipedia.org/wiki/Design_Patterns (Abstract factory, Builder, Factory method, Prototype, Singleton) |
| 심플 팩토리는 GoF 23개에 없음 (hook, outro, compare) | 맞음. 단, **2차 출처로만 확인**(1차 근거는 "목록에 없음"이라는 부재 확인). 스펙대로 "패턴이 아니다"라고 단정하지 않은 점이 적절 | Wikipedia Design Patterns 패턴 목록에 "Simple factory" 없음 · refactoring.guru Factory Comparison: 심플 팩토리 설명을 GoF가 아닌 『Head First Design Patterns』에 돌림 · Head First 4장이 "programming idiom"이라 부른다는 것은 블로그·강의 노트 재인용으로만 확인(O'Reilly 원문 페이지는 403으로 접근 불가) |
| "팩토리 패턴" = 세 가지를 함께 부르는 통칭 (hook) | 관용 용법과 맞음. 정식 용어가 아니라는 점도 GLOSSARY와 일치 | 2차 출처: refactoring.guru: "Factory" "is an ambiguous term that stands for a function, method or class" |
| 팩토리 메서드 정의: 만드는 메서드는 상위가, 무엇을 만들지는 하위 클래스가 (method) | 맞음(충실한 풀이. 코드와의 차이는 지적 3) | https://people.csail.mit.edu/addy/pattern/pat3c.htm "Intent": "Define an interface for creating an object, but let subclasses decide which class to instantiate." |
| 추상 팩토리 정의: 관련된 객체 묶음을 구체 클래스 지정 없이 만듦 (abstract) | 맞음(충실한 풀이. "or dependent"·"interface를 제공"은 생략했으나 뜻 유지) | https://people.csail.mit.edu/addy/pattern/pat3a.htm "Intent": "Provide an interface for creating families of related or dependent objects without specifying their concrete classes." |
| 짝이 섞이지 않음 · 키트만 바꾸면 묶음 전체가 바뀜 (abstract 좋은 점) | 맞음 | 같은 절 Consequences: "It makes exchanging product families easy" · "It promotes consistency among products" ("use objects from only one family at a time") · Applicability: "a family of related product objects is designed to be used together, and you need to enforce this constraint" |
| 묶음에 새 물건이 생기면 모든 키트를 고쳐야 함 (abstract 한계) | 맞음. GoF 문장과 거의 같다. GoF는 Implementation "Defining extensible factories"(종류를 매개변수로 받는 `make`)를 대안으로 들지만 타입 안전성을 잃으므로, 입문 영상에서 단정해도 무리 없다 | pat3a.htm Consequences "Supporting new kinds of products is difficult": "requires extending the factory interface, which involves changing the AbstractFactory class and all of its subclasses." |
| 팩토리 메서드 한계: 하위 클래스가 늘어남 (add) | 맞음(완화는 지적 5) | pat3c.htm Consequences: "clients might have to subclass the Creator class just to create a particular ConcreteProduct object" |
| 개방-폐쇄 원칙: 기존 코드를 고치지 않고 기능 추가 (add) | 요지 맞음(표현은 지적 6) | Meyer 1988 유래, Martin 정식화 — Wikipedia OCP, Martin 2014 블로그(위 URL) |
| 자바스크립트에서 클래스도 값 → 객체에 담아 이름으로 꺼내 `new` (simple) | 맞음. `typeof Email`은 `'function'`, `new notis['sms']()`는 정상 동작. 없는 키는 `TypeError: notis.push is not a constructor` | MDN Classes — https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes : Classes are in fact "special functions" · class expression을 변수에 대입하는 예. MDN `new` — https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new : `constructor`는 "Usually an identifier, a property access, or a function/class literal expression" |
| `extends` 하위 클래스가 메서드를 다시 정의 (method) | 맞음(단, 상위에 선언이 없다는 점은 지적 3) | MDN Classes `extends`·`Dog`의 `speak()` 예 |
| mix: 문자에 `<b>` 태그가 그대로 찍힘 | 맞음. 출력 `문자: <b>주문 완료</b>` | 직접 실행 |
| add: `Shop` 0줄 수정으로 `PushShop` 추가 | 맞음. add 예제는 method 장면과 같은 `SHOP`·`SMS_SHOP`을 `pre`로 그대로 쓰고 `PushShop`만 더한다 | `build.py` `add_scene`(pre=PRE + SHOP + SMS_SHOP) · 직접 실행 |
| 화면 코드 = 실제 실행 코드 | 일치. method의 `// SmsShop도 같은 모양 (Sms)`, abstract의 `// SmsKit: Sms + Text` 주석 자리는 실행 때 실제 클래스로 채워져 있음 | `examples.txt` 7개를 Node v24.11.1로 다시 실행해 기대 출력과 모두 일치 |
| 코드 한 줄 33자 이하 | 지켜짐(최장 `createNoti('sms').send('주문 완료');` 등) | `build.py` |

## 근거 미확보 의견

- compare의 "언제" 열(종류가 적고 잘 안 바뀔 때 / 종류가 계속 늘 때 / 짝이 맞아야 하는 묶음일 때)은 실무 관점의 일반적인 가이드다. 셋째는 GoF Applicability("a family of related product objects is designed to be used together…")와 직접 맞고, 둘째는 GoF의 "a class can't anticipate the class of objects it must create"와 대략 대응하지만, 첫째(심플 팩토리)는 1차 근거가 없다. 의견 표에 가까우므로 지금 표현("알맞아요")이면 충분하다. 나레이션은 첫째 줄에서 화면의 "잘 안 바뀔 때"를 빼고 읽는데, 뜻에는 문제 없다.
- 화면의 `createNoti(type)`은 모르는 타입(`'push'`)이면 `undefined`를 돌려줘 `.send`에서 `TypeError`가 난다(직접 확인). 실무에서는 마지막에 `throw`를 두는 경우가 많지만, 입문 영상의 33자·줄 수 제약상 지적하지 않는다.
- 추상 팩토리 예제에는 `AbstractFactory`에 해당하는 공통 상위 클래스가 없고 덕 타이핑(`noti()`·`format()`을 가진 객체)으로 대신한다. 자바스크립트에서는 자연스러운 표현이고, 정의 문장의 "구체적인 클래스를 지정하지 않고"(`notify`가 `Email`·`Html`을 모름)도 코드에서 잘 드러난다.

## 반영 (2026-12-01)

지적 6건 모두 반영. 대본·화면·유튜브 설명을 고친 뒤 음성을 다시 만들었고, 검증과 렌더링도 다시 통과했다(2:33, check 오류 0건, 자막 공백 0초).

1. problem: 나레이션 "뉴 메일이 직접 박혀 있어요. 만드는 방식이 바뀌면 이 세 곳을 모두 고쳐야 하죠", desc "new Email()이 세 곳에 흩어져 있다", 경고 "만드는 코드가 3곳에 흩어짐"
2. outro 나레이션 "종류를 추가해도 샵은 그대로예요", 정리 목록 "→ 추가해도 Shop은 그대로", add 나레이션 "새로 만들면 돼요"
3. `Shop`에 `createNoti() { throw Error(); }` 선언을 추가했다(제안의 선택지). 상위 클래스가 만드는 메서드를 정한다는 정의와 화면 코드가 맞고, "재정의"도 정확해진다. method 나레이션 "샵은 크리에이트 노티라는 메서드만 정해 두고…"
4. simple 나레이션: 한계 문장을 객체 맵 설명 앞으로 옮김
5. add 나레이션 "대신 기본적으로 종류마다 하위 클래스가 하나씩 늘어나요"
6. add 나레이션 "기존 코드는 고치지 않게 설계하라는 것, 이걸 개방 폐쇄 원칙이라고 해요", 화면 좋은 점 "Shop은 그대로"
