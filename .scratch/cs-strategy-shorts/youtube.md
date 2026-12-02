# 유튜브 업로드: CS 전략 패턴

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈".

## 제목

```
CS: 전략 패턴 | 자바스크립트 · 팩토리 패턴과 다른 점 #shorts
```

## 설명

```
CS, 전략 패턴! 같은 일을 하는 여러 방법을 따로 감싸 두고 바꿔 끼우는 행위 패턴을, 할인 계산 예제와 자바스크립트로 알아봐요. 헷갈리기 쉬운 팩토리 패턴과의 차이도 정리해요.

📌 오늘 배우는 것
0. 전략 패턴(Strategy) = 같은 일을 하는 여러 알고리즘을 각각 감싸 두고 서로 바꿔 쓸 수 있게 하는 패턴. GoF(1994)의 행위 패턴
1. 문제: 할인 종류가 Order.pay() 안의 if 분기로 쌓이면, 할인이 늘 때마다 Order를 고쳐야 함
2. 전략: MemberDiscount·CouponDiscount가 각자 apply(price)로 계산. 전략을 쓰는 쪽(컨텍스트) Order는 apply()만 부르고 어떤 할인인지 모름
3. SaleDiscount만 추가하면 Order는 0줄 수정 (개방-폐쇄 원칙) · setDiscount()로 실행 중에도 전략 교체
4. 자바스크립트에서는 함수 하나도 전략 · sort에 비교 함수를 넘기는 것도 같은 모양
5. 팩토리 vs 전략: 팩토리(생성 패턴)는 무엇을 만들지, 전략(행위 패턴)은 어떻게 할지를 바꿔요
   함께 쓰기: 심플 팩토리가 전략 객체를 골라 만들고, Order는 받은 전략으로 계산

✅ 영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1)

#CS #디자인패턴 #전략패턴 #자바스크립트 #javascript #shorts
```

## 썸네일

`output/cs-strategy-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-strategy-shorts-thumb.png" "file://$PWD/cs-strategy-shorts/thumbnail.html"
```
