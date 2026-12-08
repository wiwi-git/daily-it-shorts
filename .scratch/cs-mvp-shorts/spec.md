# 스펙: CS — MVP 패턴 (자바스크립트)

Status: resolved

## Problem Statement

시청자는 "MVP 패턴"이라는 이름을 들어 봤지만, 프레젠터가 무엇을 맡는지, 뷰가 왜 "수동적"인지, 그렇게 나누면 무엇이 좋은지 모른다.

- 로그인 화면 같은 작은 기능을 만들 때 입력 읽기 · 형식 검사 · 회원 확인 · 결과 출력을 한 함수에 섞는다. 그러면 화면에 직접 글자를 찍기 때문에, 검사 로직만 따로 확인(테스트)할 수 없다는 것을 모른다
- MVP에서 뷰와 모델은 서로 모르고, 프레젠터가 그 사이를 모두 전달한다는 것을 모른다. 뷰는 사용자 이벤트를 프레젠터에 넘기고, 프레젠터가 모델을 부른 뒤 "에러를 보여 줘", "환영 문구를 보여 줘"라고 뷰에 지시한다
- 뷰를 정해진 약속(메서드 이름)으로만 알기 때문에, 화면 없이 가짜 뷰를 넣어 프레젠터를 테스트할 수 있다는 것을 모른다
- 성공 · 실패 같은 판단을 뷰에 다시 넣어 테스트할 수 없는 로직을 만드는 흔한 실수를 모른다
- 언제 MVP가 득이고 언제 코드만 늘리는지 모른다

이 내용을 실제로 실행한 결과로 보여 주는 3분 이하 세로 쇼츠 한 편이 필요하다. CS 시리즈 영상이며 편 번호는 매기지 않는다. **CS 편은 기본적으로 한 편 한 편이 독립된 강의**다. 이전 편을 전제하지 않고, 다음 편도 예고하지 않는다. MVP는 이름부터 MVC에서 갈라져 나온 패턴이라 도입과 구조 장면에서만 MVC를 짧게 언급한다. 그 언급만으로도 이해되게 쓴다.

## Solution

"CS: MVP 패턴"을 다른 CS 편과 같은 형식, 같은 디자인 · 제작 방식으로 만든다. 언어는 **자바스크립트**이고, `tools/nodeshorts.py`로 Node.js에서 실제로 실행한다.

- 영상 규격: 1080×1920, 3분 이하(목표 2:30 안팎), 1.2배 템포(TTS `ko-KR-SunHiNeural`, rate `+34%`)
- 예시는 영상 전체를 **로그인 폼**(이메일 하나만 검사, 비밀번호 없음)으로 통일한다
  - 모델: `userModel`. 가입된 회원 `minji@mail.com` → `민지`. `findName(email)`은 이름이나 `null`을 돌려준다(회원 확인 = 업무 규칙)
  - 프레젠터: `LoginPresenter`. `onLogin(email)`이 형식 검사(`@`가 있는지)를 하고, 모델을 불러, 결과에 따라 `showError` · `showWelcome` 중 하나만 뷰에 지시한다
  - 뷰: `loginView`(콘솔에 출력하는 진짜 뷰), `fakeView`(호출을 배열 `log`에 기록하는 가짜 뷰). 둘 다 `showError(msg)` · `showWelcome(name)` 두 메서드만 가진다
  - 입력: `minji@mail.com`(환영), `minji`(형식 오류), `tom@mail.com`(없는 회원)
  - 출력 문구: `환영해요, 민지님` / `이메일 형식이 아니에요` / `없는 회원이에요`
- 장면 9개, 진행 표시 5칸

