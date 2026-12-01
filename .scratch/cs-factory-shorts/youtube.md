# 유튜브 업로드: CS 팩토리 패턴

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈".

## 제목

```
CS: 팩토리 패턴 | 자바스크립트 · 심플 팩토리 · 팩토리 메서드 · 추상 팩토리 #shorts
```

## 설명

```
CS, 팩토리 패턴! 흔히 팩토리 패턴이라 부르는 세 가지, 심플 팩토리 · 팩토리 메서드 · 추상 팩토리를 자바스크립트로 비교해요.

📌 오늘 배우는 것
0. 팩토리 패턴 = 객체를 만드는 일을 다른 함수·클래스에 맡기는 방식들의 통칭. 팩토리 메서드·추상 팩토리는 GoF(1994) 생성 패턴, 심플 팩토리는 23개에 없음
1. 문제: new Email()이 주문·배송·환불 코드에 흩어져 있으면, 만드는 방식이 바뀔 때 세 곳을 모두 고쳐야 함
2. 심플 팩토리: createNoti(type) 하나가 if로 골라 new → 만드는 곳이 한 곳. 자바스크립트는 클래스도 값이라 객체 맵으로도 가능
   한계: 종류가 늘면 이 함수를 고쳐야 함
3. 팩토리 메서드: Shop은 createNoti()라는 메서드만 정해 두고, EmailShop·SmsShop이 재정의
   → PushShop만 추가하면 Shop은 0줄 수정 (개방-폐쇄 원칙) · 한계: 기본적으로 종류마다 하위 클래스가 늘어남
4. ⚠️ 묶음이 섞이면: 문자 알림 + HTML 양식 → 문자에 태그가 그대로
   추상 팩토리: EmailKit·SmsKit이 알림과 양식을 짝으로 만듦 · 한계: 묶음에 새 물건이 생기면 모든 키트 수정
5. 언제 무엇을: 종류가 적으면 심플 팩토리 · 계속 늘면 팩토리 메서드 · 짝이 맞아야 하는 묶음이면 추상 팩토리

✅ 영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1)

#CS #디자인패턴 #팩토리패턴 #자바스크립트 #javascript #shorts
```

## 썸네일

`output/cs-factory-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-factory-shorts-thumb.png" "file://$PWD/cs-factory-shorts/thumbnail.html"
```
