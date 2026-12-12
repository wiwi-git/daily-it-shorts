# 스펙: CS — SOLID 원칙 (자바스크립트)

Status: resolved

## Problem Statement

시청자는 "SOLID"가 객체지향 설계 원칙이라는 것은 들어 봤지만, 다섯 원칙이 각각 무엇을 막으려는 것인지, 코드에서 어떻게 보이는지 모른다.

- 한 클래스가 계산 · 저장 · 알림을 다 하면 왜 문제인지(SRP) 모른다
- 새 기능을 넣을 때마다 `if/else`를 고치는 코드의 문제(OCP)를 모른다
- 상속했는데 부모 자리에 넣으면 동작이 깨지는 경우(LSP)를 모른다
- 쓰지 않는 메서드를 억지로 갖추는 문제(ISP)를 모른다
- 서비스가 구체 클래스를 직접 `new` 하는 문제(DIP), 그리고 DIP와 의존성 주입이 같은 말이 아니라는 것을 모른다

실제로 실행한 결과로 보여 주는 3분 이하 세로 쇼츠 한 편이 필요하다. CS 시리즈, 편 번호 없음, **편마다 독립된 강의**(객체지향 편을 전제하지 않는다).

## Solution

"CS: SOLID 원칙"을 `cs-declarative-functional-shorts`와 같은 형식으로 만든다. 언어는 자바스크립트(`tools/nodeshorts.py`, Node.js 실행).

- pill `CS · 설계 원칙`, 폴더 `cs-solid-shorts`, 브랜드 `<em>SOLID</em> 정리`
- 예시는 **주문 · 결제**로 통일한다(주문 금액 `[15000, 3000]` → `18000`). LSP만 직사각형 · 정사각형
- JS에는 `interface`가 없으므로 약속은 주석(`// 약속: save(order)`)으로 보여 주고 "약속한 메서드"로 말한다
- 진행 표시 5칸 = S · O · L · I · D

| id | 장면 | 칸 | 내용 | 실행 |
|---|---|---|---|---|
| hook | 도입 | — | `.big` SOLID. 객체지향 설계 원칙 다섯 개의 머리글자. 원칙 정리 Robert C. Martin, 이름 Michael Feathers(사실 확인 후 확정). S·O·L·I·D 칩 | — |
| srp | S 단일 책임 | 1 | ✗ `Order`가 `total` · `save` · `sendMail`을 다 함 → ✓ `Order` · `OrderRepo` · `Mailer`로 나눔. 바뀌는 이유가 하나 | Node |
| ocp-bad | O 개방-폐쇄 ✗ | 2 | `pay(amount, method)`의 `if/else` → 새 수단 `'point'`는 `undefined`. 추가하려면 이 함수를 고쳐야 함 | Node |
| ocp-good | O 개방-폐쇄 ✓ | 2 | `Card` · `KakaoPay` · `Point`가 같은 `pay(n)`을 약속. `checkout`은 고치지 않고 `Point` 추가만 → `카드 18000원` / `포인트 18000원` | Node |
| lsp | L 리스코프 치환 | 3 | `Square extends Rectangle`. `check(r)`가 너비 5 · 높이 4 → `20` 기대, 정사각형은 `16`. 부모 자리에 자식을 넣었더니 깨짐 → 상속하지 말고 따로 | Node |
| isp | I 인터페이스 분리 | 4 | ✗ 약속 하나에 `pay · refund · subscribe` → `Point`가 `subscribe`에서 `throw`(`지원 안 함`). ✓ 약속을 결제 · 정기결제로 나눠 필요한 것만 | Node |
| dip-bad | D 의존 역전 ✗ | 5 | `OrderService` 생성자에서 `new MySQLRepo()` → 저장소를 바꾸려면 서비스를 고쳐야 함 | Node |
| dip-good | D 의존 역전 ✓ | 5 | `// 약속: save(order)`, 생성자로 저장소를 받음 → `MySQL에 저장` / `메모리에 저장`. 메모: 바깥에서 넣어 주는 것(의존성 주입)은 DIP를 지키는 방법 중 하나 | Node |
| outro | 정리 | — | S·O·L·I·D 한 줄씩 강조 + 👍 | — |

## User Stories

