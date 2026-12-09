# MVVM 쇼츠 사실 검토

조사일: 2026-12-09. 공식 문서 → 원저자 1차 글 → Fowler → 위키백과 순으로 우선했다. 인용은 출처당 15단어 미만 1개 이하, 나머지는 요약.

## 출처 목록

| 약칭 | URL | 날짜/버전 | 성격 |
|---|---|---|---|
| G2005 | https://learn.microsoft.com/en-us/archive/blogs/johngossman/introduction-to-modelviewviewmodel-pattern-for-building-wpf-apps | 원 게시 2005-10-08 (Microsoft Learn 아카이브, `ms.date`) | 1차(원저자) |
| G2006 | https://learn.microsoft.com/en-us/archive/blogs/johngossman/advantages-and-disadvantages-of-m-v-vm | 2006-03-04 | 1차(원저자) |
| MS-MVVM | https://learn.microsoft.com/en-us/dotnet/architecture/maui/mvvm | Enterprise Application Patterns using .NET MAUI, ms.date 2024-09-10 (2026-12-04 갱신) | 공식 |
| MS-BIND | https://learn.microsoft.com/en-us/dotnet/maui/xaml/fundamentals/mvvm | Data binding and MVVM, .NET MAUI 10, ms.date 2026-11-28 | 공식 |
| MS-VALID | https://learn.microsoft.com/en-us/dotnet/architecture/maui/validation | ms.date 2024-05-30 (2026-12-04 갱신) | 공식 |
| AND-ARCH | https://developer.android.com/topic/architecture | Last updated 2026-10-05 | 공식 |
| AND-VM | https://developer.android.com/topic/libraries/architecture/viewmodel | Last updated 2026-12-02 | 공식 |
| VUE2 | https://v2.vuejs.org/v2/guide/instance.html | Vue 2 문서(EOL) | 공식(구버전) |
| VUE3 | https://vuejs.org/guide/introduction.html 외 | Vue 3 현행 문서 | 공식 |
| F-PM | https://martinfowler.com/eaaDev/PresentationModel.html | 2004-07-19 | 해설(Fowler) |
| F-GUI | https://martinfowler.com/eaaDev/uiArchs.html | 2006-07-18 | 해설(Fowler) |
| F-PV | https://martinfowler.com/eaaDev/PassiveScreen.html | 2006-07-18 | 해설(Fowler) |
| WIKI | https://en.wikipedia.org/wiki/Model%E2%80%93view%E2%80%93viewmodel | 2026-12 열람 | 해설(2차) |

## 판정표

