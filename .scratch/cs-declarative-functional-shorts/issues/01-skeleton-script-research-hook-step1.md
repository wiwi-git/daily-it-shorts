# 01: 프로젝트 골격 + 대본 전체 + 사실 확인 + 도입·STEP 1(hook · imperative · declarative · compare)

**What to build:** `cs-jwt-shorts`의 음성 생성·빌드 스크립트(`N.load(speed=1.2)`, TTS `+34%`)를 복사해 `cs-declarative-functional-shorts`를 만든다. 브랜드 `<em>선언형·함수형</em> 정리`, pill `CS · 프로그래밍 패러다임`, 진행 표시 5칸(imperative·declarative·compare→1, pure→2, immutable→3, higher·compose→4, trap→5). 10장면 대본 전체를 쓰고 음성으로 길이를 확인한다. Backus 강연·MDN 등 원문으로 사실을 확인해 research.md에 남긴다. hook · imperative · declarative · compare를 화면까지 완성하고 나머지는 자리표시로 둔다.

**Blocked by:** None (can start immediately)

**Status:** resolved

- [x] 디자인 토큰·글꼴·모션은 그대로다
- [x] imperative · declarative 예제가 `jsrun`으로 실행·대조되고(`24300`), 기대 결과를 틀리게 바꾸면 빌드가 멈춘다
- [x] declarative는 `prices` 정의만 `pre`로 넣고, SQL · HTML은 칩으로만 보여 준다
- [x] compare `.vs` 카드와 "함수형은 선언형의 한 갈래" 메모가 있다
- [x] 고르기·할인·합계 색(k1 파랑·k2 초록·k3 보라)을 spec대로 칠한다
- [x] 대본이 `docs/glossary/paradigm.md` 표기를 따른다("부수 효과", "부작용"·"사이드 이펙트" 금지, 선언형=함수형처럼 쓰지 않음)
- [x] 편 번호·이전 편 언급·다음 편 예고가 없고, "클로저"라는 말을 쓰지 않는다
- [x] 사실 확인 항목(spec "사실 표현 주의")을 research.md에 남기고 대본·출처 칩에 반영했다
- [x] 대본 전체가 3분 이하, 코드 한 줄 33자 이하
