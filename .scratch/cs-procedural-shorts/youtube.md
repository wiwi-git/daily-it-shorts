# 유튜브 업로드: CS 절차형 프로그래밍

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈". 꺾쇠 기호 없음.

## 제목

```
CS: 절차형 프로그래밍 | 명령형과 차이 · 프로시저 · 순차·선택·반복 · 하향식 설계 · 전역 변수 함정 #shorts
```

## 설명

```
CS, 절차형 프로그래밍! 프로그램을 프로시저(함수)라는 작은 단계로 나누고 차례대로 불러서 푸는 절차형을, 주문 금액 계산 예제 하나로 따라가며 Node.js로 직접 실행해 확인해요.

📌 오늘 배우는 것
0. 절차형 = 흔히 명령형의 한 갈래로 봄. 프로그램을 프로시저로 나누고 불러서 문제를 푼다 (Fortran · Pascal · C, 1968년 Dijkstra의 "Go To Statement Considered Harmful"이 구조적 프로그래밍이 퍼지는 계기)
1. 명령형: 반복문 하나에 소계 · 할인 · 배송비를 몰아 쓰기 → 56100
   절차형: 같은 일을 subtotal · discount · shipping 세 함수로 나누기
2. 프로시저 호출: main이 세 함수를 차례대로 부름. 값은 인자로 들어가고 반환값으로 나옴 (59000 → 53100 → 56100)
3. 순차 · 선택 · 반복(기본 흐름): 이 셋만으로 어떤 계산이든 표현할 수 있다 (Böhm · Jacopini, 1966) → goto로 아무 데나 건너뛰지 않는 구조적 프로그래밍
4. 하향식 설계: 큰 문제(주문 금액 계산)를 소계 · 할인 · 배송비로 쪼개면 그대로 main의 호출 순서
5. 변수 범위: 전역 변수는 이 파일의 어느 함수에서나, 지역 변수는 그 함수 안에서만 (바깥에서 읽으면 ReferenceError)
   주의 ①: 쿠폰 함수가 전역 rate를 바꾸면 다른 주문까지 반값 (56100 → 32500) → 필요한 값은 인자로 넘기기
   주의 ②: price를 unitPrice로 바꾸면 subtotal이 NaN → 데이터를 쓰는 함수를 전부 고쳐야 함. 객체지향은 데이터와 동작을 한 객체로 묶어 이런 문제를 줄임

✅ 영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1)
📚 근거: ECMAScript 명세 · MDN Web Docs · Node.js 문서(module wrapper) · Dijkstra, "Go To Statement Considered Harmful" (CACM, 1968) · Böhm & Jacopini (CACM, 1966) · Wirth, "Program Development by Stepwise Refinement" (1971)

#CS #프로그래밍패러다임 #절차형 #자바스크립트 #javascript #shorts
```

## 썸네일

`output/cs-procedural-shorts-thumb.png` (1080×1920). 저장소 루트에서:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-procedural-shorts-thumb.png" "file://$PWD/cs-procedural-shorts/thumbnail.html"
```
