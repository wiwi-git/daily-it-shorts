# 유튜브 업로드: CS MVVM 패턴

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈".

## 제목

```
CS: MVVM 패턴 | 자바스크립트 · 모델·뷰·뷰모델 · 바인딩 · 뷰 없이 테스트 · 장단점 #shorts
```

## 설명

```
CS, MVVM 패턴! 프로그램을 모델 · 뷰 · 뷰모델로 나누고, 뷰는 뷰모델의 상태에 바인딩되어 알아서 다시 그려지는 패턴을 로그인 폼 예제로 알아봐요. 바인딩을 직접 작게 만들어 보고, 뷰 없이 뷰모델을 테스트하는 방법, 뷰모델이 직접 출력하면 생기는 함정, 장단점도 정리해요.

📌 오늘 배우는 것
0. MVVM 패턴(Model-View-ViewModel) = 모델 · 뷰 · 뷰모델 세 역할로 나누는 패턴. 뷰모델은 뷰를 모르고 상태와 명령만 가짐. 2005년 Microsoft의 John Gossman이 블로그에서 WPF 앱을 만드는 방식으로 소개
1. 문제: onLoginClick 한 함수가 형식 검사 · 회원 확인 · 출력을 다 해서, 검사만 따로 테스트할 수 없음
2. 구조: 뷰는 login 명령을 부르고, 뷰모델은 userModel.findName으로 회원을 찾은 뒤 상태 message만 바꿈 → 바인딩된 뷰가 다시 그림
   바인딩: bind로 함수를 등록하고 set으로 상태를 바꾸면 등록된 함수를 불러 주는 작은 ViewModel을 직접 구현(실제로는 WPF · .NET MAUI 같은 프레임워크가 해 줌)
   구현: LoginViewModel이 형식 검사 → 모델 → set('message', …), 뷰는 bind 한 줄
3. 테스트: 뷰를 하나도 묶지 않고 login 뒤 vm.message만 확인 → 가짜 뷰도 필요 없음
   뷰 여러 개: 같은 뷰모델에 뷰 두 개를 bind하면 둘 다 갱신, 뷰모델 수정 0줄
4. 함정: 뷰모델이 console.log로 직접 출력하면 뷰의 일까지 하고 남는 상태가 없어 테스트 불가 → 뷰모델은 상태만 바꿈
5. 장단점: 뷰 없이 테스트 · 뷰를 여러 개 묶거나 바꿔 끼움 · 바인딩이 연결 코드를 대신 / 흐름이 바인딩 뒤에 숨어 디버깅이 어려울 수 있음 · 작은 화면엔 과할 수 있음

✅ 영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1)
📚 근거: Microsoft Learn, Model-View-ViewModel(.NET MAUI) · John Gossman, Introduction to Model/View/ViewModel pattern for building WPF apps(2005) · Advantages and disadvantages of M-V-VM(2006) · Martin Fowler, Presentation Model · GUI Architectures

#CS #디자인패턴 #MVVM패턴 #자바스크립트 #javascript #shorts
```

## 썸네일

`output/cs-mvvm-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-mvvm-shorts-thumb.png" "file://$PWD/cs-mvvm-shorts/thumbnail.html"
```