| id | 장면 | 진행 칸 | 내용 |
|---|---|---|---|
| hook | 도입 | — | pill `CS · 디자인 패턴`, 150px 제목 `MVP <em>패턴</em>`. 정의: 프로그램을 모델 · 뷰 · 프레젠터 세 역할로 나누는 패턴. MVC에서 컨트롤러 자리를 프레젠터로 바꾼 패턴이고, 뷰는 시키는 대로 그리기만 한다. 세 역할 칩(k1 · k2 · k3). 출처 `Mike Potel, Taligent(1996)` |
| problem | 1. 문제 | 1 | `onLoginClick(email)` 한 함수가 형식 검사 · 회원 확인 · 출력을 모두 한다. 결과 `환영해요, 민지님` / `이메일 형식이 아니에요`. `.warn`: 결과를 화면에 바로 찍으니 검사만 따로 테스트할 수 없다 |
| roles | 2. 구조 | 2 | 그림: 뷰 →(사용자 이벤트) 프레젠터 → 모델(이름 찾기) → 프레젠터 →(`showError` / `showWelcome` 지시) 뷰. 역할마다 하는 일을 한 줄씩. 뷰와 모델은 서로 모른다(MVC와의 차이는 이 한 가지만 말한다) |
| impl | 2. 구현 | 2 | `userModel` · `LoginPresenter` · `loginView` 코드. `onLogin`을 두 번 부르면 `환영해요, 민지님` / `이메일 형식이 아니에요`. 결과는 problem과 같지만 일이 세 역할로 나뉘었다 |
| test | 3. 가짜 뷰 테스트 | 3 | `fakeView`를 만들어 프레젠터에 넣고 `onLogin('minji')`. `console.log(log)` → `[ '이메일 형식이 아니에요' ]`. 화면 없이 프레젠터의 판단을 확인했다 |
| contract | 3. 약속 | 3 | 표: 뷰가 지킬 약속 = `showError(msg)`, `showWelcome(name)`("흔히 인터페이스라고 해요"). 진짜 뷰와 가짜 뷰를 같은 프레젠터에 차례로 넣어 `onLogin('minji@mail.com')` → `환영해요, 민지님` / `[ '민지' ]`. 프레젠터는 한 줄도 안 바뀐다 |
| trap | 4. 함정 | 4 | `.warn`: 뷰에 판단이 새는 실수. ✗ `showResult(name)`이 `if`로 성공 · 실패를 직접 고른다(표시용) → 가짜 뷰로 확인할 수 없는 로직이 뷰에 생긴다. ✓ 판단은 프레젠터가, 뷰는 받은 대로 그리기만. `onLogin('tom@mail.com')` → `없는 회원이에요`(실행) |
| tradeoff | 5. 장단점 | 5 | `.vs` 카드 두 장. **장점**: 화면 없이 프레젠터를 테스트할 수 있다 / 약속만 지키면 뷰를 바꿔 끼울 수 있다 / 뷰가 단순해진다. **단점**: 화면마다 프레젠터와 약속이 늘어 코드가 많아진다 / 작은 화면에는 과할 수 있다 |
| outro | 정리 | — | 목록 전체를 먼저 보여 주고, 나레이션에 맞춰 줄을 강조한다. 마지막에 👍 구독 · 좋아요 |

## User Stories