| # | 주장 | 판정 | 출처 URL | 출처 성격 | 근거 요약 |
|---|---|---|---|---|---|
| 1a | 2005년 마이크로소프트의 존 고스먼이 MVVM을 소개했다 | **지지** ("소개/발표" 표현일 때) | G2005, WIKI | 1차 / 해설 | 글 게시일 2005-10-08 확인. 고스먼은 WPF 디자인 도구 "Sparkle"(Expression Blend 전신) 패널을 이 패턴으로 만들었다고 설명. 위키백과는 그를 WPF·Silverlight 아키텍트로 소개하며 블로그에서 "announced"했다고 씀 |
| 1b | 고스먼이 MVVM을 "발명/창시"했다 | **완화 필요** | WIKI | 해설 | 위키백과는 고안자를 MS 아키텍트 Ken Cooper·Ted Peters로, 고스먼은 "발표"한 사람으로 적음(이 부분은 출처가 약함). "만들었다" 대신 "처음 공개적으로 소개했다"가 안전 |
| 1c | MVVM은 Fowler의 Presentation Model(2004)의 변형 | **지지(단서 필요)** | F-PM, WIKI, G2005 | 해설 / 1차 | Fowler PM 페이지(2004-07-19)가 "Also Known as … MVVM"으로 명시. 위키백과도 PM 기반이라 함. 단 고스먼 본인 2005년 글은 MVVM을 **MVC의 변형/개량**으로 소개하고 PM을 직접 언급하지 않음 |
| 2 | 고스먼은 2006년 "단순한 UI에는 과하다"고 했다 | **지지** | G2006 | 1차 | "For simple UI, M-V-VM can be overkill." 또 큰 앱에선 ViewModel을 처음부터 적절히 일반화하기 어렵다고 함 |
| 3a | 뷰는 뷰모델의 상태(속성)에 바인딩되고, 상태가 바뀌면 변경 알림으로 자동 갱신 | **지지** | MS-MVVM | 공식 | 뷰모델은 뷰가 바인딩할 속성·커맨드를 제공하고 변경 알림 이벤트로 뷰에 상태 변화를 알림. 뷰에 노출되는 클래스는 `INotifyPropertyChanged` 구현 |
| 3b | 사용자 동작은 커맨드로 뷰모델에 전달 | **지지** | MS-MVVM, G2005 | 공식 / 1차 | 뷰모델이 커맨드를 제공하고 뷰가 바인딩. 고스먼 예시도 ViewModel이 Commands를 노출 |
| 3c | 뷰모델은 뷰를 모른다 / 뷰는 뷰모델을 안다 | **지지** | MS-MVVM | 공식 | 뷰→뷰모델→모델 방향으로만 "안다". 문서 표현: "the view model is unaware of the view" |
| 4 | 뷰모델은 화면 없이 단위 테스트 가능 | **지지** | MS-MVVM, G2006 | 공식 / 1차 | MS: 뷰 없이 뷰모델·모델의 단위 테스트를 만들 수 있고, 뷰가 쓰는 기능과 똑같이 검증 가능. 고스먼: UI 자동화 없이 테스트 가능 |
| 5a | 데이터 바인딩 때문에 디버깅이 어렵다 | **지지(완화 권장)** | G2006 | 1차 | 바인딩은 선언적이라 중단점 찍는 명령형 코드보다 디버깅이 어렵다고 함(단 이벤트가 많으면 큰 차이 없을 수도 있다고 덧붙임). "더 어려울 수 있다" 정도로 |
| 5b | 작은 화면에는 과하다 | **지지** | G2006, WIKI | 1차 / 해설 | 2번과 같음. 추가로 바인딩이 많으면 메모리·성능 부담도 언급 |
| 6 | 모델은 데이터와 규칙만 알고 뷰·뷰모델을 모른다 | **지지** | MS-MVVM, G2005 | 공식 / 1차 | MS: 모델은 비시각적 클래스, 데이터 모델 + 비즈니스·검증 로직 포함, "model is unaware of the view model". 고스먼: 모델은 UI와 완전히 독립 |
| 7a | 표시용 텍스트 만들기 같은 프레젠테이션 로직은 뷰모델에 | **지지** | MS-MVVM | 공식 | 요약: 뷰모델은 "presentation logic and state"를 담당. 두 속성을 합쳐 표시하기 쉽게 만드는 등 데이터 변환을 뷰모델에 두라고 권장 |
| 7b | 입력 검증(이메일 형식 등)을 뷰모델에 두어도 된다 | **지지(단서)** | MS-VALID, MS-MVVM | 공식 | eShop 예시는 뷰모델 속성을 `ValidatableObject<T>`로 두고 뷰모델에서 검증 실행. 한편 모델 설명에도 "검증 로직" 포함. → 화면 입력 형식 검사는 뷰모델, 도메인 규칙은 모델이 일반적 |
| 8 | MVP의 프레젠터는 뷰에 지시(뷰 메서드 호출)하고, 뷰모델은 자기 상태만 바꾸며 뷰가 바인딩으로 따라온다 | **지지(MVP 쪽은 "주로" 완화)** | F-PV, F-GUI, F-PM, MS-MVVM | 해설 / 공식 | Fowler: Passive View에서는 컨트롤러가 위젯 상태를 전부 직접 제어. Supervising Controller형 MVP는 단순 동기화는 뷰가 바인딩으로 하고 복잡한 것만 프레젠터가 처리 → "항상"은 아님. PM(=MVVM)은 뷰와 독립적인 상태를 갖고 대신 동기화 장치가 필요. MS: 뷰모델은 뷰를 모름 |
| 9a | 안드로이드 공식 가이드는 ViewModel(상태 홀더)을 권장 | **지지** | AND-ARCH, AND-VM | 공식 | UI 레이어 = UI 요소 + 상태 홀더(ViewModel 등), 단방향 데이터 흐름(UDF) 권장. **"MVVM"이라는 단어는 가이드·ViewModel 개요·UI 레이어 페이지 어디에도 없음** |
| 9b | 안드로이드 Jetpack ViewModel = 고전 MVVM | **완화 필요** | AND-ARCH | 공식 | 공식 용어는 "state holder"와 UDF. 뷰모델이 UI 상태를 노출하고 UI가 관찰한다는 점은 MVVM과 닮았지만 공식 문서는 MVVM이라 부르지 않음 |
| 9c | Vue는 MVVM에서 영감을 받았다 | **완화 필요(구버전 한정)** | VUE2, VUE3 | 공식 | Vue 2 문서: MVVM과 엄밀히 연관되진 않지만 설계가 부분적으로 영감을 받음, 인스턴스를 관례상 `vm`이라 부름. **Vue 3 현행 문서(intro·application·reactivity·glossary·FAQ)에는 MVVM 언급 없음** |

