# 내용 검토: cs-proxy-shorts (프록시 패턴)

검토일: 2026-12-04 · 대상: `cs-proxy-shorts/script.json`, `cs-proxy-shorts/build.py`(화면·EXEC), `cs-proxy-shorts/examples.txt`, `.scratch/cs-proxy-shorts/spec.md`, `GLOSSARY.md`(구조 패턴·프록시 관련·데코레이터 패턴 항목)
실행 확인 환경: Node.js v24.11.1 (scratchpad 폴더에서 `examples.txt`의 실행 예제 5개를 다시 실행)
출처는 모두 2026-12-04에 새로 받아 원문 문장을 검색해 대조했다.

## 요약

| 심각도 | 건수 |
|---|---|
| 오류 | 0 |
| 개선 | 2 |
| 참고 | 6 |

- GoF 정의(Intent)·구조 패턴 분류와 7개 목록·1994년·저자 4명·23개 패턴, MDN `Proxy`/`get` 트랩, Vue 3 `reactive()`=Proxy / `ref`=getter·setter, Spring 기본 프록시 모드의 자기 호출 함정, Nginx 프록시 서버 설명은 모두 1차 출처와 맞다.
- 화면 코드와 `examples.txt`는 일치하고, 다시 실행한 5개 결과가 모두 기대 출력과 같다. 나레이션의 "서버 호출이 한 번으로", "영상 로딩이 한 번만", "서버 호출은 0회"도 실제 출력과 맞다.
- 이전·다음 편 언급 없음(`지난`/`다음`/`이전`/`편` 검색 0건). 나레이션에만 나오고 화면에 없는 내용도 없다.
- 고칠 만한 곳: "구조가 **똑같은**"(GoF는 "비슷한"), "트랜잭셔널 애너테이션**도 프록시예요**"(애너테이션이 프록시인 것이 아니라 프록시로 동작).

---

## 개선

### 1. 데코레이터와 "구조가 똑같다"

- **장면**: `compare` 나레이션, 화면 `.same`, `outro` EXEC 6번 (GLOSSARY `데코레이터 패턴`도 "감싸는 구조는 프록시 패턴과 같지만")
- **현재 문구**: 나레이션 "구조가 똑같은 패턴이 데코레이터예요" / 화면 "구조는 같다 · 같은 인터페이스로 감싼다" / EXEC "데코레이터와 구조는 같고\n목적이 다르다"
- **근거**: GoF 4장 토론(Structural Patterns 논의) — https://www.cs.unc.edu/~stotts/GOF/hires/disc4.htm : "Another pattern with a structure similar to Decorator's is Proxy" / GoF Proxy Related Patterns — https://www.cs.unc.edu/~stotts/GOF/hires/pat4g.htm : "decorators can have similar implementations as proxies, decorators have a different purpose". 같은 절에서 원격 프록시는 실제 객체를 직접 참조하지 않는다고 구분하고, 프록시는 재귀적 합성용이 아니라고 적는다.
- **판단**: "같은 인터페이스로 감싼다"는 맞지만, "똑같다"는 원문("similar")보다 세다. 의도가 다르다는 결론은 원문과 정확히 일치한다.
- **제안 수정**: 나레이션 "구조가 거의 같은 패턴이 데코레이터예요" (또는 "구조가 비슷한"). 화면 `.same` "구조는 비슷하다 · 같은 인터페이스로 <b>감싼다</b>", EXEC "데코레이터와 구조는 비슷하고\n목적이 다르다". 나레이션을 바꾸면 EXEC_SAID("데코레이터와는")는 그대로 둬도 된다. GLOSSARY는 "감싸는 구조는 프록시 패턴과 비슷하지만"으로 맞춘다.

### 2. "스프링의 트랜잭셔널 애너테이션도 프록시예요"

