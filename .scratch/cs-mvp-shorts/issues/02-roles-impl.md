# 02: STEP 2 구조·구현

**What to build:** roles와 impl 장면을 대본 → 음성 → 화면까지 완성한다.

- roles: 그림 뷰 →(사용자 이벤트) 프레젠터 → 모델(이름 찾기) → 프레젠터 →(`showError` / `showWelcome` 지시) 뷰. 역할마다 하는 일을 한 줄씩 적는다. 핵심: 뷰와 모델은 서로 모르고, 프레젠터가 사이를 모두 전달한다(MVC와의 차이는 이 한 가지만 말한다). 실행하지 않는다
- impl: `userModel`(`findName` → 이름 또는 `null`) · `LoginPresenter`(`onLogin`에서 형식 검사 → 모델 호출 → `showError` / `showWelcome` 중 하나 지시) · `loginView`(콘솔 출력). `onLogin('minji@mail.com')`, `onLogin('minji')` → `환영해요, 민지님` / `이메일 형식이 아니에요`. 결과는 problem과 같지만 일이 세 역할로 나뉘었다
- 형식 검사는 "기본적으로 프레젠터가 맡아요"처럼 완화해서 말한다
- impl은 34줄로 가장 빽빽하다. `LoginPresenter`를 주 블록(`sm`)으로, `userModel` · `loginView`를 보조 블록으로 둔다. 넘치면 스펙의 대안(`userModel`을 roles 그림 아래로)을 쓴다. 장면 수는 그대로

**Blocked by:** 01

**Status:** resolved

- [x] impl 예제가 `jsrun`으로 실행·대조되고, 기대 결과를 일부러 틀리게 바꾸면 빌드가 멈춘다
- [x] 역할 색(모델 k1 · 뷰 k2 · 프레젠터 k3)이 01의 칩, roles 그림, impl 코드 강조에서 같다
- [x] 화면에 없는 함수·이름을 나레이션이 부르지 않는다(`findName`, `onLogin`, `showError`, `showWelcome`이 화면에 남아 있다)
- [x] impl 장면을 390px 폭으로 줄여 모바일에서 읽히는지 확인했다
- [x] HyperFrames check에서 두 장면의 겹침·넘침이 없다
- [x] 코드 한 줄 33자 이하

## Comments
- 2026-12-08 구현·빌드 대조·검증 완료. impl이 넘쳐서 스펙의 대안대로 `userModel` 코드를 roles로 옮겼다. 그림의 모델 상자 대신 코드 블록을 두고, "파인드 네임" 나레이션도 roles로 옮겼다. `loginView`는 한 줄 메서드로 줄였다. impl 글자는 28px(휴대폰 폭 시트 확인).