1. 시청자로서, 첫 화면에서 SOLID가 다섯 원칙의 머리글자라는 것을 바로 알고 싶다.
2. 시청자로서, 누가 정리하고 이름 붙였는지 출처를 보고 싶다.
3. 시청자로서, 다른 편을 보지 않아도 이해하고 싶다.
4. 시청자로서, 다섯 원칙을 같은 주문 · 결제 예시로 보고 싶다.
5. 시청자로서, 원칙마다 "어긴 코드 → 고친 코드"를 실행 결과와 함께 보고 싶다.
6. 시청자로서, SRP를 "메서드 하나"가 아니라 "바뀌는 이유 하나"로 이해하고 싶다.
7. 시청자로서, 새 결제 수단을 넣을 때 기존 함수를 고치지 않는 코드를 보고 싶다(OCP).
8. 시청자로서, 정사각형이 직사각형 자리에서 `16`을 내는 결과로 LSP 위반을 보고 싶다.
9. 시청자로서, 안 쓰는 메서드를 억지로 갖추다 `throw`하는 코드를 보고 ISP를 이해하고 싶다.
10. 시청자로서, 저장소를 바꿔 끼워도 서비스 코드는 그대로인 결과를 보고 싶다(DIP).
11. 시청자로서, 의존 역전과 의존성 주입의 차이를 한 줄로 알고 싶다.
12. 시청자로서, JS에 `interface`가 없어도 약속을 어떻게 표현하는지 알고 싶다.
13. 시청자로서, 원칙은 기본적으로 지향점이지 무조건 지켜야 하는 법칙이 아니라는 것을 알고 싶다.
14. 시청자로서, 화면의 코드만 보고 따라 쳐서 실행하고 싶다.
15. 시청자로서, 마지막에 다섯 원칙을 한 줄씩 강조된 목록으로 복습하고 싶다.
16. 시청자로서, 자막이 단어 단위로 맞길 원한다.
17. 모바일 시청자로서, 빽빽한 장면(srp · dip-good)도 휴대폰 폭에서 읽히길 원한다.
18. 제작자로서, 예제가 빌드 때 실행 · 대조되길 원한다.
19. 제작자로서, 원칙 정의와 출처를 원문으로 확인하길 원한다.

## Implementation Decisions

- **새 영상 프로젝트** `cs-solid-shorts`: `cs-oop-shorts`(없으면 `cs-declarative-functional-shorts`)의 구조를 복사해 장면만 바꾼다.
- **용어**: `docs/glossary/paradigm.md`의 SOLID 원칙 · 단일 책임 · 개방-폐쇄 · 리스코프 치환 · 인터페이스 분리 · 의존 역전. 나레이션 "솔리드". 디자인 패턴 이름(전략 등)은 언급하지 않는다.
- **색**: 원칙 머리글자 S·O·L·I·D는 주황. 약속 주석은 파랑 메모 느낌으로 `--blue`, 고친 뒤 새로 더한 클래스(`Point` · `MemoryRepo`)는 k2 초록, 고쳐야 하는 곳(`else if`, `new MySQLRepo()`, `throw`)은 빨강.
- **기대 결과** (2026-12-12, Node v24.11.1로 초안 확인): srp `18000` · `DB에 저장` · `메일 발송`, ocp ✗ `카드 18000원`/`undefined`, ocp ✓ `카드 18000원`/`포인트 18000원`, lsp `20`/`16`, isp ✗ `포인트 18000원`/`지원 안 함`, isp ✓ `포인트 18000원`/`매달 결제`, dip ✗ `MySQL에 저장`, dip ✓ `MySQL에 저장`/`메모리에 저장`.
- **33자 제한**: 한 줄 메서드(`pay(n) { return … }`)가 길면 여러 줄로 편다.
- **사실 확인** (research.md): Robert C. Martin "Design Principles and Design Patterns"(2000)·SOLID 이름(Michael Feathers, 2004 무렵), OCP의 기원(Bertrand Meyer 1988), LSP(Barbara Liskov 1987 · Liskov & Wing 1994), SRP의 최신 표현("한 액터에 대해 책임", Clean Architecture 2017), DIP 두 문장, ISP 정의("클라이언트가 쓰지 않는 메서드에 의존하도록 강요받지 않아야").

## Testing Decisions

- 테스트 지점은 빌드 하나(`jsrun` 대조). 선례 `cs-declarative-functional-shorts`.
- 나레이션 숫자("이십", "십육", "만 팔천")는 직접 대조한다.
- `tools/verify-video.sh cs-solid-shorts` 전 항목.

## Out of Scope

- 디자인 패턴 이름, DI 컨테이너 · 프레임워크, TypeScript `interface`, 원칙 간 비판 · 논쟁, GRASP · KISS · DRY 등 다른 원칙
- 다른 CS 편과의 연결

## Further Notes

- 제목 초안: `CS: SOLID 원칙 | 단일 책임 · 개방-폐쇄 · 리스코프 치환 · 인터페이스 분리 · 의존 역전 #shorts`
- 해시태그: `#CS #SOLID #객체지향 #설계원칙 #자바스크립트 #javascript #shorts`

## Comments

- 2026-12-12 구현. 스펙과 달라진 점: 자막과 겹쳐서 srp · isp · dip를 두 장면씩으로 나눴다(srp · srp-good, isp · isp-good, dip-bad · dip-good · dip-swap, 모두 12장면). 실제 브랜드 이름을 피하려고 카카오페이 대신 계좌이체(`Bank`, `이체 18000원`)를 쓴다. 33자 제한 때문에 `save()`/`mail()`이 한 줄 메서드가 되어 출력은 `저장` · `메일`, srp-good은 합계를 다시 찍지 않는다. LSP는 `Square`가 `setHeight`만 다시 정의하고(주석 "너비도 같이") `new Square()` 하나로 `16`을 보여 주며, 직사각형의 `20`은 화면에 그리지 않는 별도 예제(`lsp-rectangle`)로 실행해 대조한다.
