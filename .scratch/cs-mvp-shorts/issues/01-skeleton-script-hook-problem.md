# 01: 프로젝트 골격 + 대본 전체 + 도입·STEP 1 문제

**What to build:** 가장 최근 CS 영상 `cs-revealing-module-shorts`의 음성 생성·빌드 스크립트(`N.load(speed=1.2)`, TTS `+34%`)를 복사해 `cs-mvp-shorts` 영상 프로젝트를 만든다. 상단 바 브랜드는 `MVP <em>패턴</em> 정리`이고 진행 표시는 5칸이다(problem→1, roles·impl→2, test·contract→3, trap→4, tradeoff→5, hook·outro는 칸 없음).

이 티켓에서 **영상 전체 대본**(hook, problem, roles, impl, test, contract, trap, tradeoff, outro)을 먼저 쓰고, 음성으로 길이를 확인한다(목표 2:30 안팎, 3분 이하). 그다음 도입과 STEP 1을 대본 → 음성 → 화면까지 만든다. 나머지 장면은 제목만 있는 자리표시 화면으로 둔다.

- hook(학술적 도입): pill `CS · 디자인 패턴`, 150px `MVP <em>패턴</em>`. 정의 "프로그램을 모델 · 뷰 · 프레젠터 세 역할로 나누는 패턴". MVC에서 컨트롤러 자리를 프레젠터로 바꿨고, 뷰는 시키는 대로 그리기만 한다. 칩 `모델` · `뷰` · `프레젠터`(k1·k2·k3). 출처 `Mike Potel, Taligent(1996)`
- problem: `onLoginClick(email)` 한 함수가 형식 검사 · 회원 확인 · 출력을 모두 한다. 결과 `환영해요, 민지님` / `이메일 형식이 아니에요`. `.warn`: 결과를 화면에 바로 찍으니 검사만 따로 테스트할 수 없다
- 예시: 로그인 폼. 회원 `minji@mail.com` → `민지`, 입력 `minji@mail.com` · `minji` · `tom@mail.com`. 역할 색(모델 k1 · 뷰 k2 · 프레젠터 k3)을 처음부터 고정한다
- 대본은 스펙의 "사실 표현 주의"와 "참고 문서"를 따른다. 출처(Potel 1996)와 "엠브이씨에서 컨트롤러 자리를 프레젠터로 바꿨다"는 표현을 자료와 대조하고, 어긋나면 "엠브이씨에서 갈라져 나온 패턴"으로 바꾼다

**Blocked by:** None (can start immediately)

**Status:** resolved

- [x] 새 영상 프로젝트가 `cs-revealing-module-shorts`의 음성 생성·빌드 스크립트를 기반으로 만들어지고, 디자인 토큰·글꼴·모션은 그대로다
- [x] problem 예제가 `jsrun`으로 실행·대조되고, 기대 결과를 일부러 틀리게 바꾸면 빌드가 멈춘다
- [x] 대본 전체가 GLOSSARY 표기(MVP 패턴, 모델, 뷰, 프레젠터)를 따른다. 프레젠터를 "컨트롤러"로 부르지 않고(hook의 MVC 비교 문장만 예외), "Passive View"라는 이름을 쓰지 않는다
- [x] 영어는 한글 발음으로 쓴다(씨에스, 엠브이피, 탈리전트, 유저 모델, 파인드 네임, 로그인 프레젠터, 온 로그인, 쇼 에러, 쇼 웰컴, 페이크 뷰 등)
- [x] 대본에 편 번호·이전 편 언급·다음 편 예고가 없다. MVC는 hook과 roles에서만 짧게 언급한다
- [x] 출처와 MVC 비교 표현을 자료로 확인했고, 확인한 근거를 티켓 Comments에 남겼다
- [x] 대본 전체 길이를 음성으로 확인했고 3분 이하다
- [x] 코드 한 줄 33자 이하
- [x] 나레이션이 화면 결과와 같은지 직접 확인했다

## Comments
- 2026-12-08 구현·빌드 대조·검증 완료. 사실 확인: Wikipedia(MVP History)에 따르면 1990년대 초 Taligent에서 나왔고 CTO Mike Potel의 문서로 알려졌다. Fowler(GUI Architectures)도 주로 Potel 문서로 인용된다고 쓴다. 그래서 나레이션을 "1996년, 탈리전트의 마이크 포텔이 정리해 알렸어요"로 썼다. Potel 문서는 MVP를 Smalltalk MVC의 일반화로 소개하고, Fowler는 프레젠터를 사용자 동작을 처음 받지 않는 컨트롤러에 빗댄다. 그래서 "엠브이씨를 바탕으로, 컨트롤러 대신 프레젠터를 뒀어요"로 썼다.
