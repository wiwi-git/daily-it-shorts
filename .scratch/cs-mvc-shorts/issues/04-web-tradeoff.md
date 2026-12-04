# 04: STEP 4 웹 MVC + STEP 5 장단점

**What to build:** web과 tradeoff 장면을 대본 → 음성 → 화면까지 완성한다.

- web: 흐름 그림(요청 → 컨트롤러 → 모델 데이터 → 뷰 이름 → HTML) + Spring MVC 표시용 자바 코드(`@Controller`, `@GetMapping("/todos")`, `model.addAttribute`, `return "todos"`). 실행하지 않고 `examples.txt`에 "실행하지 않음"으로 남긴다. `.note`: 웹 MVC에서는 컨트롤러가 뷰를 고르고, 뷰가 모델에 등록해 알림을 받지 않는다. Spring의 `Model`은 "모델 데이터를 담아"로 말하고, `DispatcherServlet`·`ViewResolver` 이름은 넣지 않는다
- tradeoff: `.vs` 카드 두 장. 장점(고칠 곳이 분명 / 모델 하나에 뷰 여러 개 / 모델만 따로 테스트 가능), 단점(작은 프로그램엔 과함 / 규칙이 컨트롤러로 새기 쉬움). 단정 표현 금지

**Blocked by:** 01

**Status:** resolved

- [x] web 장면의 흐름 설명이 Spring Web MVC 공식 문서와 어긋나지 않는다
- [x] 컨트롤러 색(k3)이 다른 장면과 같다
- [x] 화면에 없는 이름을 나레이션이 부르지 않는다
- [x] HyperFrames check에서 두 장면의 겹침·넘침이 없다
- [x] 코드 한 줄 33자 이하

## Comments
- 2026-12-04 구현·빌드 대조·검증 완료.
