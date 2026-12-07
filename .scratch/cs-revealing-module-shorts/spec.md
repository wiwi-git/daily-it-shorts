# 스펙: CS — 노출 모듈 패턴 (자바스크립트)

Status: resolved

## Problem Statement

시청자는 자바스크립트로 객체를 만들 때 값을 숨기는 방법을 모른다. 모든 속성이 공개된 객체 리터럴을 쓰고, 바깥에서 아무나 값을 바꿀 수 있다는 문제를 겪는다.

- 전역 객체 리터럴의 속성(`account.balance`)은 바깥에서 아무 값으로나 덮어쓸 수 있다는 것을 모른다
- 즉시 실행 함수와 클로저로 변수를 숨기는 **모듈 패턴**을 모른다. 그 안에서 공개 메서드가 반환 객체 안에 흩어져 있고, 서로 부를 때 `this`를 써야 하는 불편함도 모른다
- 모든 변수·함수를 비공개로 정의하고 공개할 것만 마지막에 이름을 붙여 반환하는 **노출 모듈 패턴**이 무엇인지 모른다. 이름을 바꿔 공개할 수 있다는 것도 모른다(`balance: getBalance`)
- 원시값을 반환 객체에 넣으면 그 순간 값이 복사되어, 나중에 바뀌어도 바깥에서는 옛 값만 보인다는 함정을 모른다
- 공개된 함수를 바깥에서 덮어써도 모듈 안쪽은 비공개 원본을 계속 부른다는 함정(덮어쓰기가 반영되지 않음)을 모른다
- 요즘 자바스크립트의 ES 모듈(`export { … }`)이 같은 생각을 언어에 넣은 것이고, `export`는 실시간 바인딩이라 값 복사 함정이 없다는 것을 모른다
- 이 패턴이 언제 득이고 언제 불편한지 모른다

이 내용을 실제로 실행한 결과로 보여 주는 3분 이하 세로 쇼츠 한 편이 필요하다. CS 시리즈 영상이며 편 번호는 매기지 않는다. **CS 편은 기본적으로 한 편 한 편이 독립된 강의**다. 이전 편을 전제하지 않고, 다음 편도 예고하지 않는다.

## Solution

"CS: 노출 모듈 패턴"을 다른 CS 편(MVC · 이터레이터)과 같은 형식, 같은 디자인 · 제작 방식으로 만든다. 언어는 **자바스크립트**다. `tools/nodeshorts.py`로 Node.js에서 실제로 실행한다.

- 영상 규격: 1080×1920, 3분 이하(목표 2:30 안팎), 1.2배 템포(TTS `ko-KR-SunHiNeural`, rate `+34%`)
- 예시는 영상 전체를 **은행 계좌**로 통일한다
  - 계좌: `account`. 잔액 `balance`는 비공개로 숨긴다
  - 함수: `deposit(n)`(입금), `withdraw(n)`(출금, 안에서 `deposit(-n)`을 부름), `getBalance()`(잔액 조회)
  - 금액: 입금 `1000`(k1) · 출금 `300`(k2) · 잔액 `700`(k3). 모든 장면에서 같은 금액, 같은 색
- 장면 9개, 진행 표시 5칸

