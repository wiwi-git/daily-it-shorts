# 유튜브 업로드: CS MVP 패턴

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈".

## 제목

```
CS: MVP 패턴 | 자바스크립트 · 모델·뷰·프레젠터 · 가짜 뷰 테스트 · 장단점 #shorts
```

## 설명

```
CS, MVP 패턴! 프로그램을 모델 · 뷰 · 프레젠터로 나누고, 뷰는 그리기만 하고 판단은 프레젠터가 맡는 패턴을 로그인 폼 예제로 알아봐요. 화면 없이 가짜 뷰로 프레젠터를 테스트하는 방법, 뷰가 판단하면 생기는 함정, 장단점도 정리해요.

📌 오늘 배우는 것
0. MVP 패턴(Model-View-Presenter) = 모델 · 뷰 · 프레젠터 세 역할로 나누는 패턴. MVC를 바탕으로 컨트롤러 대신 프레젠터를 둠. 1990년대 Taligent에서 나왔고 1996년 Mike Potel의 문서로 널리 알려짐
1. 문제: onLoginClick 한 함수가 형식 검사 · 회원 확인 · 출력을 다 해서, 검사만 따로 테스트할 수 없음
2. 구조: 뷰는 이벤트를 프레젠터에 넘기고, 프레젠터는 userModel.findName으로 회원을 찾은 뒤 showError / showWelcome을 뷰에 지시. 뷰와 모델은 기본적으로 서로 모름
   구현: userModel.findName은 이름이나 null을 돌려주고, loginView는 받은 대로 출력만. LoginPresenter가 둘을 받아 형식 검사와 지시를 맡음
3. 테스트: 호출을 배열에 기록하는 가짜 뷰(fakeView)를 넣어 화면 없이 프레젠터의 판단을 확인
   약속: 프레젠터는 showError · showWelcome 두 메서드만 앎(흔히 인터페이스) → 진짜 뷰와 가짜 뷰를 바꿔 끼움
4. 함정: 뷰가 if로 성공 · 실패를 고르면 가짜 뷰로 확인할 수 없는 판단이 뷰에 숨음 → 판단은 프레젠터, 뷰는 그리기만
5. 장단점: 화면 없이 테스트 · 뷰 교체 · 뷰가 단순해짐 / 화면마다 프레젠터와 약속이 늘어 코드가 많아짐 · 작은 화면엔 과할 수 있음

✅ 영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1)
📚 근거: Mike Potel, MVP: Model-View-Presenter(Taligent, 1996) · Microsoft Learn, Better Web Forms with the MVP Pattern · Martin Fowler, GUI Architectures · Passive View · MDN(Nullish coalescing)

#CS #디자인패턴 #MVP패턴 #자바스크립트 #javascript #shorts
```

## 썸네일

`output/cs-mvp-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-mvp-shorts-thumb.png" "file://$PWD/cs-mvp-shorts/thumbnail.html"
```
