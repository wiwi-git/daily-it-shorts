# 내용 검토: cs-mvc-shorts (MVC 패턴)

검토일: 2026-12-04 · 대상: `cs-mvc-shorts/script.json`, `cs-mvc-shorts/build.py`(화면·EXEC), `cs-mvc-shorts/examples.txt`, `.scratch/cs-mvc-shorts/spec.md`
실행 확인 환경: Node.js v24.11.1 (scratchpad 폴더에서 `examples.txt`의 실행 예제 4개를 다시 실행)
출처는 모두 2026-12-04에 새로 받아 원문 문장을 검색해 대조했다. Spring 문서는 레퍼런스 v7.1.0 페이지다.

> 주의: 스펙에 적힌 Reenskaug 페이지(`https://folk.universitetetioslo.no/trygver/themes/mvc/mvc-index.html`)와 `folk.uio.no` 주소는 오늘 **HTTP 404**였다. 내용은 Wayback Machine 사본(2026-01-08 저장본)으로 확인했다:
> https://web.archive.org/web/2025/https://folk.universitetetioslo.no/trygver/themes/mvc/mvc-index.html
> 1979년 노트 PDF(`1979/mvc-1/1979-05-MVC.pdf` 등)도 원래 주소는 404다.

## 요약

| 심각도 | 건수 |
|---|---|
| 필수(사실 오류) | 0 |
| 권장 | 5 |
| 선택 | 5 |

- 고전 MVC 흐름("컨트롤러가 입력을 받아 모델에 넘기고, 모델이 바뀌면 등록된 뷰들에 알린다")은 Smalltalk-80 MVC 설명과 맞는다. Spring MVC 설명("컨트롤러가 `Model`에 데이터를 담고 뷰 이름 문자열을 돌려주면, 그 이름으로 뷰를 찾아 렌더링")도 최신 레퍼런스와 맞는다.
- 화면 코드와 `examples.txt`는 일치하고, 다시 실행한 4개 결과가 모두 기대 출력과 같다. "남은 일 한 개", "운동만 목록에 들어가요", "결과는 아까와 같지만", "모델과 컨트롤러는 한 줄도 안 고쳤어요"도 실제 코드·출력과 맞다.
- 이전·다음 편 언급 없음. 나레이션에만 나오고 화면에 없는 내용도 없다.
- 고칠 만한 곳: 기원 연도·맥락("1979년 … 스몰토크의 화면을 만들며 처음 나왔어요"), "모델은 화면을 모르고 / 뷰는 입력을 몰라요"의 단정, 빈 값 검사를 컨트롤러에 넣는 것을 "흔한 실수"로 단정, 웹 장면의 "모델"이 두 뜻으로 섞이는 점.

---

## 권장

### 1. 기원: "1979년 … 스몰토크의 화면을 만들며 처음 나왔어요"

- **장면**: `hook` 나레이션, 화면 `.src` "Trygve Reenskaug, Xerox PARC(1979) · Smalltalk"
- **현재 문구**: "1979년 제록스 파크에서, 스몰토크의 화면을 만들며 처음 나왔어요."
- **근거**:
  - Reenskaug 본인 MVC 페이지(위 Wayback 주소): "I made the first implementation and wrote the original MVC note at Xerox PARC in 1978." 같은 페이지 강연 소개: "MVC was conceived in 1978 as the design solution to a particular problem." 페이지 제목도 "XEROX PARC 1978-79"이고, 노트 목록에는 "THING-MODEL-VIEW-EDITOR … Xerox PARC technical note May 1979"가 있다.
  - 같은 페이지: "Jim Althoff and others implemented a version of MVC for the Smalltalk-80 class library after I had left Xerox PARC". 즉 Smalltalk-80의 MVC는 본인이 떠난 뒤 다른 사람이 만든 변형이다.
  - 목적: "MVC was conceived as a general solution to the problem of u[sers controlling a large and complex data set]" / Wikipedia https://en.wikipedia.org/wiki/Model%E2%80%93view%E2%80%93controller (History): "created MVC while working on Smalltalk-79 … in the late 1970s", "structure any program where users interact with a large, convoluted data set".