| id | 장면 | 진행 칸 | 내용 |
|---|---|---|---|
| hook | 도입 | — | pill `CS · 디자인 패턴`, 150px 제목 `노출 모듈 <em>패턴</em>`. 화면에 처음 한 번 "(Revealing Module)"을 덧붙인다. 정의: 변수와 함수를 모두 비공개로 정의하고, 공개할 것만 마지막에 반환하는 객체에 이름을 붙여 내보내는 패턴. 칩 `비공개` · `공개` · `클로저`. 출처 `Christian Heilmann(2007)` |
| problem | 1. 문제 | 1 | 전역 객체 리터럴 `account = { balance: 0, deposit(n) {…} }`. 1000원을 입금한 뒤 바깥에서 `account.balance = -999`를 넣으면 그대로 바뀐다 → `-999`. `.warn`: 누구나 잔액을 바꿀 수 있다 |
| module | 2. 모듈 패턴 | 2 | 즉시 실행 함수 안의 `let balance`를 클로저가 붙잡는다. 공개 메서드는 반환 객체 안에 직접 정의하고, `withdraw`는 `this.deposit(-n)`으로 부른다. 결과 `700`, `account.balance`는 `undefined`. 처음 한 번 "즉시 실행 함수(IIFE)"로 풀어 쓴다. `.note`: 공개 메서드가 반환 객체 안에 흩어져 있고, 서로 부를 때 `this`가 필요하다 |
| reveal | 2. 노출 모듈 | 2 | 세 함수를 모두 비공개로 정의하고, 마지막에 `return { deposit, withdraw, balance: getBalance }`로 공개한다. `withdraw`는 `deposit(-n)`을 `this` 없이 부른다. `account.balance()` → `700`. 핵심: 공개 목록이 맨 아래 한곳에 모이고, 이름을 바꿔 공개할 수 있다 |
| copy | 3. 함정: 값 복사 | 3 | `return { deposit, balance }`처럼 원시값을 공개하면 반환하는 순간 0이 복사된다. 1000원을 입금해도 `account.balance` → `0`. `.note`: 바뀌는 값은 함수로 공개한다(`balance: getBalance`) |
| patch | 3. 함정: 덮어쓰기 | 3 | reveal의 `account`를 그대로 쓴다. 바깥에서 `account.deposit`을 기록을 남기는 함수로 덮어쓴다. `account.deposit(1000)`은 `기록: 1000원`을 출력하지만, `account.withdraw(300)` 안의 `deposit(-300)`은 비공개 원본을 불러서 기록이 남지 않는다. 잔액 `700`. `.warn`: 공개 함수를 덮어써도 모듈 안쪽에는 반영되지 않는다 |
| esm | 4. ES 모듈 | 4 | 파일 두 개(`account.js`, `main.js`). `account.js`가 `export { deposit, balance }`로 공개한다. `main.js`가 `import`한 뒤 1000원을 입금하면 `balance` → `1000`. `.note`: `export`는 실시간 바인딩이라 copy 장면의 값 복사 함정이 없다. `export { deposit as add }`처럼 이름을 바꿔 공개할 수도 있다 |
| tradeoff | 5. 장단점 | 5 | 장점: 공개 목록이 한곳에 모여 읽기 쉽다, 안쪽에서 `this` 없이 서로 부른다, 이름을 바꿔 공개할 수 있다. 단점: 공개 함수를 덮어써도 안쪽에 반영되지 않는다, 비공개 함수는 따로 테스트하기 어렵다, 즉시 실행 함수는 계좌를 하나만 만든다 |
| outro | 정리 | — | 목록 전체를 먼저 보여 주고 나레이션에 맞춰 줄을 강조한다. 마지막에 👍 구독 · 좋아요 |

## User Stories

