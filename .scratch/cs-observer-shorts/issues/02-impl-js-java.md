# 02: STEP 2 구현 — JS·Java 비교 카드

**What to build:** impl 장면을 대본 → 음성 → 화면까지 완성한다. 위 JavaScript / 아래 Java 비교 카드(싱글톤 편 `lang()` 카드 방식, JS 파랑·Java 초록)로 같은 옵저버 패턴 구현을 보여 준다.

- 서브젝트 `Channel`: 옵저버 목록 + `subscribe(o)` / `unsubscribe(o)` / `upload(title)`. `upload`는 목록을 돌며 `o.update(title)`을 부른다(push 방식)
- JS: 목록은 `#observers` 배열, 옵저버는 `update` 메서드를 가진 객체(앱 알림·메일·통계)
- Java: `interface Observer { void update(String title); }`, `List<Observer>`, 옵저버는 람다. "메서드가 하나라 람다로 넘길 수 있다"는 메모 한 줄
- 처음 한 번 "서브젝트(관찰 대상)"로 풀어 쓴다
- 넘치면 `unsubscribe` 본문·두세 번째 옵저버를 보이지 않는 앞 코드로 빼고 한 줄 주석으로 대신한다(Java는 `unsubscribe`를 숨겨도 된다)

**Blocked by:** 01

**Status:** resolved

- [x] JS 예제가 `jsrun`으로, Java 예제가 `jcode`로 실행·대조되고 둘 다 `앱 알림: 옵저버 패턴` / `메일: 옵저버 패턴` / `통계: 옵저버 패턴`을 출력한다
- [x] 두 언어 중 하나의 기대 결과를 일부러 틀리게 바꾸면 빌드가 멈춘다
- [x] 화면에 없는 메서드·이름을 나레이션이 부르지 않는다
- [x] 이 장면을 390px 폭으로 줄여 모바일에서 읽히는지 확인했다
- [x] HyperFrames check에서 이 장면의 겹침·넘침이 없다
- [x] 코드 한 줄 33자 이하

## Comments

- 2026-12-03 구현·빌드 대조 완료.
