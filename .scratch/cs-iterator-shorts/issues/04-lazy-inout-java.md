# 04: STEP 4·5 지연 평가·내부/외부 반복자·자바

**What to build:** lazy, inout, java 장면을 대본 → 음성 → 화면까지 완성한다.

- lazy: 제너레이터 버전 `[Symbol.iterator]`와 리스트 생성은 `pre`. 보이는 코드는 `repeat(list)` 제너레이터(`while (true)` + `yield*`)와, `for...of`에서 5곡이 되면 `break`하는 루프. 결과 `봄비 → 여름밤 → 가을길 → 봄비 → 여름밤`. `.warn`: 무한 이터레이터에 `[...repeat(list)]`를 쓰면 끝나지 않는다
- inout: `.vs` 카드 두 장, 카드마다 실행 예제 하나씩. 내부 반복자 `list.forEach(...)`(`Playlist`의 메소드, `pre`에 둔다): 반복을 집합 객체가 제어해서 `break`로 멈출 수 없다 → `봄비` / `여름밤` / `가을길`. 외부 반복자 `next()` 두 번: 클라이언트가 제어해서 두 번째 곡에서 멈춘다 → `봄비` / `여름밤`
- java: 실행하지 않는 표시용 코드. 향상된 for문이 `Iterable`의 `iterator()`를 쓴다(JS `for...of`와 같은 원리). `.warn`: 향상된 for문으로 돌면서 `list.remove()`를 부르면 기본적으로 `ConcurrentModificationException`. `.note`: 반복 중에 지우려면 `it.remove()`

**Blocked by:** 03 (lazy·inout이 제너레이터 버전을 `pre`로 다시 쓴다)

**Status:** resolved

- [x] lazy와 inout(내부·외부 각각) 예제가 `jsrun`으로 실행·대조되고 위 결과를 출력한다. 기대 결과를 일부러 틀리게 바꾸면 빌드가 멈춘다
- [x] java 코드는 `examples.txt`에 "실행하지 않음"으로 남는다
- [x] 나레이션이 CME를 "기본적으로"로 완화하고, `forEach`는 "`break`로 멈출 수 없다"는 뜻으로만 말한다
- [x] inout 카드의 노래 색이 다른 장면과 같다(봄비 k1 · 여름밤 k2 · 가을길 k3)
- [x] 화면에 없는 메소드·이름을 나레이션이 부르지 않는다
- [x] HyperFrames check에서 세 장면의 겹침·넘침이 없다
- [x] 코드 한 줄 33자 이하

## Comments

- 2026-12-04 구현·빌드 대조·검증 완료.
