# 유튜브 업로드: CS 이터레이터 패턴

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈".

## 제목

```
CS: 이터레이터 패턴 | 자바스크립트 · Symbol.iterator · for...of · 제너레이터 · 자바 Iterator #shorts
```

## 설명

```
CS, 이터레이터 패턴! 집합 객체의 내부 표현을 드러내지 않고 원소에 차례대로 접근하게 해 주는 행위 패턴을, 연결 리스트로 저장한 플레이리스트 예제와 자바스크립트로 알아봐요. 자바스크립트 반복 프로토콜과 제너레이터, 지연 평가, 내부·외부 반복자, 자바 Iterator의 반복 중 삭제 함정도 정리해요.

📌 오늘 배우는 것
0. 이터레이터 패턴(Iterator) = 집합 객체의 내부 표현을 드러내지 않고, 그 원소에 차례대로 접근하는 방법을 제공하는 패턴. GoF(1994)의 행위 패턴
1. 문제: 연결 리스트를 쓰는 쪽이 head에서 시작해 next를 따라가면, 저장 방식을 배열로 바꿀 때 반복 코드를 모두 고쳐야 함
2. 구조: 집합 객체 · 이터레이터 · 구체 집합 객체 · 구체 이터레이터 · 클라이언트. 클라이언트는 이터레이터만 앎
   직접 구현: PlaylistIterator가 지금 노드를 기억하고 hasNext() · next()를 제공
3. 자바스크립트 반복 프로토콜: [Symbol.iterator]()가 이터레이터를 돌려주고, next()가 { value, done }을 돌려줌. 이터러블이면 for...of와 전개(...)가 바로 동작
   제너레이터: function*와 yield로 같은 이터레이터를 몇 줄로
4. 지연 평가: 값을 필요할 때 하나씩 만들어서 끝없는 반복 재생도 가능, 5곡에서 break. 무한 이터레이터를 전개하면 끝나지 않음
   내부 반복자(forEach, break로 못 멈춤) vs 외부 반복자(next()를 직접 불러 원할 때 멈춤)
5. 자바: 향상된 for문은 Iterable의 iterator()로 동작. 반복 중에 list.remove()를 부르면 기본적으로 ConcurrentModificationException, 반복 중 삭제는 it.remove()

✅ 영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1)
📚 근거: GoF 『Design Patterns』 · MDN(Iteration protocols, function*, yield*) · Java SE API 문서(Iterator, ConcurrentModificationException) · Java 언어 명세(14.14.2 향상된 for문)

#CS #디자인패턴 #이터레이터패턴 #자바스크립트 #javascript #shorts
```

## 썸네일

`output/cs-iterator-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-iterator-shorts-thumb.png" "file://$PWD/cs-iterator-shorts/thumbnail.html"
```
