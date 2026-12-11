# 유튜브 업로드: CS 선언형과 함수형 프로그래밍

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈". 꺾쇠 기호 없음(부등호도 "이상"으로 풀어 씀).

## 제목

```
CS: 선언형과 함수형 프로그래밍 | 명령형 비교 · 순수 함수 · 불변성 · 고차 함수 · toSorted #shorts
```

## 설명

```
CS, 선언형과 함수형 프로그래밍! 같은 문제를 for 반복문(명령형)과 filter · map · reduce(선언형)로 풀어 보며 "어떻게"와 "무엇을"의 차이를 보고, 함수형의 핵심인 순수 함수 · 불변성 · 고차 함수를 Node.js로 직접 실행해 확인해요.

📌 오늘 배우는 것
0. 선언형 = 흔히 "무엇을" 원하는지 적고 "어떻게"는 언어 · 라이브러리에 맡기는 방식. 함수형은 보통 그 한 갈래로, 계산을 함수의 조합으로 표현 (John Backus 튜링상 강연 1977, 논문 1978)
1. 예시: 1만 원 이상 상품만 골라 10% 할인한 합계 = 24300
   명령형: total을 바꿔 가며 for · if로 한 단계씩 / 선언형: filter로 고르고 map으로 할인하고 reduce로 더하기
   SQL · HTML도 대표적인 선언형 언어 (SQL은 선언형이지만 함수형은 아님)
2. 순수 함수: 같은 입력이면 같은 출력, 그리고 바깥을 바꾸는 부수 효과(side effect)가 없음
3. 불변성: 스프레드로 새 배열을 만들면 원본 그대로, push는 원본을 바꿈
   ⚠️ const여도 배열 내용은 바뀜 — const는 다시 대입만 막음
4. 고차 함수: 함수를 인자로 받거나 결과로 돌려주는 함수 (함수를 값처럼 다루는 일급 함수 덕분)
   함수 조합: 이름 붙인 작은 함수를 filter · map · reduce 단계에 넘겨 큰 계산을 만듦
5. 주의: sort는 원본 배열 자체를 정렬하고 그 원본을 돌려줌 → 원본을 지키려면 toSorted (ES2023, Node.js 20 이상)
   체인은 단계마다 배열을 돌고 중간 배열을 만들지만, 기본적으로는 읽기 쉬운 쪽을 택함

✅ 영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1)
📚 근거: MDN Web Docs (Array · sort · toSorted · const · 전개 구문 · First-class Function) · ECMAScript 명세 · John Backus, "Can Programming Be Liberated from the von Neumann Style?" (CACM, 1978)

#CS #프로그래밍패러다임 #함수형프로그래밍 #자바스크립트 #javascript #shorts
```

## 썸네일

`output/cs-declarative-functional-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-declarative-functional-shorts-thumb.png" "file://$PWD/cs-declarative-functional-shorts/thumbnail.html"
```
