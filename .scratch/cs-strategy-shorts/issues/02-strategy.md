# 02: STEP 2 전략

**What to build:** 할인 방법마다 `apply(price)`를 가진 전략 클래스(`MemberDiscount` 10%, `CouponDiscount` 3,000원)와, 받은 전략의 `apply()`만 부르는 컨텍스트 `Order`(생성자 `(price, discount)`)를 보여 준다. "전략을 쓰는 쪽, 컨텍스트"라는 풀이로 컨텍스트를 처음 소개하고, `Order`는 어떤 할인인지 모른다는 점을 강조한다. 이 장면의 `Order`와 할인 클래스는 뒤 장면(add·swap·together)의 보이지 않는 앞 코드(`pre`)로 다시 쓰이도록 정리한다.

코드가 약 20줄로 가장 빽빽한 장면이다. 넘치면 생성자 본문과 `CouponDiscount` 본문을 보이지 않는 앞 코드로 빼고 화면에는 한 줄 주석(`// CouponDiscount도 같은 모양`)으로 대신한다.

**Blocked by:** 01

**Status:** resolved

- [x] strategy 예제가 `jsrun`으로 실행·대조된다(`키보드: 45000원` / `키보드: 47000원`)
- [x] 회원 할인 k1, 쿠폰 할인 k2 색이 결과와 화면에 적용된다
- [x] 390px 폭으로 줄여도 코드가 읽힌다
- [x] 화면에 없는 메서드(예: `setDiscount`)를 나레이션이 부르지 않는다
- [x] 코드 한 줄 33자 이하, 나레이션이 화면 결과와 같다

## Comments

- 2026-12-02 구현·빌드 대조 완료 (report.md 참고).
