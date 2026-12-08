# 03: STEP 3 가짜 뷰 테스트·약속

**What to build:** test와 contract 장면을 대본 → 음성 → 화면까지 완성한다.

- test: 호출을 배열 `log`에 기록하는 `fakeView`를 만들어 `LoginPresenter`에 넣고 `onLogin('minji')`. `console.log(log)` → `[ '이메일 형식이 아니에요' ]`. 핵심: 화면 없이 프레젠터의 판단을 확인했다. 테스트 프레임워크는 쓰지 않는다
- contract: 표로 뷰가 지킬 약속 `showError(msg)` · `showWelcome(name)`을 보여 준다(처음 한 번 "약속, 흔히 인터페이스라고 해요"). 진짜 뷰와 가짜 뷰를 같은 프레젠터에 차례로 넣어 `onLogin('minji@mail.com')` → `환영해요, 민지님` / `[ '민지' ]`. 프레젠터는 한 줄도 바뀌지 않는다
- 02의 `userModel` · `LoginPresenter` · `loginView`를 출력 없는 `pre`로 넣는다. contract에서 `fakeView`를 화면에 다시 보여 주지 않으면 `pre`에 넣는다. 두 장면은 각자 독립 실행이라 `log`는 장면마다 빈 배열에서 시작한다

**Blocked by:** 02

**Status:** resolved

- [x] test·contract 예제가 `jsrun`으로 실행·대조되고, 기대 결과를 일부러 틀리게 바꾸면 빌드가 멈춘다
- [x] `pre`가 impl 장면의 정의와 글자 하나 다르지 않다
- [x] `pre`에 출력하는 코드가 없다
- [x] 약속 표의 메서드 이름 색이 뷰 색(k2)과 같다
- [x] contract 장면을 390px 폭으로 줄여 모바일에서 읽히는지 확인했다
- [x] HyperFrames check에서 두 장면의 겹침·넘침이 없다
- [x] 코드 한 줄 33자 이하

## Comments
- 2026-12-08 구현·빌드 대조·검증 완료.