- **장면**: `spring` 나레이션, 화면 title "@Transactional도 프록시"
- **현재 문구**: "스프링의 트랜잭셔널 애너테이션도 프록시예요. 프록시가 실제 객체를 감싸서 트랜잭션을 열고 닫아요."
- **근거**: Spring Framework 레퍼런스 Understanding the Declarative Transaction Implementation — https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/tx-decl-explained.html : "this support is enabled via AOP proxies" / "an AOP proxy ... to drive transactions around method invocations"
- **판단**: 애너테이션 자체는 메타데이터이고, 프록시는 그 메타데이터를 보고 만들어지는 객체다. 입문자가 "애너테이션 = 프록시"로 오해할 수 있다. 두 번째 문장("감싸서 트랜잭션을 열고 닫아요")은 "drive transactions around method invocations"의 쉬운 풀이로 타당하다.
- **제안 수정**: 나레이션 "스프링의 트랜잭셔널 애너테이션도 프록시로 동작해요." 화면 title "@Transactional도 프록시로" 또는 "@Transactional 뒤엔 프록시".

---

## 참고

### 3. 캐시 프록시는 GoF가 이름 붙인 종류가 아니다

- **장면**: `kinds` 나레이션·표, `outro` EXEC 3번
- **현재 문구**: "프록시는 하는 일에 따라 이름이 달라요. 캐시 프록시, 가상 프록시, 보호 프록시, 원격 프록시예요."
- **근거**: GoF Proxy Applicability — https://www.cs.unc.edu/~stotts/GOF/hires/pat4g.htm : remote proxy, virtual proxy, protection proxy, "A smart reference is a replacement for a bare pointer" (네 번째는 스마트 참조). 캐싱은 Participants에서 "virtual proxies may cache additional information"으로만 나온다. Wikipedia Proxy pattern — https://en.wikipedia.org/wiki/Proxy_pattern : "extra functionality can be provided, for example caching".
- **판단**: 영상은 표를 GoF 인용으로 내세우지 않으므로 틀린 것은 아니다. 스펙이 스마트 참조를 범위 밖으로 둔 것도 의도된 선택이다. 그대로 둬도 된다. 설명란(youtube.md)에 출처를 쓸 때 "GoF의 4종"처럼 적지 않도록만 주의.

### 4. 원격 프록시 "다른 컴퓨터의 객체"

- **장면**: `kinds` 표 "다른 컴퓨터의 객체를 내 것처럼 부른다"
- **근거**: GoF — https://www.cs.unc.edu/~stotts/GOF/hires/pat4g.htm : "A remote proxy provides a local representative for an object in a different address space."
- **판단**: 원문은 "다른 주소 공간"(같은 컴퓨터의 다른 프로세스 포함)이라 "다른 컴퓨터"는 좁힌 풀이다. GLOSSARY도 "다른 컴퓨터(다른 주소 공간)"로 정해 두었고 입문자용으로 이해하기 쉬우므로 유지 가능.

### 5. "역할이 넷"과 GoF 참여자(Participants)

- **장면**: `roles` 나레이션 "프록시 패턴엔 역할이 넷 있어요"
- **근거**: GoF Participants — https://www.cs.unc.edu/~stotts/GOF/hires/pat4g.htm : Proxy, Subject("defines the common interface for RealSubject and Proxy"), RealSubject("defines the real object that the proxy represents") 세 개만 참여자로 나열된다.
- **판단**: 클라이언트는 구조 그림에는 나오지만 참여자 목록에는 없다. 클라이언트를 함께 보여 주는 것은 이해에 도움이 되므로 유지 가능. 더 정확히 하려면 "프록시 패턴엔 세 역할이 있고, 이걸 쓰는 클라이언트가 있어요" 정도.

### 6. "진짜 플레이어" 용어

- **장면**: `kinds` 나레이션 "레이지 플레이어는 처음 플레이할 때 진짜 플레이어를 만들어서"
- **근거**: GLOSSARY `리얼 서브젝트` — 실제 일을 하는 객체, 처음 한 번 "리얼 서브젝트(실제 객체)"로 풀어 쓴다.
- **판단**: 뜻은 통하지만 영상 다른 곳은 "실제 객체"로 통일했다. "실제 플레이어를 만들어서"로 바꾸면 용어가 맞는다(음성 재생성 필요하므로 선택).

