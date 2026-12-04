# 04: STEP 4·5 JS Proxy·Spring·비교

**What to build:** jsproxy, spring, compare 장면을 대본 → 음성 → 화면까지 완성한다.

- jsproxy: `new Proxy(target, handler)`의 `get` 트랩으로 속성 읽기를 가로챈다 → `읽기: title` / `프록시 패턴`. `.note`: 내장 `Proxy`는 패턴 자체가 아니라 패턴을 쉽게 만드는 언어 기능이고, Vue 3의 `reactive()`가 이걸로 만들어졌다
- spring: `@Transactional`도 프록시가 실제 객체를 감싸 트랜잭션을 열고 닫는다는 그림과, 5줄 이하 표시용 자바 코드(실행 안 함, `examples.txt`에 "실행하지 않음"). `.warn`: 기본 프록시 모드에서는 같은 클래스 안에서 `this`로 부르면 프록시를 안 거쳐 트랜잭션이 적용되지 않는다
- compare: `.vs` 카드 두 장 — 프록시(접근 제어) vs 데코레이터(기능 추가), 구조는 같다. 데코레이터는 처음 듣는 사람도 알게 한 줄로 정의한다. 아래 `.note`: Nginx 같은 프록시 서버도 같은 아이디어를 네트워크에 쓴 것

**Blocked by:** 02 (03과는 의존하지 않지만 같은 `build.py`를 고치므로 03 다음에 진행한다)

**Status:** resolved

- [x] jsproxy 예제가 `jsrun`으로 실행·대조되고 `읽기: title` / `프록시 패턴`을 출력한다. 기대 결과를 일부러 틀리게 바꾸면 빌드가 멈춘다
- [x] Vue 문장은 "`reactive()`가 Proxy로 만들어졌다"이고 "Vue 반응성은 전부 Proxy"라고 말하지 않는다
- [x] Spring 경고에 "기본 프록시 모드"라는 조건이 들어 있고, 원문 문장과 대조했다
- [x] 데코레이터 비교에 "구조는 비슷하고 의도가 다르다" 밖의 단정(겹 수 등)이 없다
- [x] `target`(자바스크립트 인자)과 리얼 서브젝트를 같은 말로 섞어 쓰지 않는다
- [x] HyperFrames check에서 세 장면의 겹침·넘침이 없다
- [x] 코드 한 줄 33자 이하

## Comments

- 2026-12-04 구현·빌드 대조·검증 완료.
