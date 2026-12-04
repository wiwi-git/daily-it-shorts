# 유튜브 업로드: CS MVC 패턴

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈".

## 제목

```
CS: MVC 패턴 | 자바스크립트 · 모델·뷰·컨트롤러 · 웹 MVC · 장단점 #shorts
```

## 설명

```
CS, MVC 패턴! 프로그램을 모델·뷰·컨트롤러 세 역할로 나누는 패턴을, 할 일 목록 예제와 자바스크립트로 알아봐요. 뷰를 더해도 모델이 그대로인 이유, 비대한 컨트롤러 함정, Spring MVC 같은 웹 MVC의 흐름, 장단점도 정리해요.

📌 오늘 배우는 것
0. MVC 패턴 = 모델(데이터와 규칙) · 뷰(보여 주기) · 컨트롤러(입력 받기)로 나누는 패턴. 1970년대 말(1978–79) 제록스 파크에서 Trygve Reenskaug가 스몰토크로 처음 제안
1. 문제: addTodo() 하나가 빈 값 검사·저장·출력을 모두 해서, 화면을 하나 더 붙이려면 함수를 또 고쳐야 함
2. 구조: 입력 → 컨트롤러 → 모델 변경 → 등록된 뷰들에 알림 → 뷰가 다시 그림. TodoModel · listView · controller로 나눠도 결과는 같음
3. 뷰 추가: countView를 등록만 하면 목록과 남은 일이 함께 갱신, 모델·컨트롤러는 0줄 수정
   함정: 규칙이 컨트롤러에 쌓이는 팻 컨트롤러(Fat Controller). 데이터 규칙(빈 값은 넣지 않음)은 기본적으로 모델에
4. 웹 MVC(Spring MVC): 컨트롤러가 뷰에 넘길 데이터를 Model에 담고 뷰 이름을 돌려줌. 뷰가 모델의 알림을 받지 않고 컨트롤러가 뷰를 고름
5. 장단점: 고칠 곳이 분명 · 모델 하나를 뷰 여러 개가 씀 · 모델만 따로 테스트 / 작은 프로그램엔 과할 수 있음 · 규칙이 컨트롤러로 새기 쉬움

✅ 영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1)
📚 근거: Trygve Reenskaug의 MVC 페이지(웹 아카이브 사본) · Wikipedia(Model–view–controller) · Spring Framework 공식 문서(Web MVC)

#CS #디자인패턴 #MVC패턴 #자바스크립트 #javascript #shorts
```

## 썸네일

`output/cs-mvc-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-mvc-shorts-thumb.png" "file://$PWD/cs-mvc-shorts/thumbnail.html"
```
