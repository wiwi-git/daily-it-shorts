# 유튜브 업로드: CS 노출 모듈 패턴

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈".

## 제목

```
CS: 노출 모듈 패턴 | 자바스크립트 · 클로저 · 즉시 실행 함수 · ES 모듈 · 장단점 #shorts
```

## 설명

```
CS, 노출 모듈 패턴! 변수와 함수를 모두 비공개로 숨기고, 공개할 것만 마지막에 이름을 붙여 내보내는 자바스크립트 패턴을 은행 계좌 예제로 알아봐요. 모듈 패턴과의 차이, 값 복사·덮어쓰기 두 함정, ES 모듈의 export와 실시간 바인딩, 장단점도 정리해요.

📌 오늘 배우는 것
0. 노출 모듈 패턴(Revealing Module Pattern) = 모두 비공개로 정의하고, 공개할 것만 마지막 return 객체에 이름을 붙여 내보내는 패턴. 2007년 Christian Heilmann이 블로그 글로 소개
1. 문제: 객체 리터럴의 balance는 바깥에서 account.balance = -999로 바로 바뀜
2. 모듈 패턴: 즉시 실행 함수(IIFE) 안의 변수를 클로저가 붙잡아 숨김. 다만 공개 메서드가 반환 객체 안에 흩어지고 서로 부를 땐 this가 필요
   노출 모듈: 함수를 모두 비공개로 만들고 return { deposit, withdraw, balance: getBalance }로 골라서 공개
3. 함정 ①: 숫자를 그대로 공개하면 반환하는 순간의 값이 복사돼 입금해도 계속 0 → 바뀌는 값은 함수로 공개
   함정 ②: 공개된 deposit을 바깥에서 덮어써도 withdraw 안에서는 비공개 원본이 불림
4. ES 모듈: 파일 하나가 모듈, export한 것만 공개. export는 실시간 바인딩이라 값 복사 함정이 없음. export { a as b }로 이름 바꿔 공개
5. 장단점: 공개 목록이 한곳에 모여 읽기 쉬움 · 안쪽에서 this 없이 호출 · 이름 바꿔 공개 / 덮어써도 안쪽에 반영 안 됨 · 비공개 함수는 따로 테스트하기 어려움 · 즉시 실행 함수는 계좌를 하나만 만듦

✅ 영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1)
📚 근거: Christian Heilmann 블로그(2007) · Addy Osmani, Learning JavaScript Design Patterns · MDN(import, export, 클로저, IIFE)

#CS #디자인패턴 #노출모듈패턴 #자바스크립트 #javascript #shorts
```

## 썸네일

`output/cs-revealing-module-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-revealing-module-shorts-thumb.png" "file://$PWD/cs-revealing-module-shorts/thumbnail.html"
```
