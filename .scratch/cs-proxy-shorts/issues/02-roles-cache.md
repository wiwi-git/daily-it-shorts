# 02: STEP 2 구조·캐시 프록시

**What to build:** roles와 cache 장면을 대본 → 음성 → 화면까지 완성한다.

- roles: 클라이언트 → 프록시 → 리얼 서브젝트 그림. 프록시와 리얼 서브젝트가 같은 서브젝트(공통 인터페이스, `getVideo(id)`)를 따르므로 클라이언트는 어느 쪽을 받았는지 모른다. 색은 리얼 서브젝트 k1 · 프록시 k2 · 클라이언트 k3
- cache: `CacheProxy`가 리얼 서브젝트를 감싸고 같은 id는 `Map`에서 돌려준다. `watch(new CacheProxy(real))` → `서버 호출: 1회`. `VideoServer`·`watch`는 보이지 않는 앞 코드(`pre`)로 넣고, "`watch`와 `VideoServer`는 0줄 수정" `.note`를 둔다

**Blocked by:** 01

**Status:** resolved

- [x] cache 예제가 `jsrun`으로 실행·대조되고 `서버 호출: 1회`를 출력한다. 기대 결과를 일부러 틀리게 바꾸면 빌드가 멈춘다
- [x] 클라이언트 `watch`가 problem 장면과 글자 하나 다르지 않다
- [x] roles 그림과 cache 코드에서 역할 색이 같다
- [x] 화면에 없는 메서드·이름을 나레이션이 부르지 않는다
- [x] cache 장면을 390px 폭으로 줄여 모바일에서 읽히는지 확인했다
- [x] HyperFrames check에서 두 장면의 겹침·넘침이 없다
- [x] 코드 한 줄 33자 이하

## Comments

- 2026-12-04 구현·빌드 대조·검증 완료.