1. 시청자로서, 첫 화면에서 "CS · 디자인 패턴 / MVP 패턴"이라는 주제를 바로 알고 싶다. 무엇을 배우는 영상인지 알 수 있기 때문이다.
2. 시청자로서, MVP 패턴이 무엇인지 우리말 한 줄 정의로 듣고 싶다. 정의를 먼저 잡고 시작할 수 있기 때문이다.
3. 시청자로서, M · V · P가 각각 모델 · 뷰 · 프레젠터라는 것을 칩 세 개로 보고 싶다. 약자를 바로 풀 수 있기 때문이다.
4. 시청자로서, MVP가 MVC에서 컨트롤러 자리를 바꾼 패턴이라는 것을 한 줄로 듣고 싶다. 이미 아는 이름과 연결해 기억할 수 있기 때문이다.
5. 시청자로서, MVP가 1996년 Taligent에서 처음 이름 붙었다는 출처를 보고 싶다. 근거 있는 내용으로 배울 수 있기 때문이다.
6. 시청자로서, MVC를 따로 공부하지 않았어도 이 영상만으로 모든 내용을 이해하고 싶다. 쇼츠는 어떤 편부터 볼지 모르기 때문이다.
7. 시청자로서, 검사 · 회원 확인 · 출력이 한 함수에 섞인 로그인 코드를 보고 싶다. MVP가 왜 필요한지 문제부터 이해할 수 있기 때문이다.
8. 시청자로서, 그 코드의 실제 실행 결과를 보고 싶다. 뒤 장면과 결과를 비교할 수 있기 때문이다.
9. 시청자로서, 결과를 화면에 바로 찍으면 검사만 따로 테스트할 수 없다는 한계를 듣고 싶다. 다음 장면에서 무엇을 해결하는지 알 수 있기 때문이다.
10. 시청자로서, 뷰 → 프레젠터 → 모델 → 프레젠터 → 뷰로 이어지는 흐름을 그림으로 보고 싶다. 세 역할의 관계를 한눈에 알 수 있기 때문이다.
11. 시청자로서, "뷰와 모델은 서로 모르고, 프레젠터가 사이를 전달한다"는 핵심을 듣고 싶다. MVP를 다른 구조와 구분할 수 있기 때문이다.
12. 시청자로서, 세 역할을 실제 자바스크립트 코드로 나눈 모습을 보고 싶다. 정의가 코드로 어떤 모양인지 알 수 있기 때문이다.
13. 시청자로서, 형식 검사는 프레젠터가, 회원 확인은 모델이 맡는다는 것을 코드에서 보고 싶다. 무엇을 어디에 두는지 기준을 잡을 수 있기 때문이다.
14. 시청자로서, 나눈 코드도 같은 결과를 낸다는 실행 결과를 보고 싶다. 동작은 그대로이고 구조만 바뀌었다는 것을 알 수 있기 때문이다.
15. 시청자로서, 가짜 뷰를 넣어 화면 없이 프레젠터를 확인하는 실행 결과를 보고 싶다. MVP의 가장 큰 장점을 눈으로 확인할 수 있기 때문이다.
16. 시청자로서, 테스트 프레임워크 없이도 기록된 배열만으로 결과를 확인하는 모습을 보고 싶다. 테스트의 원리를 도구에 기대지 않고 이해할 수 있기 때문이다.
17. 시청자로서, 뷰가 지킬 약속(`showError`, `showWelcome`)을 표로 보고 싶다. 프레젠터가 뷰의 무엇을 아는지 정확히 알 수 있기 때문이다.
18. 시청자로서, 진짜 뷰와 가짜 뷰를 같은 프레젠터에 바꿔 끼운 실행 결과를 보고 싶다. 약속만 맞으면 뷰를 바꿀 수 있다는 것을 확인할 수 있기 때문이다.
19. 시청자로서, 자바스크립트에는 `interface` 문법이 없어도 같은 메서드 이름이 약속 역할을 한다는 것을 알고 싶다. 다른 언어의 인터페이스와 연결할 수 있기 때문이다.
20. 시청자로서, 뷰에 성공 · 실패 판단을 넣는 함정을 경고로 보고 싶다. 실무에서 같은 실수를 피할 수 있기 때문이다.
21. 시청자로서, 판단을 프레젠터에 둔 코드로 "없는 회원" 경우가 처리되는 실행 결과를 보고 싶다. 판단이 어디에 있어야 하는지 확인할 수 있기 때문이다.
22. 시청자로서, MVP의 장점과 단점을 한 화면에서 보고 싶다. 언제 쓰고 언제 과한지 판단할 수 있기 때문이다.
23. 시청자로서, 같은 역할(모델 · 뷰 · 프레젠터)이 모든 장면에서 같은 색이길 원한다. 장면이 바뀌어도 역할을 바로 알아볼 수 있기 때문이다.
24. 시청자로서, 정리 장면에서 핵심을 한 화면에 보고, 나레이션에 맞춰 강조되는 줄을 따라가고 싶다. 복습하기 쉽기 때문이다.
25. 시청자로서, 모든 대사가 단어 단위로 맞춰진 한국어 자막으로 나오길 원한다. 소리 없이 봐도 이해할 수 있기 때문이다.
26. 시청자로서, 가장 빽빽한 장면(impl, contract)도 모바일에서 읽히는 크기이길 원한다. 쇼츠는 휴대폰으로 보기 때문이다.
27. 시청자로서, 화면의 코드를 그대로 따라 치면(보이지 않는 앞 코드 포함) 같은 결과가 나오길 원한다. 영상을 믿고 따라 할 수 있기 때문이다.
28. 제작자로서, 결과가 있는 모든 JS 예제가 빌드에서 실행 · 대조되고, 기대와 다르면 빌드가 멈추길 원한다. "실행한 결과로만 보여 준다"는 원칙을 지키기 위해서다.
29. 제작자로서, 영상에 나오는 사실(MVP의 기원)이 근거 자료에 기대고 출처가 남아 있길 원한다. 틀린 내용을 내보내지 않기 위해서다.
30. 제작자로서, 디자인 · 템포 · 자막 방식이 기존 시리즈와 같길 원한다. 채널의 일관성을 지키기 위해서다.
31. 제작자로서, 업로드용 제목 · 설명이 CS 시리즈 형식을 따르길 원한다. 시리즈가 일관되게 보이기 때문이다.

