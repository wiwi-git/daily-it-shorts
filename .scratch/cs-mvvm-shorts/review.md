# 내용 검토: cs-mvvm-shorts (MVVM 패턴)

검토일: 2026-12-09 · 대상: `script.json`, `build.py`, `examples.txt`, `spec.md`, GLOSSARY(MVVM 패턴 · 뷰모델 · 데이터 바인딩 · 모델 · 뷰)
자료 우선순위: 공식 문서(Microsoft Learn, Android Developers, Vue) → 원저자 1차 글(Gossman) → Fowler → Wikipedia. 자료별 판정표는 [research.md](research.md).

> 조사는 별도 에이전트가 최신 자료로 했다(2026-12-09 열람). 완성본 대본은 구현한 세션이 그 결과와 원문(Microsoft Learn MVVM 페이지, Gossman 2006)을 다시 열어 대조했다.

## 요약 판정

**사실 오류는 없다.** 단정이 강한 두 곳은 공식 · 1차 자료에 맞게 완화했다. 프레임워크 예시 하나는 공식 문서가 MVVM이라 부르는 쪽으로 바꿨다.

필수 0건 · 권장 3건(모두 반영) · 참고 5건.

## 대조한 자료

| 자료 | 성격 | 확인한 것 |
|---|---|---|
| Microsoft Learn, *Model-View-ViewModel* (Enterprise Application Patterns using .NET MAUI, 2026-12 갱신) | 공식(최신) | 뷰는 뷰모델을, 뷰모델은 모델을 "알지만" 뷰모델은 뷰를 모른다. 뷰 없이 뷰모델 · 모델의 단위 테스트를 만들 수 있다. 뷰모델 · 모델을 건드리지 않고 UI를 다시 만들 수 있다. 뷰모델은 속성 · 커맨드를 노출하고 변경 알림으로 뷰에 알린다 |
| Microsoft Learn, *Data binding and MVVM* (.NET MAUI 10) | 공식(최신) | 바인딩은 프레임워크(XAML)가 처리한다 |
| John Gossman, *Introduction to Model/View/ViewModel pattern for building WPF apps* (2005-10-08, Microsoft Learn 보관본) | 1차 | 2005년 블로그 글로 소개. Blend 전신(Sparkle)을 이 방식으로 만들었다 |
| John Gossman, *Advantages and disadvantages of M-V-VM* (2006-03-04) | 1차 | 코드비하인드의 연결 코드(glue code)를 줄이고 뷰모델은 UI 자동화 없이 테스트할 수 있다. 단순한 UI에는 과할 수 있고, 바인딩은 선언적이라 디버깅이 더 어렵다(이벤트가 많으면 큰 차이 없을 수도) |
| Android Developers, 앱 아키텍처 가이드 · ViewModel 개요 (2026-10 · 2026-12 갱신) | 공식(최신) | ViewModel(상태 홀더)과 단방향 데이터 흐름을 권장하지만 "MVVM"이라는 말은 쓰지 않는다 |
| Vue 2 문서(EOL) / Vue 3 현행 문서 | 공식 | Vue 2만 "MVVM에서 부분적으로 영감"이라고 썼고, Vue 3 문서에는 MVVM 언급이 없다 |
| Martin Fowler, Presentation Model(2004) · GUI Architectures · Passive View(2006) | 해설 | PM 페이지가 MVVM을 같은 계열로 적는다. Supervising Controller형 MVP에서는 단순 동기화를 뷰가 바인딩으로 한다 |

## 지적 사항

### 1. [권장 · 반영] roles — "프레젠터는 뷰에 지시하지만"

- **근거**: Fowler GUI Architectures — Supervising Controller형 MVP는 단순한 화면 동기화를 바인딩으로 한다. 프레젠터가 항상 뷰에 지시하는 것은 아니다.
- **반영**: 나레이션 "프레젠터는 **주로** 뷰에 지시하지만", 화면 메모 "프레젠터는 주로 뷰에 지시"로 고쳤다.

### 2. [권장 · 반영] tradeoff — "디버깅이 어렵고"

- **근거**: Gossman 2006 — 선언적 바인딩은 중단점 코드보다 디버깅이 어렵지만, 이벤트가 많은 코드와는 큰 차이가 없을 수도 있다고 덧붙인다.
- **반영**: 나레이션과 단점 카드를 "디버깅이 **어려울 수 있다**"로 고쳤다.

### 3. [권장 · 반영] parts 화면 메모 — "WPF · Vue 같은 프레임워크"

