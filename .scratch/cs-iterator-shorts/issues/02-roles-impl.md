# 02: STEP 2 구조·직접 구현

**What to build:** roles와 impl 장면을 대본 → 음성 → 화면까지 완성한다.

- roles: 역할 다섯 개 그림. 클라이언트 → 집합 객체(`createIterator()`) → 이터레이터(`hasNext()`·`next()`). 구체 집합 객체 `Playlist`, 구체 이터레이터 `PlaylistIterator`를 각 칸에 적는다. 클라이언트는 이터레이터만 알고 저장 방식은 모른다는 핵심을 보여 준다. 역할 색은 노래 색(k1~k3)과 겹치지 않게 정하고 이후 장면에서도 같게 쓴다
- impl: `PlaylistIterator`가 지금 노드를 기억하고 `hasNext()`·`next()`를 제공한다. `createIterator()`와 리스트 생성은 `pre`에 넣고, 보이는 코드는 `PlaylistIterator`와 `list.createIterator()`로 받은 이터레이터의 while 루프다. 결과 `봄비` / `여름밤` / `가을길`. `.note`: 저장 방식이 바뀌면 이터레이터만 고치고 클라이언트 루프는 그대로

**Blocked by:** 01

**Status:** resolved

- [x] impl 예제가 `jsrun`으로 실행·대조되고 `봄비` / `여름밤` / `가을길`을 출력한다. 기대 결과를 일부러 틀리게 바꾸면 빌드가 멈춘다
- [x] roles 그림의 역할 이름·메소드 이름이 impl 코드와 같다
- [x] 화면에 없는 메소드·이름을 나레이션이 부르지 않는다
- [x] impl 장면(17줄)을 390px 폭으로 줄여 모바일에서 읽히는지 확인했다
- [x] HyperFrames check에서 두 장면의 겹침·넘침이 없다
- [x] 코드 한 줄 33자 이하

## Comments

- 2026-12-04 구현·빌드 대조·검증 완료.