## Implementation Decisions

- **새 영상 프로젝트**: `cs-mvp-shorts`. 가장 최근 CS 영상(`cs-revealing-module-shorts`)에서 `gen_vo.py`와 `build.py`의 구조를 복사하고 장면만 바꾼다. `build.py`는 `N.load(speed=1.2)`를 쓰고, TTS는 `+34%`다. 디자인 토큰 · 글꼴 · 화면 구성 · 모션은 바꾸지 않는다.
- **상단 바 브랜드**: `MVP <em>패턴</em> 정리`. 진행 표시 5칸은 이렇게 나눈다. problem → 1, roles · impl → 2, test · contract → 3, trap → 4, tradeoff → 5. hook과 outro는 칸이 없다.
- **독립 편과 MVC 언급**: 대본과 화면에서 이전 편을 언급하지 않는다("지난 영상", "앞에서 본 MVC 편" 금지). 다음 편 예고도 없다. MVC는 두 곳에서만 짧게 말한다. hook에서 "엠브이씨에서 컨트롤러 자리를 프레젠터로 바꾼 패턴", roles에서 "뷰와 모델이 서로 모른다"는 차이 하나. MVC 비교 장면은 두지 않는다.
- **도입은 학술적으로**: 질문형 훅 대신 정의와 출처를 말한다. 나레이션 초안은 다음과 같다. "씨에스, 엠브이피 패턴! 프로그램을 모델, 뷰, 프레젠터, 세 역할로 나누는 패턴이에요. 엠브이씨에서 컨트롤러 자리를 프레젠터로 바꿨죠. 뷰는 시키는 대로 그리기만 하고, 판단은 프레젠터가 해요. 1996년 탈리전트에서 처음 이름 붙었어요."
- **용어** (기획 때 GLOSSARY에 등록함): MVP 패턴, 프레젠터. 모델 · 뷰는 MVC · MVP 공통 정의로 넓혔다. 기존 용어 "디자인 패턴"은 그대로 쓴다.
  - MVP에서는 "컨트롤러"라는 말을 프레젠터 대신 쓰지 않는다(hook의 MVC 비교 문장만 예외)
  - "수동적인 뷰"는 설명으로만 쓴다. Fowler의 변형 이름 "Passive View"는 화면 · 나레이션에 넣지 않는다
  - 약속은 처음 한 번 "약속, 흔히 인터페이스라고 해요"로 말하고, 그 뒤로는 "약속"으로 쓴다
- **역할 분담 표현**: 형식 검사(`@` 확인)는 프레젠터, 회원 확인은 모델이다. 단정하지 않고 "입력 형식 검사는 기본적으로 프레젠터가 맡아요"처럼 완화한다.
- **읽는 법**: 씨에스, 엠브이피, 엠브이씨, 모델, 뷰, 프레젠터, 탈리전트, 유저 모델, 파인드 네임, 로그인 프레젠터, 온 로그인, 쇼 에러, 쇼 웰컴, 로그인 뷰, 페이크 뷰, 로그, 쇼 리절트, 인터페이스. TTS로 들어 보고 어색한 것만 고친다.
- **색**: 모델(`userModel`, 그림의 모델 상자) k1 파랑, 뷰(`loginView`, `fakeView`) k2 초록, 프레젠터(`LoginPresenter`) k3 보라. hook 칩, roles 그림, 코드 강조, contract 표에서 같은 색을 쓴다.
- **예제와 헬퍼** (헬퍼 모듈은 고치지 않는다)
  - 실행 예제는 모두 `jsrun`을 쓴다. impl 장면의 `userModel` · `LoginPresenter` · `loginView`는 test · contract · trap 장면에 `pre`(보이지 않는 앞 코드)로 다시 넣는다. test · contract에는 `fakeView`(와 `log`)도 화면에 보여 준다. contract에서 `fakeView`가 화면에 다시 나오지 않으면 `pre`로 넣는다. `pre`에는 출력하는 코드를 넣지 않는다
  - trap 장면의 ✗ 코드(`showResult`)는 `jsshow`로 표시만 한다. ✓ 쪽은 `LoginPresenter`의 판단 부분(`if (name) … showWelcome / showError`)만 보여 주고, 실행은 `pre`의 전체 코드로 한다
  - test 장면은 `onLogin('minji')` 한 번만, contract 장면은 진짜 뷰 · 가짜 뷰에 `onLogin('minji@mail.com')`을 한 번씩 부른다. 두 장면은 각각 독립 실행이라 `log`는 장면마다 빈 배열에서 시작한다