- **근거**: 현행 Vue 3 공식 문서는 MVVM을 언급하지 않는다(Vue 2 문서만 "부분적으로 영감"). 반면 Microsoft Learn은 .NET MAUI에서 MVVM과 바인딩을 직접 다룬다.
- **반영**: "WPF · .NET MAUI 같은 프레임워크가 해 준다"로 바꿨다. GLOSSARY 데이터 바인딩 정의도 같이 고쳤다.

### 4. [참고] hook — "2005년, 마이크로소프트의 존 고스먼이 소개했어요"

- **근거**: Gossman 2005 원문(2005-10-08). Wikipedia는 고안자를 따로(Ken Cooper · Ted Peters) 적고 Gossman을 "발표"한 사람으로 쓴다(근거가 약하다). 대본은 "만들었다"가 아니라 "소개했다"라서 맞다.
- **조치**: 그대로 둔다. GLOSSARY에 "발명이 아니라 소개"와 Presentation Model 계열임을 적었다.

### 5. [참고] hook · roles · outro — "뷰모델은 뷰를 몰라요"

- **근거**: Microsoft Learn MVVM 페이지가 그대로 쓴다(뷰모델은 뷰를 알지 못한다).
- **조치**: 그대로 둔다.

### 6. [참고] test — "결과가 상태로 남으니까, 가짜 뷰도 필요 없어요"

- **근거**: Microsoft Learn — 뷰 없이 뷰모델의 단위 테스트를 만들 수 있고, 뷰가 쓰는 기능을 그대로 확인할 수 있다. Gossman 2006 — UI 자동화 없이 테스트한다.
- **조치**: 그대로 둔다.

### 7. [참고] tradeoff — "뷰를 바꿔 끼울 수 있고, 바인딩이 연결 코드를 대신"

- **근거**: Microsoft Learn — 뷰모델 · 모델 코드를 건드리지 않고 UI를 다시 만들 수 있다. Gossman 2006 — 코드비하인드의 연결 코드를 줄이는 것이 MVVM의 목적이다.
- **조치**: 그대로 둔다.

### 8. [참고] tradeoff · outro — "작은 화면엔 과할 수 있어요"

- **근거**: Gossman 2006에서 단순한 UI에는 과할 수 있다고 직접 썼다.
- **조치**: 그대로 둔다. 안드로이드는 "MVVM을 공식 채택"했다고 말하지 않는다(영상에도 넣지 않음).

### 그 밖에 고친 것

- trap — "그러면 뷰모델이 뷰를 알게 되고"는 `console.log`가 뷰 객체가 아니라서 부정확하다. "뷰모델이 **뷰의 일까지 하게 되고**"로 고쳤다. 화면 설명도 "뷰의 일까지 하고, 남는 상태가 없다"로 맞췄다.
- 화면 코드 줄 형식 검사(`@` 확인)는 뷰모델에 두었다. Microsoft Learn 검증 예시(eShop)도 뷰모델에서 검증한다. 모델에도 검증 규칙을 둘 수 있으므로 대본에서 "검증은 항상 뷰모델"이라고 말하지 않는다.

## 나레이션 ↔ 화면 ↔ 실행 결과 대조

| 장면 | 나레이션이 부르는 이름 · 결과 | 화면 | 실행 결과(examples.txt) |
|---|---|---|---|
| problem | 온 로그인 클릭 | `onLoginClick` | `환영해요, 민지님` / `이메일 형식이 아니에요` |
| roles | 로그인 명령, 메시지, 바인딩 | 그림(`login(email) 명령`, `message 바인딩`, `findName`) | 실행 안 함 |
| parts | 유저 모델, 파인드 네임, 널, 바인드, 셋 | `userModel` · `ViewModel` | 실행 안 함 |
| impl | 로그인 뷰모델, 메시지, 로그인, 셋, 바인드 | `LoginViewModel` + 실행 줄 | `환영해요, 민지님` / `이메일 형식이 아니에요` |
| test | 민지 → 이메일 형식이 아니에요 | `vm.login('minji')`, `vm.message` | `이메일 형식이 아니에요` |
| swap | 알림, 두 번째 뷰, 민지 메일 → 두 뷰가 환영 문구 | 두 `bind` | `환영해요, 민지님` / `[알림] 환영해요, 민지님` |
| trap | 콘솔 로그, 셋, 탐 → 없는 회원이에요 | ✗ `console.log` · ✓ `this.set` | `없는 회원이에요` |

나레이션 문장과 결과가 모두 일치한다.
