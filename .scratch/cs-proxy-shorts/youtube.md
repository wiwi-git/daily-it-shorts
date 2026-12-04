# 유튜브 업로드: CS 프록시 패턴

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈".

## 제목

```
CS: 프록시 패턴 | 자바스크립트 · 캐시 · 가상 · 보호 프록시 · JS Proxy · Spring #shorts
```

## 설명

```
CS, 프록시 패턴! 다른 객체에 대한 접근을 제어하려고 대리자를 두는 구조 패턴을, 느린 서버에서 영상 정보를 가져오는 예제와 자바스크립트로 알아봐요. 캐시·가상·보호 프록시, 자바스크립트 내장 Proxy, Spring @Transactional의 자기 호출 함정, 데코레이터와의 차이도 정리해요.

📌 오늘 배우는 것
0. 프록시 패턴(Proxy) = 다른 객체에 대한 접근을 제어하려고 그 객체의 대리자를 두는 패턴. GoF(1994)의 구조 패턴
1. 문제: watch()가 같은 영상을 세 번 보면 서버도 세 번 호출. 캐시를 넣으려면 watch나 VideoServer를 고쳐야 함
2. 구조: 클라이언트 → 프록시 → 리얼 서브젝트(실제 객체). 둘은 같은 인터페이스(서브젝트)를 따라서 클라이언트는 어느 쪽인지 모름
   캐시 프록시: 같은 id는 Map에서 돌려줘서 서버 호출 3회 → 1회, watch·VideoServer는 0줄 수정
3. 종류: 캐시 · 가상(지연 로딩) · 보호(권한 확인) · 원격 프록시. 가상 프록시는 처음 쓸 때 실제 객체를 만들고, 보호 프록시는 권한이 없으면 실제 객체까지 보내지 않음
4. 자바스크립트 Proxy: new Proxy(target, handler)의 get 트랩이 속성 읽기를 가로챔. 패턴 자체가 아니라 패턴을 쉽게 만드는 언어 기능 (Vue 3의 reactive()도 Proxy로 만듦)
   Spring @Transactional도 프록시로 동작. 기본 프록시 모드에서는 같은 클래스 안에서 this로 부르면 트랜잭션이 적용되지 않음
5. 데코레이터와 비교: 같은 인터페이스로 감싸는 구조는 비슷하고, 목적이 다름(프록시는 접근 제어, 데코레이터는 기능 추가). Nginx 같은 프록시 서버도 같은 아이디어

✅ 영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1)
📚 근거: GoF 『Design Patterns』 · MDN(Proxy) · Vue 공식 문서(Reactivity in Depth) · Spring Framework 공식 문서(Using @Transactional, Proxying Mechanisms)

#CS #디자인패턴 #프록시패턴 #자바스크립트 #javascript #shorts
```

## 썸네일

`output/cs-proxy-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-proxy-shorts-thumb.png" "file://$PWD/cs-proxy-shorts/thumbnail.html"
```