- **판단**: 1979년은 노트가 나온 해라 틀렸다고 하긴 어렵다. 그러나 본인은 착안·첫 구현·첫 노트를 1978년이라고 적는다. "스몰토크의 화면을 만들며"는 원래 목적(사용자가 크고 복잡한 데이터를 보고 다루게 하는 일반 해법, 예시는 조선소 계획 시스템)과 다르게 들린다. 스몰토크 자체의 GUI를 만들다 생긴 것처럼 오해할 수 있다.
- **제안 수정**: 나레이션 "1970년대 말 제록스 파크에서, 스몰토크로 처음 제안됐어요." 또는 "1978년부터 79년까지 제록스 파크에서, 스몰토크로 처음 정리됐어요." 화면 `.src` "Trygve Reenskaug, Xerox PARC(1978–79) · Smalltalk". (스펙 지침대로 "발명"이 아닌 "제안"을 유지.)

### 2. "모델은 화면을 모르고" — 코드에는 `views` 배열이 있다

- **장면**: `roles` 나레이션·`.note`, `impl` 코드
- **현재 문구**: "모델은 화면을 모르고, 뷰는 입력을 몰라요." / 화면 "모델은 화면을 모르고 / 뷰는 입력을 모른다"
- **근거**: Wikipedia(Components > Controller): "the model is then responsible for telling its views to update." 고전 MVC에서 모델은 등록된 뷰(의존 객체) 목록을 갖고 알린다. 실제 `TodoModel`도 `views = []`를 갖고 `v.render(...)`를 부른다.
- **판단**: 뜻("모델은 뷰가 어떻게 그리는지 모른다")은 맞지만, 바로 다음 장면 코드에 `views`가 보여 입문자가 "화면을 모른다면서 뷰 목록을 갖고 있네?"라고 헷갈릴 수 있다.
- **제안 수정**: "모델은 뷰가 **어떻게 그리는지** 몰라요" 또는 "모델은 **렌더만 부를 뿐** 화면 모양은 몰라요". 화면 `.note` "모델은 화면 모양을 모르고 / 뷰는 입력을 모른다".

### 3. "뷰는 입력을 몰라요" — 원 설계와 Smalltalk-80 모두 단정하기 어렵다

- **장면**: `roles` 나레이션·`.note`, hook 칩 "컨트롤러 = 입력 받기"
- **근거**: Reenskaug 페이지: 첫 노트의 Editor는 "an ephemeral component that the View creates on demand as an interface between the View and the input devices", 또 "in my later MVC implementations, a view accepts and handles user input relevant to itself." Wikipedia: Smalltalk-80에서는 "each controller has one associated view and model" — 뷰와 컨트롤러가 짝으로 묶인다.
- **판단**: Smalltalk-80 해석에서 "입력 이벤트는 컨트롤러가 처리한다"는 맞다(Wikipedia: "A Smalltalk-80 controller handles user input events"). 그러나 "뷰는 입력을 모른다"는 원 설계보다 세다. 이 영상 예제 안에서는 정확하므로 큰 문제는 아니다.
- **제안 수정**: "뷰는 입력을 **컨트롤러에 맡겨요**" 또는 "뷰는 **기본적으로** 입력을 몰라요". 화면도 같이 맞춘다. 2번과 함께 고치면 문장: "모델은 화면 모양을 모르고, 뷰는 입력을 컨트롤러에 맡겨요."

### 4. "빈 값 검사 같은 규칙을 컨트롤러에 넣는 거예요"를 실수로 단정

- **장면**: `fat` 나레이션, ✗ 라벨 "컨트롤러에 규칙", EXEC 4번 "규칙은 컨트롤러가 아니라 모델에", tradeoff 단점 "규칙이 컨트롤러로 새기 쉽다"
- **현재 문구**: "흔한 실수가 있어요. 빈 값 검사 같은 규칙을 컨트롤러에 넣는 거예요."
- **근거**: Spring 레퍼런스 Method Arguments — https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-methods/arguments.html : `@ModelAttribute` 인자는 "with data binding and validation applied", `Errors`/`BindingResult`는 "errors from validation and data binding". 웹 MVC에서는 입력 형식 검사(빈 값·형식)를 컨트롤러 경계에서 하는 것이 공식적으로 지원되는 일반적인 방식이다. Wikipedia(Controller, WebObjects): "Much of the application-specific logic is found in the controller" — 프레임워크마다 나눔이 다르다.
- **판단**: "업무 규칙은 모델에"라는 결론은 맞고, 화면 warn에 "기본적으로"도 있다. 다만 예로 든 "빈 값 검사"는 입력 검증의 대표 사례라, 그것을 컨트롤러에 두는 것 자체를 "실수"라고 하면 웹 MVC 실무와 어긋난다. 스펙의 "사실 표현 주의"(단정 금지)에 비춰 완화가 필요하다.
- **제안 수정**: 나레이션 "흔한 실수가 있어요. 할 일 규칙을 하나둘 컨트롤러에 넣는 거예요. 이렇게 규칙이 쌓여 커진 컨트롤러를 흔히 팻 컨트롤러라고 불러요. 데이터의 규칙은 기본적으로 모델에 둬요." 예제(빈 값 검사)는 그대로 둬도 되며, "빈 값이면 넣지 않는다"를 할 일 목록의 **데이터 규칙**으로 소개하면 자연스럽다. EXEC 4번 "규칙은 기본적으로 모델에"(나레이션 "규칙은 컨트롤러가 아니라 모델에 둬요"도 "규칙은 기본적으로 모델에 둬요"로).