### 7. Spring 예시의 범위 — `buy()`가 트랜잭션이 없을 때의 이야기

- **장면**: `spring` 코드·`.warn`
- **현재 문구**: "같은 클래스 안에서 this로 부르면 프록시를 안 거쳐 트랜잭션이 적용되지 않는다"
- **근거**: Using @Transactional — https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html : "self-invocation ... does not lead to an actual transaction at runtime even if the invoked method is marked with @Transactional"
- **판단**: 화면 코드의 `buy()`에 `@Transactional`이 없으므로 문장과 코드가 정확히 맞는다. (호출하는 쪽이 이미 트랜잭션 안이면 그 트랜잭션에 묶여 실행되고, `order()` 자신의 설정만 무시된다 — 쇼츠에서 다룰 필요는 없음.) 코드 수정 불필요.

### 8. 보호 프록시 예제의 "비공개 영상 9"

- **장면**: `guard` 코드
- **판단**: 스펙은 "비공개 영상 id 9"라고 하지만 화면·나레이션은 "비공개"를 말하지 않고, `GuardProxy`는 id와 무관하게 `role !== 'owner'`면 막는다. 나레이션("역할이 오너가 아니면 에러를 던져서 막아요")과 코드가 정확히 일치하므로 문제없다. 스펙 문구만 실제와 다르다는 기록.

---

## 확인한 주장 (근거와 일치)

| 장면 | 주장 | 출처 |
|---|---|---|
| hook | 정의: 다른 객체에 대한 접근을 제어하려고 그 객체의 대리자를 둔다 | GoF Proxy Intent — https://www.cs.unc.edu/~stotts/GOF/hires/pat4g.htm : "Provide a surrogate or placeholder for another object to control access to it." |
| hook | 구조 패턴 = 클래스와 객체를 엮어 더 큰 구조를 만든다 | GoF 4장 — https://www.cs.unc.edu/~stotts/GOF/hires/chap4-0.htm : "concerned with how classes and objects are composed to form larger structures" |
| hook | 구조 패턴 7개(어댑터·브리지·컴포지트·데코레이터·퍼사드·플라이웨이트·프록시) | https://en.wikipedia.org/wiki/Design_Patterns (Structural: Adapter … Flyweight, Proxy) |
| hook | 1994년, 23개 패턴, 저자 4명 | Pearson — https://www.pearson.com/en-us/subject-catalog/p/design-patterns-elements-of-reusable-object-oriented-software/P200000009480 : "Published by Addison-Wesley Professional (31 October 1994)"; Wikipedia: "describing 23 classic software design patterns", 저자 Gamma·Helm·Johnson·Vlissides |
| roles | 서브젝트 = 프록시와 리얼 서브젝트의 공통 인터페이스, 그래서 바꿔 끼울 수 있다 | GoF Participants: "so that a Proxy can be used anywhere a RealSubject is expected" |
| kinds | 가상 프록시 = 처음 쓸 때 만든다 | GoF: "A virtual proxy creates expensive objects on demand." |
| kinds/guard | 보호 프록시 = 권한이 없으면 막는다 | GoF: "protection proxies check that the caller has the access permissions" |
| compare | 데코레이터 = 감싸서 기능을 덧붙인다 | GoF Decorator Intent — https://www.cs.unc.edu/~stotts/GOF/hires/pat4d.htm : "Attach additional responsibilities to an object dynamically." |
| compare | 프록시는 접근 제어, 데코레이터는 기능 추가가 목적 | GoF Proxy Related Patterns: "A decorator adds one or more responsibilities ... whereas a proxy controls access" |
| jsproxy | `new Proxy(target, handler)`, 다른 객체의 동작을 가로챔 | MDN Proxy — https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy : "can intercept and redefine fundamental operations for that object"; 용어 handler·trap·target 정의 일치 |
| jsproxy | `get` 트랩이 속성 읽기를 가로챔 | MDN handler.get — https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/get : "Property access: proxy[foo] and proxy.bar" |
| jsproxy | Vue 3 `reactive()`는 Proxy로 만들었다(`ref`는 아님 — 영상도 reactive만 말함) | Vue — https://vuejs.org/guide/extras/reactivity-in-depth.html : "Proxies are used for reactive objects and getter / setters are used for refs." |
| spring | 프록시가 감싸서 트랜잭션을 열고 닫는다 | https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/tx-decl-explained.html : "drive transactions around method invocations" |
| spring | 기본 프록시 모드에서 자기 호출(`this`)은 트랜잭션 미적용 | https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html : "In proxy mode (which is the default), only external method calls coming in through the proxy are intercepted"; AOP Proxying — https://docs.spring.io/spring-framework/reference/core/aop/proxying.html : "self invocation via an explicit or implicit this reference will bypass the advice" |
| compare | Nginx 프록시 서버 = 중간에서 대신 받는다 | nginx Beginner's Guide — https://nginx.org/en/docs/beginners_guide.html : "a server that receives requests, passes them to the proxied servers"; ngx_http_proxy_module: "allows passing requests to another server" |
| problem/cache/kinds/guard/jsproxy | 실행 결과 3회 → 1회, 로딩 1번, 권한 없음·0회, `읽기: title` | Node.js v24.11.1에서 재실행, `examples.txt` 기대 출력과 모두 일치 |

