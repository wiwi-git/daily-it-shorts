# 내용 검토: cs-mvp-shorts (MVP 패턴)

검토일: 2026-12-08 · 대상: `script.json`, `build.py`, `examples.txt`, `spec.md`, GLOSSARY(MVP 패턴 · 프레젠터 · 모델 · 뷰)

> 별도 에이전트 검토는 auto mode가 에이전트 호출을 확인하지 못해(훅이 호출 내용을 바꿈) 실행하지 못했다. 그래서 이번 검토는 구현한 세션이 직접 했다. 따라서 "구현과 분리된 눈"이라는 조건은 채우지 못했다.

## 요약 판정

**사실 오류는 없다.** 출처, MVC와의 관계, 가짜 뷰 테스트, "인터페이스"라는 말은 모두 자료로 뒷받침된다. 나레이션과 실행 결과도 모두 일치한다. 다만 한 곳은 특정 변형에서만 맞는 말을 단정했다.

필수 수정 0건 · 권장 2건 · 참고 3건.

## 지적 사항

### 1. [권장] roles · outro — "뷰와 모델은 서로 몰라요"

- **문제 텍스트**: roles 나레이션 "뷰와 모델은 서로 몰라요", outro 나레이션 "뷰와 모델은 서로 모르고", GLOSSARY 뷰 · MVP 패턴 정의
- **근거**: Fowler, Passive View(https://martinfowler.com/eaaDev/PassiveScreen.html)는 "뷰와 모델 사이에 의존이 없다"를 Passive View의 특징으로 든다. 그리고 대부분의 MVC 계열 구성과 다르다고 말한다. 같은 저자의 GUI Architectures(https://martinfowler.com/eaaDev/uiArchs.html)에서 Supervising Controller 변형은 뷰가 간단한 매핑으로 모델에서 직접 갱신할 수 있다. 그래서 MVP 전체에 대해 단정하기는 어렵다.
- **수정안**: 두 나레이션에 "기본적으로"를 넣는다. GLOSSARY의 뷰 · MVP 패턴 정의도 같이 고친다. 화면 문구는 짧게 그대로 둔다.

### 2. [권장] GLOSSARY — "1996년 Mike Potel이 처음 이름 붙였다"

- **근거**: Wikipedia(https://en.wikipedia.org/wiki/Model%E2%80%93view%E2%80%93presenter)에 따르면 MVP는 1990년대 초 Taligent에서 나왔고, CTO Mike Potel의 문서로 널리 알려졌다. Fowler도 IBM과 Taligent에서 처음 나타났고 주로 Potel 문서로 인용된다고 쓴다. "처음 이름 붙였다"보다 "널리 알렸다"가 정확하다. 대본의 "정리해 알렸어요"는 이미 맞게 쓰여 있다.
- **수정안**: GLOSSARY를 "1990년대 Taligent에서 나왔고, 1996년 Mike Potel의 문서로 널리 알려졌다"로 바꾼다.

### 3. [참고] hook — "엠브이씨를 바탕으로, 컨트롤러 대신 프레젠터를 뒀어요"

- **근거**: 위키백과의 Potel 문서 소개는 MVP를 Smalltalk MVC를 일반화한 것으로 본다. Fowler는 프레젠터가 컨트롤러와 비슷하지만 사용자 동작을 처음 받는 일은 하지 않는다고 설명한다. 단순화한 설명이지만 틀리지 않았다.
- **조치**: 그대로 둔다.

### 4. [참고] contract — "이런 약속을 흔히 인터페이스라고 해요"

- **근거**: Osmani, Learning JavaScript Design Patterns의 MVP 절은 자바스크립트에 interface 문법이 없으니 프로토콜에 가깝지만, 인터페이스라고 불러도 무리가 없다고 쓴다. 위키백과도 뷰를 "수동적인 인터페이스"로 정의한다.
- **조치**: 그대로 둔다.

### 5. [참고] test · tradeoff — 화면 없이 프레젠터를 테스트

- **근거**: 위키백과는 MVP가 자동화된 단위 테스트를 쉽게 하려고 만들어졌다고 쓴다. Fowler의 Humble View 절도 테스트하기 어려운 뷰의 동작을 줄이는 흐름으로 설명한다. 장단점 카드도 단정 표현 없이 이와 맞는다.
- **조치**: 그대로 둔다.

## 나레이션 ↔ 화면 ↔ 실행 결과 대조

| 장면 | 나레이션이 부르는 이름 · 결과 | 화면 | 실행 결과(examples.txt) |
|---|---|---|---|
| problem | 온 로그인 클릭 | `onLoginClick` | `환영해요, 민지님` / `이메일 형식이 아니에요` |
| roles | 유저 모델, 파인드 네임, 널, 쇼 에러, 쇼 웰컴 | 그림 + `userModel` 코드 | 실행 안 함 |
| impl | 로그인 뷰, 로그인 프레젠터, 온 로그인 | `loginView` · `LoginPresenter` | `환영해요, 민지님` / `이메일 형식이 아니에요` |
| test | 로그 배열, 페이크 뷰, 민지 → "이메일 형식이 아니에요" | `log` · `fakeView` | `[ '이메일 형식이 아니에요' ]` |
| contract | 쇼 에러 · 쇼 웰컴, 환영 문구와 민지 | 약속 표 + 코드 | `환영해요, 민지님` / `[ '민지' ]` |
| trap | 쇼 리절트, 이프, 탐 → 없는 회원이에요 | `showResult` · `tom@mail.com` | `없는 회원이에요` |

정리 장면에서 나레이션 "페이크 뷰로"와 화면 "가짜 뷰로"가 어긋나 있었다. 나레이션을 "가짜 뷰로"로 고쳤다.

## 반영 결과

- 1 반영: roles · outro 나레이션에 "기본적으로"를 넣고 음성을 다시 만들었다. GLOSSARY 뷰 · MVP 패턴 정의도 고쳤다
- 2 반영: GLOSSARY MVP 패턴의 출처 문장을 고쳤다
- 3~5: 고치지 않음(근거 있음)

---

# 2차 검토: 최신 · 공식 자료 대조와 코드 따라 하기 (2026-12-08)

## 대조한 자료

| 자료 | 성격 | 확인한 것 |
|---|---|---|
| Mike Potel, *MVP: Model-View-Presenter — The Taligent Programming Model for C++ and Java* (© Taligent 1996), http://www.wildcrest.com/Potel/Portfolio/mvp.pdf | 1차 자료(원문) | MVP를 "Smalltalk 고전 MVC의 일반화"로 소개한다. 프레젠터는 "고전 Smalltalk 컨트롤러를 앱 수준으로 끌어올린 것"이다. 원문에는 수동적인 뷰나 가짜 뷰 테스트 이야기가 없다 |
| Microsoft Learn, MSDN Magazine 2010-09 "Better Web Forms with the MVP Pattern" | 공식(Microsoft 문서, 보관본) | 컨트롤러를 프레젠터로 "이름을 바꿨다"고 쓴다. 뷰의 세부를 인터페이스로 추상화해 프레젠터를 재사용 · 테스트하기 쉽게 한 것이 핵심 혁신이라고 한다 |
| Martin Fowler, GUI Architectures · Passive View (2006) | 표준 해설 | Passive View에서는 뷰와 모델 사이에 의존이 없다. Supervising Controller에서는 뷰가 모델에서 직접 갱신할 수 있다 |
| Android Developers, 앱 아키텍처 가이드(현재판) · android/architecture-samples | 공식(최신) | 지금 권장 구조는 화면마다 ViewModel(상태 홀더)을 두는 방식이다. MVP를 현재 권장안으로 소개하지 않는다 |
| MDN, Nullish coalescing operator (`??`) | 공식 레퍼런스 | 왼쪽이 `null` · `undefined`일 때만 오른쪽을 돌려준다. 2020년 7월부터 주요 브라우저에서 쓸 수 있다(Baseline). `users[email] ?? null`이 없는 회원에게 `null`을 돌려주는 동작과 맞는다 |
| Osmani, Learning JavaScript Design Patterns (MVP 절) | 해설서 | JS에는 interface 문법이 없으니 프로토콜에 가깝지만 "인터페이스"라 불러도 된다 |

## 지적 사항

### 6. [권장] hook — "뷰는 시키는 대로 그리기만 하고, 판단은 프레젠터가 해요"

- **문제**: 바로 뒤에 "1996년 포텔이 정리"가 이어져서, 수동적인 뷰가 원래 정의처럼 들린다. 하지만 Potel 원문에는 그런 내용이 없다. 뷰를 인터페이스로 두고 테스트하는 방식은 뒤의 해석(Microsoft 2010, Fowler 2006)이다.
- **반영**: "흔히 뷰는 시키는 대로 그리기만 하고, …"로 바꿨다.

### 7. [참고] hook — "엠브이씨를 바탕으로, 컨트롤러 대신 프레젠터를 뒀어요"

- Potel 원문("MVC의 일반화", "이런 컨트롤러를 프레젠터라 부른다")과 Microsoft 문서("컨트롤러를 프레젠터로 이름을 바꿨다")가 직접 뒷받침한다. 고치지 않는다.

### 8. [참고] 최신성 — MVP가 지금의 권장 구조라고 말하지 않는다

- Android 공식 가이드는 현재 ViewModel 기반 구조를 권장한다. 영상은 MVP를 지금의 표준이라고 말하지 않으므로 고칠 곳은 없다. 이 사실은 업로드 설명에도 넣지 않는다(스펙 범위 밖: 안드로이드).

## 코드 따라 하기 개선 (사용자 요청)

화면에 나오는 코드만 보고도 그대로 쳐서 실행할 수 있게, 보이지 않던 코드를 화면에 꺼냈다.

| 장면 | 전 | 후 |
|---|---|---|
| roles → **parts(새 장면)** | `userModel` 코드가 구조 그림 아래에 끼어 있었고, 구현 장면에는 없었다 | 구조는 그림만 남겼다. 새 장면 "모델과 뷰"에서 `userModel` · `loginView` 전체 코드를 큰 글자로 보여 준다 |
| impl | 뷰 + 프레젠터 + 실행이 한 화면에 28px로 빽빽했다 | 프레젠터 + 실행만 30px로 보여 준다(모델 · 뷰는 바로 앞 장면) |
| contract | `fakeView` · `log`를 숨긴 코드(`pre`)로만 쓰고 있었다 | `fakeView` 정의를 반복문 위에 함께 보여 준다 |
| trap ✗ | 어느 객체 소속인지 모르는 `showResult` 조각이었다 | `const badView = { showResult… }` 객체 전체를 보여 준다 |
| trap ✓ | 들여쓰기가 남은 3줄 조각이었다 | `// LoginPresenter의 onLogin 안` 주석과 `const name = …`부터 보여 준다 |

장면은 9개에서 10개가 됐고(진행 칸은 그대로 5칸, STEP 2에 장면 3개), 길이는 2:22에서 2:36이 됐다. 예제 5개는 다시 실행해 대조했다. 결과는 같다.