1. 시청자로서, 첫 화면에서 "CS · 디자인 패턴 / 노출 모듈 패턴"이라는 주제를 바로 알고 싶다. 무엇을 배우는 영상인지 알 수 있기 때문이다.
2. 시청자로서, 노출 모듈 패턴의 정의를 우리말 한 줄로 듣고 싶다. 근거 있는 정의로 시작할 수 있기 때문이다.
3. 시청자로서, 이 패턴을 누가 언제 소개했는지 출처를 보고 싶다. 근거 있는 내용으로 배울 수 있기 때문이다.
4. 시청자로서, "노출 모듈(Revealing Module)"처럼 영어 이름을 한 번 함께 보고 싶다. 다른 자료를 찾아볼 수 있기 때문이다.
5. 시청자로서, 이전 영상을 보지 않고도 이 영상만으로 모든 내용을 이해하고 싶다. 쇼츠는 어떤 편부터 볼지 모르기 때문이다.
6. 시청자로서, 은행 계좌라는 익숙한 예시로 배우고 싶다. 잔액은 함부로 바뀌면 안 된다는 것이 직관적이기 때문이다.
7. 시청자로서, 객체 리터럴의 잔액을 바깥에서 `-999`로 바꿔 버리는 실행 결과를 보고 싶다. 값을 숨겨야 하는 이유를 문제부터 이해할 수 있기 때문이다.
8. 시청자로서, 즉시 실행 함수와 클로저로 잔액을 숨기는 모듈 패턴 코드를 보고 싶다. 노출 모듈 패턴이 어디서 나왔는지 알 수 있기 때문이다.
9. 시청자로서, 모듈 패턴에서 `account.balance`가 `undefined`로 나오는 결과를 보고 싶다. 잔액이 정말 숨겨졌다는 것을 확인할 수 있기 때문이다.
10. 시청자로서, "즉시 실행 함수(IIFE)"를 처음 한 번 풀어 쓴 설명을 듣고 싶다. 영어 약어에 막히지 않기 때문이다.
11. 시청자로서, 모듈 패턴에서 공개 메서드끼리 `this`로 불러야 하는 불편함을 보고 싶다. 노출 모듈 패턴이 무엇을 고쳤는지 알 수 있기 때문이다.
12. 시청자로서, 모든 함수를 비공개로 정의하고 마지막에 공개 목록만 반환하는 노출 모듈 코드를 보고 싶다. 정의가 코드로 어떤 모양인지 알 수 있기 때문이다.
13. 시청자로서, `balance: getBalance`처럼 이름을 바꿔 공개하는 것을 보고 싶다. 안쪽 이름과 바깥 이름을 따로 정할 수 있다는 것을 알 수 있기 때문이다.
14. 시청자로서, 노출 모듈 버전이 잔액 `700`을 출력하는 실행 결과를 보고 싶다. 같은 기능을 더 읽기 쉬운 구조로 얻었다는 것을 확인할 수 있기 때문이다.
15. 시청자로서, 원시값을 그대로 공개하면 입금 뒤에도 `0`으로 남는 실행 결과를 보고 싶다. 같은 실수를 피할 수 있기 때문이다.
16. 시청자로서, 바뀌는 값은 함수로 공개하라는 해결책을 한 줄로 보고 싶다. 경고만 듣고 끝나지 않기 때문이다.
17. 시청자로서, 공개 함수를 덮어써도 모듈 안쪽의 `withdraw`에는 반영되지 않는 실행 결과를 보고 싶다. 이 패턴의 대표적인 단점을 결과로 이해할 수 있기 때문이다.
18. 시청자로서, ES 모듈의 `export { … }`가 같은 생각을 언어에 넣은 것이라는 연결을 듣고 싶다. 요즘 코드에서 이 패턴이 어떻게 이어지는지 알 수 있기 때문이다.
19. 시청자로서, `import`한 `balance`가 입금 뒤 `1000`으로 따라 바뀌는 실행 결과를 보고 싶다. 실시간 바인딩이 값 복사 함정과 어떻게 다른지 확인할 수 있기 때문이다.
20. 시청자로서, `export { deposit as add }`처럼 ES 모듈에서도 이름을 바꿔 공개할 수 있다는 것을 보고 싶다. 노출 모듈 패턴과 같은 점을 알 수 있기 때문이다.
21. 시청자로서, 장단점을 단정하지 않은 말로 듣고 싶다. 언제 쓸지 스스로 판단할 수 있기 때문이다.
22. 시청자로서, 즉시 실행 함수는 계좌를 하나만 만든다는 한계를 알고 싶다. 여러 개가 필요할 때 다른 방법을 찾아야 한다는 것을 알 수 있기 때문이다.
23. 시청자로서, 같은 금액(1000 · 300 · 700)이 모든 장면에서 같은 색이길 원한다. 장면이 바뀌어도 데이터를 바로 알아볼 수 있기 때문이다.
24. 시청자로서, 정리 장면에서 핵심을 한 화면에 보고 나레이션에 맞춰 강조되는 줄을 따라가고 싶다. 복습하기 쉽기 때문이다.
25. 시청자로서, 모든 대사가 단어 단위로 맞춰진 한국어 자막으로 나오길 원한다. 소리 없이 봐도 이해할 수 있기 때문이다.
26. 시청자로서, 가장 빽빽한 장면(reveal, patch)도 모바일에서 읽히는 크기이길 원한다. 쇼츠는 휴대폰으로 보기 때문이다.
27. 시청자로서, 화면의 코드를 그대로 따라 치면(보이지 않는 앞 코드 포함) 같은 결과가 나오길 원한다. 영상을 믿고 따라 할 수 있기 때문이다.
28. 제작자로서, 결과가 있는 모든 JS 예제가 빌드에서 실행·대조되고 기대와 다르면 빌드가 멈추길 원한다. "실행한 결과로만 보여 준다"는 원칙을 지키기 위해서다.
29. 제작자로서, 영상에 나오는 사실(Heilmann의 2007년 소개, Osmani 책의 단점, MDN의 `export` · 실시간 바인딩)이 근거 자료에 기대고 출처가 남아 있길 원한다. 틀린 내용을 내보내지 않기 위해서다.
30. 제작자로서, 디자인 · 템포 · 자막 방식이 기존 시리즈와 같길 원한다. 채널의 일관성을 지키기 위해서다.
31. 제작자로서, 업로드용 제목 · 설명이 CS 시리즈 형식을 따르길 원한다. 시리즈가 일관되게 보이기 때문이다.

