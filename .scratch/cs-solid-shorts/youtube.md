# 유튜브 업로드: CS SOLID 원칙

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈". 꺾쇠 기호 없음.

## 제목

```
CS: SOLID 원칙 | 단일 책임 · 개방-폐쇄 · 리스코프 치환 · 인터페이스 분리 · 의존 역전 #shorts
```

## 설명

```
CS, SOLID 원칙! 객체지향 설계 원칙 다섯 개를 주문 · 결제 예제로, 어긴 코드와 고친 코드를 나란히 Node.js로 실행해 확인해요.

📌 오늘 배우는 것
0. SOLID = 객체지향 설계 원칙 다섯 개의 머리글자. Robert C. Martin이 2000년 논문에서 정리, 이름은 2004년 무렵 Michael Feathers. 기본적으로 고치기 쉬운 코드를 위한 지향점
1. S 단일 책임: 클래스가 바뀌는 이유는 하나 → 계산 Order, 저장 OrderRepo, 메일 Mailer로 나눔 (메서드가 하나라는 뜻이 아님)
2. O 개방-폐쇄: 확장에는 열려 있고 수정에는 닫혀 있게 → if/else 대신 같은 pay 약속을 지키는 결제 클래스를 더함
3. L 리스코프 치환: 부모 자리에 자식을 넣어도 기대대로 → 정사각형을 넣었더니 넓이 20 대신 16
4. I 인터페이스 분리: 쓰지 않는 메서드에 기대게 하지 말고 약속을 작게 나눔
5. D 의존 역전: 서비스가 MySQL 저장소를 직접 만들지 말고 save 약속에 기댐 → 저장소는 생성자로 받음
   의존성 주입은 의존 역전을 지키는 흔한 방법 중 하나

✅ 영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1)
📚 근거: Robert C. Martin, "Design Principles and Design Patterns" (2000) · Bertrand Meyer, Object-Oriented Software Construction (1988) · Barbara Liskov, "Data Abstraction and Hierarchy" (1987) · Martin Fowler, "Inversion of Control Containers and the Dependency Injection pattern" (2004)

#CS #SOLID #객체지향 #설계원칙 #자바스크립트 #javascript #shorts
```

## 썸네일

`output/cs-solid-shorts-thumb.png` (1080×1920). 저장소 루트에서:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-solid-shorts-thumb.png" "file://$PWD/cs-solid-shorts/thumbnail.html"
```