### 5. 스펙·설명란의 출처 링크가 죽어 있다

- **위치**: `.scratch/cs-mvc-shorts/spec.md` 참고 문서, 업로드 설명(`docs/youtube-upload.md` 형식으로 쓸 때)
- **근거**: `https://folk.universitetetioslo.no/trygver/themes/mvc/mvc-index.html`, `https://folk.uio.no/trygver/themes/mvc/mvc-index.html` 모두 2026-12-04 HTTP 404. Wayback 사본은 2026-01-08 저장본까지 있다.
- **제안 수정**: 설명란에 출처를 넣는다면 Wayback 주소(위)나 Wikipedia MVC 문서를 쓴다. 죽은 주소를 그대로 넣지 않는다.

---

## 선택

### 6. 웹 장면의 "모델"이 두 뜻으로 섞인다

- **장면**: `web` 나레이션 "컨트롤러가 모델에 데이터를 담고", 화면 흐름 `모델 데이터`
- **근거**: Spring Method Arguments(위 주소): `Model`은 "For access to the model that is used in HTML controllers and exposed to templates as part of view rendering." — 뷰에 넘길 데이터 그릇이다. 실제 데이터와 규칙은 `service.findAll()` 쪽에 있다.
- **판단**: 스펙도 "모델 데이터를 담아"로 말하라고 했다. 지금 나레이션은 앞 장면의 `TodoModel`(데이터와 규칙)과 같은 "모델"로 들린다. 화면은 이미 "모델 데이터"라 맞다.
- **제안 수정**: "요청이 오면 컨트롤러가 뷰에 넘길 데이터를 모델에 담고, 투두스라는 뷰 이름을 돌려줘요."

### 7. Spring 코드의 `service`가 선언되지 않았다

- **장면**: `web` 코드
- **근거**: Spring Return Values — https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-methods/return-types.html : `String`은 "A view name to be resolved with `ViewResolver` implementations and used together with the implicit model", 또 "can also programmatically enrich the model by declaring a `Model` argument". `@Controller`·`@GetMapping`·`Model` 인자·문자열 반환은 모두 문서와 맞다. Declaration — https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann.html : `@Controller`는 "indicating its role as a web component".
- **판단**: 표시 전용이고 `examples.txt`에도 "실행하지 않음"이 남아 있어 허용 가능. 그대로 컴파일되지는 않는다(`service` 필드·import 없음). 신경 쓰인다면 9줄 안에서 `// service: 주입받은 객체` 같은 주석을 넣거나, `service.findAll()` 대신 `List.of("우유 사기", "운동")`처럼 바로 데이터로 바꾼다(33자 이하 유지 필요).

### 8. "그러면 그 뷰가 에이치티엠엘을 만들어요"

- **장면**: `web` 나레이션
- **근거**: View Resolution — https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-servlet/viewresolver.html , DispatcherServlet — https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-servlet.html : "a central `Servlet`, the `DispatcherServlet`, provides a shared algorithm for request processing". 뷰 이름을 실제 뷰로 바꾸는 것은 `ViewResolver`, 요청 분배는 `DispatcherServlet`.
- **판단**: 스펙대로 두 이름을 뺀 단순화이며 틀린 말은 아니다. "그 이름의 뷰(템플릿)가 HTML을 만들어요" 정도로 하면 "이름 → 뷰를 찾는다"가 더 분명해진다. 스펙이 웹 장면에서만 "뷰(템플릿)"를 허용했으므로 화면 흐름 `뷰 "todos"`도 그대로 좋다.

### 9. 장단점 단정 정도

