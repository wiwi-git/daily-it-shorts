# 04: STEP 5 자바 Observable + 발행-구독 비교

**What to build:** java, compare 두 장면을 대본 → 음성 → 화면까지 완성한다. 두 장면 모두 예제를 실행하지 않으므로, 내용은 공식 문서와 직접 대조한다.

- java: 표시용 코드 `@Deprecated(since="9")` 한 줄(`java.util.Observable`). 공식 이유 3가지 `.list` — 이벤트 모델이 제한적 / 알림 순서가 정해져 있지 않음 / 상태 변화와 알림이 일대일로 대응하지 않음. 대안 3개 칩 — `java.beans` · `java.util.concurrent` · Flow API. 결론 "그래서 보통 인터페이스로 직접 만든다"(02의 Java 카드). 문서에 없는 이유("상속을 강제한다")는 넣지 않는다
- compare: 3줄 비교 표(목록은 누가 쥐나 / 서로 아는가 / 예). 발행-구독 쪽 중계 단위는 "토픽"(필요하면 "Redis에선 채널"). 나레이션 요약 "옵저버는 서브젝트가 직접 부르고, 발행 구독은 중간 브로커가 이어 줘요."
- GoF 원서가 옵저버의 다른 이름(Also Known As)에 Publish-Subscribe를 적은 점을 짚을지 원문과 대조해 정한다. 넣으면 "책에서는 같은 이름으로도 불렀지만, 요즘은 브로커가 있는 방식을 따로 부른다" 정도로만

**Blocked by:** 01

**Status:** resolved

- [x] java 장면의 버전·이유·대안이 Java 21 `Observable` 공식 문서와 같다
- [x] compare 표의 발행-구독 설명이 Redis Pub/Sub 문서와 맞고, "보통 비동기" 같은 근거 없는 일반화가 없다
- [x] Also Known As 언급 여부를 정하고 결정을 이 티켓 Comments에 남겼다
- [x] 두 장면 모두 390px 폭에서 읽히고 겹침·넘침이 없다

## Comments

- 2026-12-03 Also Known As 언급: 나레이션에는 넣지 않고 compare 화면 하단에 작은 글씨로 "GoF는 Publish-Subscribe를 옵저버의 다른 이름으로도 적었다. 요즘은 브로커가 있는 방식을 따로 부르는 경우가 많다."를 둔다. 원문 대조는 내용 검토(review.md)에서 한다.