## Implementation Decisions

- **새 영상 프로젝트**: `cs-revealing-module-shorts`. 가장 최근 CS 영상(`cs-iterator-shorts`)에서 `gen_vo.py`와 `build.py`의 구조를 복사하고 장면만 바꾼다. `build.py`는 `N.load(speed=1.2)`를 쓰고, TTS는 `+34%`다. 디자인 토큰 · 글꼴 · 화면 구성 · 모션은 바꾸지 않는다.
- **상단 바 브랜드**: `노출 모듈 <em>패턴</em> 정리`. 진행 표시 5칸은 이렇게 나눈다. problem → 1, module · reveal → 2, copy · patch → 3, esm → 4, tradeoff → 5. hook과 outro는 칸이 없다.
- **독립 편**: 대본과 화면에서 이전 편을 언급하지 않는다("지난 영상", "앞에서 본 ○○ 패턴" 금지). 다음 편 예고도 넣지 않는다. 싱글톤처럼 이 패턴과 관련된 다른 패턴은 언급하지 않는다. 클로저는 이 편 안에서 한 줄로 설명한다("함수가 만들어진 곳의 변수를 붙잡는 것").
- **도입은 학술적으로**: 질문형 훅 대신 정의와 출처를 말한다. 나레이션 초안: "씨에스, 노출 모듈 패턴! 변수와 함수를 모두 비공개로 숨기고, 공개할 것만 마지막에 이름을 붙여 내보내는 자바스크립트 패턴이에요. 2007년 크리스천 하일만이 소개했어요."
- **용어** (기획 때 GLOSSARY에 등록함): 노출 모듈 패턴, 모듈 패턴, 공개. 기존 용어 클로저 · 붙잡다를 그대로 쓴다.
  - 패턴 이름은 "노출 모듈 패턴". 내보내는 동작은 "공개", 반대말은 "비공개"다. 동작을 "노출한다"라고 말하지 않는다
  - "모듈"을 단독으로 쓰지 않는다. 패턴은 "모듈 패턴", 언어 기능은 "ES 모듈"이라고 쓴다
  - 즉시 실행 함수는 처음 한 번 "즉시 실행 함수(IIFE)"로 쓰고, 나레이션은 "즉시 실행 함수"로만 읽는다
- **읽는 법**: 씨에스, 노출 모듈 패턴, 크리스천 하일만, 즉시 실행 함수, 클로저, 디파짓, 위드드로, 겟 밸런스, 밸런스, 디스, 리턴, 익스포트, 임포트, 이에스 모듈. TTS로 들어 보고 어색한 것만 고친다.
- **색**: 입금 `1000` k1, 출금 `300` k2, 잔액 `700` k3. 코드와 결과에서 이 금액이 나올 때 같은 색으로 강조한다. hook 칩 `비공개` · `공개` · `클로저`도 k1 · k2 · k3 순서로 색을 쓴다.
- **예제와 헬퍼** (헬퍼 모듈은 고치지 않는다)
  - problem · module · reveal · copy · patch는 `jsrun`을 쓴다. patch 장면은 reveal의 `account` 정의를 `pre`(보이지 않는 앞 코드)로 넣고, 덮어쓰기와 호출만 보여 준다. `pre`에는 출력하는 코드를 넣지 않는다
  - esm은 `jsfiles`로 파일 두 개(`account.js`, `main.js`)를 ES 모듈로 실행한다
  - tradeoff · hook은 실행하지 않는다