## 대본 반영 제안

- **기원**: "2005년, 마이크로소프트의 존 고스먼이 블로그에서 MVVM을 소개했어요." — "만들었다/발명했다"는 피한다.
  필요하면 "마틴 파울러가 말한 프레젠테이션 모델과 같은 계열이에요." (Fowler 페이지가 MVVM을 같은 이름으로 명시)
- **핵심 정의**: "뷰는 뷰모델의 상태에 바인딩돼 있어서, 상태가 바뀌면 화면이 자동으로 따라 바뀌어요. 버튼 같은 사용자 동작은 커맨드로 뷰모델에 전달돼요. 뷰모델은 뷰를 전혀 몰라요."
- **모델**: "모델은 데이터와 비즈니스 규칙만 알아요. 뷰도, 뷰모델도 모르죠."
- **프레젠테이션 로직 위치**: "이메일 형식 검사나 화면에 보여 줄 문구 만들기는 뷰모델이 맡아요." (도메인 규칙 검증은 모델에도 둘 수 있다는 점은 굳이 말하지 않아도 되지만, "검증은 무조건 뷰모델"처럼 단정하지 말 것)
- **테스트**: "뷰모델은 화면 없이도 단위 테스트할 수 있어요."
- **MVP 비교**: "MVP의 프레젠터는 주로 뷰의 메서드를 불러서 화면을 직접 바꿔요. 반면 뷰모델은 자기 상태만 바꾸고, 뷰가 바인딩으로 따라와요." ("주로" 또는 "보통" 유지)
- **단점**: "바인딩은 흐름이 눈에 안 보여서 디버깅이 더 어려울 수 있고, 작은 화면에는 오히려 과할 수 있어요. 고스먼 본인도 단순한 UI엔 과하다고 했죠."
- **현재 쓰임**: "WPF·.NET MAUI 같은 마이크로소프트 플랫폼에서 대표적인 패턴이고, 안드로이드 공식 가이드도 뷰모델이 화면 상태를 들고 UI가 그걸 보여 주는 구조를 권장해요."
  - 안드로이드를 "MVVM을 공식 채택"이라고 말하지 말 것(공식 문서는 MVVM 단어를 안 씀).
  - Vue를 언급하려면 "예전 Vue 2 문서는 MVVM에서 부분적으로 영감을 받았다고 했어요" 정도로 한정하거나 빼는 편이 안전.
