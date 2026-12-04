# 03: STEP 3 JS 프로토콜·제너레이터

**What to build:** protocol과 generator 장면을 대본 → 음성 → 화면까지 완성한다.

- protocol: `Playlist`에 `[Symbol.iterator]()`를 더한다. 돌려주는 객체의 `next()`가 `{ value, done }`을 돌려준다. `for...of`와 `[...list]`가 바로 동작한다. 결과 `봄비` / `여름밤` / `가을길` / `[ '봄비', '여름밤', '가을길' ]`. 처음 한 번 이터러블(`[Symbol.iterator]`가 있는 객체)과 이터레이터(`next()`가 있는 객체)를 구분해 보여 준다. `.note`: 자바스크립트의 반복 프로토콜은 이터레이터 패턴을 언어에 넣은 것
- generator: 같은 `[Symbol.iterator]`를 `*`와 `yield`로 다시 쓴다. 결과 `[ '봄비', '여름밤', '가을길' ]`. `next()`·`{ value, done }`을 직접 만들지 않아도 같은 결과라는 것을 보여 준다

**Blocked by:** 02

**Status:** resolved

- [x] protocol·generator 예제가 `jsrun`으로 실행·대조되고 위 결과를 출력한다. 기대 결과를 일부러 틀리게 바꾸면 빌드가 멈춘다
- [x] 이터러블과 이터레이터를 섞어 쓰지 않는다(`for...of`는 이터러블을 받는다)
- [x] protocol 장면(19줄)이 넘치지 않는다. 넘치면 스펙의 줄이는 기준(출력 한 줄로 줄이기 등)을 적용하고, 390px 폭으로 줄여 모바일에서 읽히는지 확인했다
- [x] 화면에 없는 메소드·이름을 나레이션이 부르지 않는다
- [x] HyperFrames check에서 두 장면의 겹침·넘침이 없다
- [x] 코드 한 줄 33자 이하

## Comments

- 2026-12-04 구현·빌드 대조·검증 완료.