- **장면별 기대 결과** (2026-12-08, Node.js v24.11.1에서 초안 코드로 확인함. 최종 문자열은 빌드 대조로 확정)
  - problem: `환영해요, 민지님` / `이메일 형식이 아니에요`
  - impl: `환영해요, 민지님` / `이메일 형식이 아니에요`
  - test: `[ '이메일 형식이 아니에요' ]`
  - contract: `환영해요, 민지님` / `[ '민지' ]`
  - trap: `없는 회원이에요`
  - hook · roles · tradeoff: 실행하지 않는다
- **초안 코드** (모든 줄 33자 이하로 확인함)

  ```js
  // problem
  const users =
    { 'minji@mail.com': '민지' };
  function onLoginClick(email) {
    if (!email.includes('@')) {
      console.log(
        '이메일 형식이 아니에요');
      return;
    }
    const name = users[email];
    console.log(name
      ? `환영해요, ${name}님`
      : '없는 회원이에요');
  }
  onLoginClick('minji@mail.com');
  onLoginClick('minji');

  // impl (마지막 네 줄을 뺀 부분이 test·contract·trap의 pre)
  const users =
    { 'minji@mail.com': '민지' };
  const userModel = {
    findName: email =>
      users[email] ?? null,
  };
  class LoginPresenter {
    constructor(view, model) {
      this.view = view;
      this.model = model;
    }
    onLogin(email) {
      const v = this.view;
      if (!email.includes('@'))
        return v.showError(
          '이메일 형식이 아니에요');
      const name =
        this.model.findName(email);
      if (name)
        return v.showWelcome(name);
      v.showError('없는 회원이에요');
    }
  }
  const loginView = {
    showError: msg =>
      console.log(msg),
    showWelcome: name =>
      console.log(
        `환영해요, ${name}님`),
  };
  const p = new LoginPresenter(
    loginView, userModel);
  p.onLogin('minji@mail.com');
  p.onLogin('minji');

  // test
  const log = [];
  const fakeView = {
    showError: m => log.push(m),
    showWelcome: n => log.push(n),
  };
  const p = new LoginPresenter(
    fakeView, userModel);
  p.onLogin('minji');
  console.log(log);

  // contract (fakeView 정의는 test와 같음)
  for (const view of
      [loginView, fakeView]) {
    new LoginPresenter(
      view, userModel,
    ).onLogin('minji@mail.com');
  }
  console.log(log);

  // trap — ✗ 표시용
  const loginView = {
    showResult(name) {
      if (name) console.log(…);
      else console.log(…);
    },
  };
  // trap — ✓ 실행
  const p = new LoginPresenter(
    loginView, userModel);
  p.onLogin('tom@mail.com');
  ```

  impl은 코드가 34줄이라 가장 빽빽하다. 한 카드에 다 넣지 않는다. `LoginPresenter`를 주 블록(`sm`)으로 두고, `userModel` · `loginView`는 짧은 보조 블록으로 함께 보여 준다. 그래도 넘치면 `userModel`을 roles 그림 아래로 옮기는 것을 검토한다. 장면 수는 그대로 둔다. 나레이션에서 말한 이름(`findName`, `showError`, `showWelcome`)은 반드시 화면에 남긴다.
  problem의 함수는 형식 검사와 회원 확인을 모두 하므로, impl에서 그 둘이 프레젠터와 모델로 갈라지는 모습이 자연스럽게 이어진다. problem은 `tom@mail.com`을 부르지 않는다. "없는 회원" 경우는 trap 장면에서 처음 실행한다.
