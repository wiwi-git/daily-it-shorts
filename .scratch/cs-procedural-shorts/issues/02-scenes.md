# 02: 전 장면 화면 + 예제 실행 대조

**What to build:** spec의 hook~outro 12장면을 build.py로 구현한다(`scenes`, `PROG`). 모든 실행 예제는 `jsrun`으로 대조하고, `ReferenceError` 예제는 `try … catch`로 `e.name`을 출력한다. 정리 장면은 다섯 줄을 나레이션에 맞춰 `word_time()`으로 강조한다.

**Blocked by:** 01

**Status:** resolved

- [x] 기대 결과가 spec과 같고(`56100`, `59000`/`53100`/`56100`, `ReferenceError`, `56100`/`32500`, `NaN`), 바꾸면 빌드가 멈춘다
- [x] 코드 한 줄 33자 이하, 나레이션에서 말한 이름(`subtotal`·`discount`·`shipping`·`main`·`rate`·`off`·`unitPrice`)이 모두 화면에 있다
- [x] 순차·선택·반복 라벨 칩이 맞는 코드 줄에 붙는다, `goto` 코드는 없다
- [x] 색: 소계 k1, 할인 k2, 배송비 k3, `rate = 0.5`·`unitPrice` 빨강
- [x] 진행 표시 5칸 매핑이 spec과 같다
