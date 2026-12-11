# 02: STEP 2·3 — pure · immutable

**What to build:** 바깥 `total`을 바꾸는 `addSale`과 순수 함수 `sale`을 같은 입력으로 두 번씩 불러 비교하는 장면, 스프레드로 새 배열을 만들 때와 `push`로 원본을 바꿀 때를 비교하는 장면(`const` 경고 포함).

**Blocked by:** 01

**Status:** resolved

- [x] pure: `10800` / `21600` / `10800` / `10800` 대조, 화면에 처음 한 번 `부수 효과(side effect)`
- [x] immutable: `4` / `5` / `5` 대조, `.warn` "`const`여도 `push`로 바뀐다"
- [x] 원본을 바꾸는 코드(`total +=`, `push`)를 빨강으로 표시한다
- [x] 나레이션 숫자("만 팔백, 이만 천육백", "네 개 그대로", "다섯 개")가 기대 결과와 같다
- [x] 화면 코드만 보고 따라 칠 수 있다. pure가 자막과 겹치면 장면을 나눈다(impure · pure)