- **사실 표현 주의** (기억에 의존해 쓰지 않는다. 대본 단계에서 확인한다)
  - 기원: Mike Potel, 「MVP: Model-View-Presenter — The Taligent Programming Model for C++ and Java」(Taligent, 1996). "발명했다"보다 "처음 이름 붙었다"로 말한다. 이후 Dolphin Smalltalk가 퍼뜨렸다는 내용은 영상에 넣지 않는다
  - "MVC에서 컨트롤러 자리를 프레젠터로 바꿨다"는 단순화한 설명이다. 원 문헌과 크게 어긋나지 않는지 확인하고, 어긋나면 "엠브이씨에서 갈라져 나온 패턴"으로 바꾼다
  - 장단점은 단정하지 않는다("항상 테스트가 쉬워진다" 금지 → "화면 없이 프레젠터를 테스트할 수 있어요")

## Testing Decisions

- **좋은 테스트의 기준**: 시청자가 화면에서 보는 결과를 검사한다. 즉 실제로 실행한 예제의 출력이 대본의 기대 결과와 같은지 본다. 헬퍼 내부나 HTML 마크업은 검사하지 않는다.
- **테스트 지점은 하나**: 빌드 자체다. `jsrun`이 출력을 대조하고, 기대와 다르면 빌드를 멈춘다. 기존 지점을 그대로 쓰고 새 지점은 만들지 않는다(다른 CS 편과 같은 방식).
- **대조 항목**: problem, impl, test, contract, trap. 실행하지 않는 hook · roles · tradeoff와 나레이션 문장("화면 없이 확인했어요" 등)은 수동 검토 대상이다.
- **헬퍼 회귀**: 헬퍼를 고치지 않으므로 회귀 확인은 필요 없다. 고치게 되면 `cs-revealing-module-shorts`와 `cs-mvc-shorts`를 다시 빌드해서 `index.html` · `examples.txt`에 `git diff`가 없는지 확인한다.
- **빌드 이후 검증** (`tools/verify-video.sh cs-mvp-shorts`)
  - HyperFrames check: 오류 0건, 레이아웃 겹침 · 넘침 없음. `line_unread` 경고는 허용한다
  - snapshot 시트를 직접 열어 모든 장면을 확인한다. impl과 contract는 390px 폭으로 줄여 모바일 가독성도 확인한다
  - 자막: 대사 중 자막 없는 시간 0초
  - 길이: 3분 이하
  - 렌더링 후 ffprobe: 1080×1920, 오디오 트랙 존재

## Out of Scope

- MVC와의 비교 장면, MVVM · Flux 등 다른 파생 패턴
- Fowler의 두 변형(Passive View / Supervising Controller)
- 안드로이드 · WinForms 같은 실무 프레임워크 예시
- TypeScript `interface`, Jest 같은 테스트 프레임워크
- 비밀번호 · 비동기 로그인(서버 요청) · 로딩 표시
- 이전 · 다음 CS 편과의 연결(예고, "지난 영상" 언급)

## Further Notes

- 업로드용 제목: `CS: MVP 패턴 | 자바스크립트 · 모델·뷰·프레젠터 · 가짜 뷰 테스트 · 장단점 #shorts`. 설명은 `docs/youtube-upload.md`의 "CS 시리즈" 형식을 따른다. 제목과 설명에 꺾쇠(`<`, `>`)를 쓰지 않는다.
- 참고 문서 (대본 단계에서 확인)
  - Mike Potel, MVP: Model-View-Presenter — The Taligent Programming Model for C++ and Java (1996)
  - Martin Fowler, GUI Architectures (2006): https://martinfowler.com/eaaDev/uiArchs.html
  - Model–view–presenter (Wikipedia): https://en.wikipedia.org/wiki/Model%E2%80%93view%E2%80%93presenter

## Comments

- 2026-12-08 구현 뒤 사용자 요청으로 고쳤다. 화면 코드만 보고 따라 할 수 있도록 장면 parts(모델과 뷰)를 더해 10장면이 됐다. contract에 `fakeView`를 보여 주고, trap의 ✗ · ✓ 코드에 맥락을 붙였다. 자세한 내용은 review.md "2차 검토"에 있다.
