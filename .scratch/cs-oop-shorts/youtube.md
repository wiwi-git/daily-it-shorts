# 유튜브 업로드: CS 객체지향 프로그래밍

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈". 꺾쇠 기호 없음.

## 제목

```
CS: 객체지향 프로그래밍 | 클래스와 객체 · 캡슐화 · 추상화 · 상속 · 다형성 · 조합 #shorts
```

## 설명

```
CS, 객체지향 프로그래밍! 데이터와 동작을 객체로 묶는 객체지향을 은행 계좌 예제 하나로 따라가며, 흔히 4대 특징이라 부르는 캡슐화 · 추상화 · 상속 · 다형성을 Node.js로 직접 실행해 확인해요.

📌 오늘 배우는 것
0. 객체지향 = 데이터(상태)와 동작(메서드)을 객체로 묶고 객체끼리 협력하게 만드는 방식 (객체 · 클래스 개념은 Simula 67, "객체지향"이라는 이름은 Smalltalk 개발을 이끈 Alan Kay)
1. 절차형: 잔액 변수와 출금 함수가 따로 있으면 아무 코드나 잔액을 -100으로 바꿀 수 있음
   클래스 = 틀, 객체 = new로 찍어 낸 것. 틀은 하나여도 객체마다 상태는 따로
2. 캡슐화: # 비공개 필드는 클래스 바깥에서 못 봄, 잔액은 메서드로만 바꿈 (밑줄 _balance는 관례일 뿐)
3. 추상화: 내부 거래 기록은 숨기고, 쓰는 쪽은 deposit · withdraw · getBalance만 앎
   캡슐화 = 숨기고 지키기, 추상화 = 필요한 것만 드러내기
4. 상속: extends로 이어받고 super로 부모 생성자를 먼저 부름
   다형성: 부모 메서드를 다시 정의(오버라이딩) → 같은 withdraw 호출, 객체마다 다른 동작
5. 주의: 계좌는 문자 발송기가 아님 → 상속은 자식이 부모의 한 종류일 때만, 아니면 객체를 가지고 일을 맡기는 조합

✅ 영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1)
📚 근거: MDN Web Docs (Classes · Private elements · extends · super) · Alan Kay, Smalltalk · Simula 67

#CS #프로그래밍패러다임 #객체지향 #자바스크립트 #javascript #shorts
```

## 썸네일

`output/cs-oop-shorts-thumb.png` (1080×1920). 저장소 루트에서:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-oop-shorts-thumb.png" "file://$PWD/cs-oop-shorts/thumbnail.html"
```