- **장면별 기대 결과** (2026-12-07, Node.js v24.11.1에서 아래 초안 코드로 확인함. 최종 문자열은 빌드 대조로 확정)
  - problem: `-999`
  - module: `700` / `undefined`
  - reveal: `700`
  - copy: `0`
  - patch: `기록: 1000원` / `700`
  - esm: `1000`
- **초안 코드** (코드 한 줄은 33자 이하로 확인함)

  ```js
  // problem
  const account = {
    balance: 0,
    deposit(n) {
      this.balance += n;
    },
  };
  account.deposit(1000);
  account.balance = -999;
  console.log(account.balance);

  // module
  const account = (() => {
    let balance = 0;
    return {
      deposit(n) { balance += n; },
      withdraw(n) {
        this.deposit(-n);
      },
      getBalance() {
        return balance;
      },
    };
  })();
  account.deposit(1000);
  account.withdraw(300);
  console.log(
    account.getBalance());
  console.log(account.balance);

  // reveal (마지막 세 줄을 뺀 부분이 patch의 pre)
  const account = (() => {
    let balance = 0;
    function deposit(n) {
      balance += n;
    }
    function withdraw(n) {
      deposit(-n);
    }
    function getBalance() {
      return balance;
    }
    return {
      deposit,
      withdraw,
      balance: getBalance,
    };
  })();
  account.deposit(1000);
  account.withdraw(300);
  console.log(account.balance());

  // copy
  const account = (() => {
    let balance = 0;
    function deposit(n) {
      balance += n;
    }
    return { deposit, balance };
  })();
  account.deposit(1000);
  console.log(account.balance);

  // patch (화면에 보이는 부분)
  const orig = account.deposit;
  account.deposit = n => {
    console.log(`기록: ${n}원`);
    orig(n);
  };
  account.deposit(1000);
  account.withdraw(300);
  console.log(account.balance());
  ```

  ```js
  // esm — account.js
  let balance = 0;
  function deposit(n) {
    balance += n;
  }
  export { deposit, balance };

  // esm — main.js
  import { deposit, balance }
    from './account.js';
  deposit(1000);
  console.log(balance);
  ```

  reveal은 코드가 20줄이라 가장 빽빽하다. `sm` 크기로 넣는다. 넘치면 세 함수의 본문을 한 줄로 줄인다(`function deposit(n) { balance += n; }`가 33자를 넘지 않는 범위에서). 장면 수는 그대로 둔다.
  module의 `deposit(n) { balance += n; }`은 한 줄로 두어 반환 객체 안에 메서드가 흩어진 모양을 짧게 보여 준다.
- **사실 표현 주의** (기억에 의존해 쓰지 않는다. 출처 확인 결과는 Further Notes에 남긴다)
  - 출처: Christian Heilmann, 2007년 블로그 글. "만들었다"보다 "소개했다"로 말한다
  - 덮어쓰기 단점은 Addy Osmani의 『Learning JavaScript Design Patterns』가 꼽은 단점을 근거로 한다. 화면에는 책 문장을 옮기지 않고 실행 결과로 보여 준다
  - ES 모듈의 실시간 바인딩은 MDN `import` 문서를 근거로 한다. "ES 모듈이 노출 모듈 패턴에서 나왔다"고 단정하지 않는다. "같은 생각을 언어가 문법으로 제공한다" 정도로 말한다
  - 장단점은 단정하지 않는다("테스트할 수 없다" 금지 → "비공개 함수는 따로 테스트하기 어려워요")

## Testing Decisions