- **장면**: `tradeoff` 나레이션 "작은 프로그램엔 파일과 연결이 늘어 과하고"
- **판단**: 정리(outro)는 "과할 수 있어요"로 완화했는데 장단점 장면은 단정형이다. 화면 카드 "작은 프로그램엔 파일·연결이 늘어 과하다"도 같다. 일관되게 "과할 수 있다"로 맞추면 좋다. 장점 세 개("고칠 곳이 분명", "모델 하나를 뷰 여러 개가", "모델만 따로 테스트할 수 있다")는 Reenskaug의 "useful if the user needs to see the same model element simultaneously in different contexts"와도 맞고 단정도 적절하다.

### 10. 예제 세부 (문제없음 기록)

- **impl**: 원래 함수의 빈 값 검사가 `TodoModel`에서 빠졌지만, 입력 두 개에서는 출력이 같아 "결과는 아까와 같지만"은 정확하다(스펙의 의도된 생략, fat에서 모델로 복귀).
- **views**: 보이지 않는 `pre`는 출력이 없고 모델이 새로 만들어지므로, `onSubmit('우유 사기')` 한 번에 `목록: 우유 사기` / `남은 일: 1개` — "할 일 하나를 추가하자 목록과 남은 일 한 개가 함께 나와요"와 맞다. "남은 일"은 완료 개념이 없는 전체 개수지만 완료한 일이 없어 같다.
- **fat**: `'  '.trim() === ''`라 공백 입력이 걸러지고 `목록: 운동`만 나온다. "빈칸 입력은 모델이 걸러서, 운동만 목록에 들어가요"와 맞다.
- 코드 한 줄 33자 이하: 모두 지킴(한글 포함 문자 수 기준).

---

## 꼭 바꿀 것 (요약)

필수(사실 오류)는 없다. 반영을 권하는 순서:

1. hook: "1979년 … 스몰토크의 화면을 만들며 처음 나왔어요" → "1970년대 말 제록스 파크에서, 스몰토크로 처음 제안됐어요" + `.src` "(1978–79)"
2. roles: "모델은 화면을 모르고, 뷰는 입력을 몰라요" → "모델은 화면 모양을 모르고, 뷰는 입력을 컨트롤러에 맡겨요"(화면 `.note`도)
3. fat: "빈 값 검사 같은 규칙을 컨트롤러에 넣는 거예요"의 "실수" 단정 완화, "규칙은 컨트롤러가 아니라 모델에" → "규칙은 기본적으로 모델에"(나레이션·EXEC)
4. 설명란 출처는 404인 원 주소 대신 Wayback 사본이나 Wikipedia
5. (선택) web "모델에 데이터를 담고" → "뷰에 넘길 데이터를 모델에 담고", tradeoff "과하고" → "과할 수 있고"

나레이션을 바꾸면 `gen_vo.py` 재실행이 필요하고, outro 문장을 바꾸면 `EXEC_SAID`(현재 "엠브이씨는", "입력은", "뷰를", "규칙은", "웹", "작은")가 새 문장에도 그대로 있는지 확인한다.

---

## 반영 결과 (2026-12-04, 메인 세션)

- 1 반영: hook 나레이션 "1970년대 말 제록스 파크에서, 스몰토크로 처음 제안됐어요", 화면 출처 `Xerox PARC(1978–79)`
- 2·3 반영: roles 나레이션·메모 "모델은 화면 모양을 모르고, 뷰는 입력을 컨트롤러에 맡겨요"
- 4 반영: fat 나레이션 "할 일의 규칙을 하나둘 컨트롤러에 넣는 거예요 … 빈 값은 넣지 않는다 같은 데이터 규칙은, 기본적으로 모델에 둬요". outro 나레이션·EXEC 4번 "규칙은 기본적으로 모델에"
- 5 반영: 스펙 참고 문서와 youtube.md 근거를 Wayback 사본·Wikipedia로
- 6 반영: web 나레이션 "컨트롤러가 뷰에 넘길 데이터를 모델에 담고"
- 7 반영: `service.findAll()` → `List.of("우유 사기", "운동")` (선언 안 된 이름 제거, 33자 이하)
- 8 반영: "그러면 그 이름의 뷰가 에이치티엠엘을 만들어요"
- 9 반영: tradeoff 나레이션·카드 "과할 수 있고 / 과할 수 있다"
- 10: 변경 없음(문제없음 기록)
- 음성 재생성 → 빌드·check·자막·스냅샷 확인 → 재렌더링(2:15)