## 코드 검토

- `CacheProxy`·`GuardProxy`는 `getVideo(id)`를, `LazyPlayer`는 `play()`를 리얼 서브젝트와 똑같이 가진다. 자바스크립트에는 인터페이스 선언이 없어 "같은 메서드를 가진다"가 곧 공통 인터페이스이며, 화면 문구("프록시도 리얼 서브젝트도 가진다")가 이를 정확히 표현한다. `calls`는 리얼 서브젝트에만 있지만 클라이언트(`watch`)는 쓰지 않고 `real.calls`로만 읽으므로 문제없다.
- `#cache`/`#real` private 필드, `??=`(Node 15+), `Map.has/set/get` 사용 모두 올바르다. `CacheProxy`는 같은 id에 같은 객체를 돌려준다(입문 예제로 적절, 만료·무효화는 스펙상 범위 밖).
- Spring 코드 5줄은 클래스 선언을 생략했지만, `@Transactional`이 없는 `buy()`가 `this.order()`를 부르는 구성이라 경고 문장과 정확히 맞는다.

## 결론

사실 오류는 없다. 데코레이터 비교의 "똑같다"를 "비슷하다/거의 같다"로, Spring 장면의 "애너테이션도 프록시예요"를 "프록시로 동작해요"로 다듬으면 원문과 더 정확히 맞는다. 둘 다 나레이션을 바꾸므로 음성 재생성(`gen_vo.py`)과 재빌드가 필요하다. 나머지 참고 항목은 그대로 둬도 된다.

## 반영 결과 (2026-12-04)

- 개선 1 반영: compare 나레이션 "구조가 똑같은" → "구조가 아주 비슷한", "모양은 같아도" → "모양은 비슷해도". 화면 "구조는 같다" → "구조는 비슷하다", 정리 6번·outro 나레이션도 "구조가 비슷해도 목적이 다르다"로 맞춤. GLOSSARY `데코레이터 패턴`, 스펙, youtube.md, 티켓 04도 같은 표현으로 고침
- 개선 2 반영: spring 나레이션 "트랜잭셔널 애너테이션도 프록시예요" → "프록시로 동작해요", 화면 제목 "@Transactional도 프록시로"
- 참고 "진짜 플레이어" 반영: kinds 나레이션 "실제 플레이어"(GLOSSARY 표기)
- 나머지 참고(캐시 프록시가 GoF 명명 종류가 아님, 원격 프록시 "다른 컴퓨터" 풀이, 클라이언트는 GoF 참여자 목록 밖, Spring 예시 범위, 비공개 영상 9 문구)는 입문자용 풀이로 의도한 선택이라 유지. 설명란은 "GoF의 4종"처럼 적지 않았다
- 음성 재생성 → 재빌드 → `tools/verify-video.sh` 통과(check 0건, 자막 공백 0초, 1080×1920, 오디오 있음, 2:34)