- **좋은 테스트의 기준**: 시청자가 화면에서 보는 결과를 검사한다. 즉 실제로 실행한 예제의 출력이 대본의 기대 결과와 같은지 본다. 헬퍼 내부나 HTML 마크업은 검사하지 않는다.
- **테스트 지점은 하나**: 빌드 자체다. `jsrun` · `jsfiles`가 출력을 대조하고, 기대와 다르면 빌드를 멈춘다. 기존 지점을 그대로 쓰고 새 지점은 만들지 않는다(MVC · 이터레이터 편과 같은 방식).
- **대조 항목**: problem, module, reveal, copy, patch, esm. 실행하지 않는 hook · tradeoff와 나레이션 문장("기록이 남지 않아요", "0에 머물러요" 등)은 수동 검토 대상이다.
- **헬퍼 회귀**: 헬퍼를 고치지 않으므로 회귀 확인은 필요 없다. 고치게 되면 `cs-iterator-shorts`와 `cs-mvc-shorts`를 다시 빌드해서 `index.html` · `examples.txt`에 `git diff`가 없는지 확인한다.
- **빌드 이후 검증** (`tools/verify-video.sh cs-revealing-module-shorts`)
  - HyperFrames check: 오류 0건, 레이아웃 겹침 · 넘침 없음. `line_unread` 경고는 허용한다
  - snapshot 시트를 직접 열어 모든 장면을 확인한다. reveal과 patch는 390px 폭으로 줄여 모바일 가독성도 확인한다
  - 자막: 대사 중 자막 없는 시간 0초
  - 길이: 3분 이하
  - 렌더링 후 ffprobe: 1080×1920, 오디오 트랙 존재

## Out of Scope

- 클래스의 `#private` 필드, `Symbol`, `WeakMap`으로 숨기는 다른 방법과의 비교
- 계좌를 여러 개 만드는 팩토리 함수 버전(tradeoff에서 한계로 한 줄만 언급)
- CommonJS(`module.exports`)와 번들러, AMD · UMD 같은 모듈 형식의 역사
- 순환 import, 동적 `import()`, 기본 내보내기(`export default`)
- 싱글톤 등 다른 패턴과의 관계
- 이전 · 다음 CS 편과의 연결(예고, "지난 영상" 언급)

## Further Notes

- 업로드용 제목: `CS: 노출 모듈 패턴 | 자바스크립트 · 클로저 · 즉시 실행 함수 · ES 모듈 · 장단점 #shorts`. 설명은 `docs/youtube-upload.md`의 "CS 시리즈" 형식을 따른다. 제목과 설명에 꺾쇠(`<`, `>`)를 쓰지 않는다.
- 참고 문서 (2026-12-07 확인)
  - Christian Heilmann, "Again with the Module Pattern – reveal something to the world"(2007-08-22): https://christianheilmann.com/2007/08/22/again-with-the-module-pattern-reveal-something-to-the-world/ — 예제 변수 이름이 `revealingModulePattern`이다. 비공개 멤버에 공개 포인터를 붙여 공개하는 방식이다
  - Addy Osmani, 『Learning JavaScript Design Patterns』의 Revealing Module Pattern 절(원 페이지는 2판 판매 페이지로 바뀌어 GitHub 원본으로 확인): https://raw.githubusercontent.com/addyosmani/essential-js-design-patterns/master/book/index.html
    - 이 책은 이 패턴을 "Christian Heilmann의 노출 모듈 패턴"으로 소개한다. 하일만이 공개 메서드끼리 부를 때 객체 이름을 반복해야 하는 것을 불편해했다고 적었다. module 장면의 "`this`가 필요하다"가 이것과 대응한다
    - 장점: 문법이 일관되고, 모듈 끝에서 무엇이 공개인지 분명해서 읽기 쉽다
    - 단점: 비공개 함수가 공개 함수를 부르면, 그 공개 함수를 덮어써도(패치) 비공개 원본이 불린다(patch 장면). 비공개 변수를 가리키는 공개 멤버도 같은 문제를 겪는다(copy 장면과 대응). 그래서 원래 모듈 패턴보다 깨지기 쉬울 수 있다고 했다
    - 모듈 패턴은 2003년 Richard Cornford 등이 처음 만들었고, Douglas Crockford가 강연으로 널리 알렸다고 적었다. 영상에서는 모듈 패턴의 출처를 말하지 않는다
  - MDN `import`(실시간 바인딩, 가져온 쪽에서 다시 대입하면 `TypeError`): https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import
  - MDN `export`: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/export
