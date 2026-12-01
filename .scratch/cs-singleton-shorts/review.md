# 내용 검토: cs-singleton-shorts (싱글톤 패턴)

검토일: 2026-11-30 · 대상: `script.json`, `build.py`(화면·EXEC), `examples.txt`, `.scratch/cs-singleton-shorts/youtube.md`
실행 확인 환경: Node.js v24, OpenJDK 25 (저장소 밖 scratch 폴더에서 예제를 다시 실행)

## 요약

| 심각도 | 건수 |
|---|---|
| 오류 | 0 |
| 오해 소지 | 3 |
| 개선 제안 | 2 |

- 사실이 틀린 곳은 찾지 못했다. GoF 사실(1994·4명·23개·5/7/11·생성 패턴), 예제 출력, 자바 컴파일 오류 문구, JS 문법 설명은 모두 근거와 맞다.
- 화면 코드와 `examples.txt`는 일치하고, 내가 다시 실행한 결과도 같다(basic `연결! true`, trap `연결! 연결! false`, guard `연결! true`, module `연결! true`, leak `연결! / kim → lee / lee → lee`, 자바 `Database() has private access in Database`).
- 나레이션 문장("연결은 한 번만", "비교 결과는 폴스", "김의 결과도 리가 돼요")도 실제 출력과 맞다.
- 고칠 만한 곳은 "단정이 지나친" 세 문장이다: 자바는 synchronized가 **필요**, 자바스크립트는 이 걱정이 **없다**, 자바스크립트는 new를 **못 막는다**.

---

## 지적 사항

### 1. [오해 소지] 자바는 "싱크로나이즈드가 필요"하다는 일반화

- **위치**: `trap` 나레이션 "대신 자바는 여러 스레드가 동시에 부르면 객체가 두 개 생길 수 있어 싱크로나이즈드가 필요하고", 화면 `.note` "자바: 여러 스레드가 동시에 부르면 객체 2개 위험 → synchronized", 유튜브 설명 💡 줄
- **문제**: 경쟁 문제는 "처음 부를 때 만드는"(게으른 초기화) `getInstance()`에만 해당한다. `private static final Database INSTANCE = new Database();`처럼 클래스 초기화 때 만드는 방식은 JVM이 클래스 초기화를 잠금으로 한 번만 실행하므로 synchronized 없이도 객체가 하나다. 지금 문장은 "자바 싱글톤에는 항상 synchronized가 필요하다"로 들린다. 또 화면의 자바 코드에는 `getInstance()`가 없어서 "무엇을 동시에 부르는지"가 화면에 없다.
  - 경쟁 자체는 사실이다: 동기화 없는 게으른 `get()`을 스레드 8개로 동시에 부르게 해 보니 생성자가 8번 실행되고 서로 다른 객체가 7개 나왔다(`made=8 distinct=7`).
- **근거**
  - JLS SE 25 §12.4.2 "Detailed Initialization Procedure" — https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.4.2 : "For each class or interface C, there is a unique initialization lock LC." 이미 초기화돼 있으면 "no further action is required". 즉 클래스 초기화는 스레드 사이에서 한 번만 실행된다.
- **수정 제안**: "자바에서 처음 부를 때 만드는 방식이면, 여러 스레드가 동시에 부를 때 객체가 두 개 생길 수 있어 싱크로나이즈드 **같은 처리**가 필요하고…". 화면 메모도 "처음 부를 때 만들면 → `synchronized` 등". 자바 구현 상세는 범위 밖이므로 이 정도 완화로 충분하다.

### 2. [오해 소지] 자바스크립트는 "이 걱정이 없어요"

- **위치**: `trap` 나레이션 "자바스크립트는 기본적으로 한 스레드라 이 걱정이 없어요", 화면 "자바스크립트: 기본적으로 한 스레드라 해당 없음", 유튜브 설명 "자바스크립트는 기본적으로 한 스레드라 해당 없어요"
- **문제**: "기본적으로 한 스레드"는 맞다(확인된 사실 참고). 하지만 "걱정이 없다"는 `getInstance()`가 **동기**일 때만 맞다. 연결처럼 만들 때 `await`가 들어가는 비동기 `getInstance()`는, 첫 호출이 기다리는 사이 두 번째 호출이 `#instance`가 비어 있는 것을 보고 또 만든다. 실제로 `static async getInstance()`(생성 중 `await` 50ms)를 `Promise.all`로 두 번 부르니 `연결!`이 두 번, `a === b`는 `false`였다. 이 영상의 `leak` 장면이 바로 같은 원리(기다리는 동안 다른 요청이 끼어듦)를 보여 주므로, 입문자가 "JS 싱글톤은 동시성 문제가 전혀 없다"로 받아들이면 뒤 장면과도 어긋난다. 그리고 "DB 연결"은 영상이 직접 드는 예시인데, 실제 DB 연결은 보통 비동기다.
- **근거**
  - MDN `await` — https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/await (Description): "Using await pauses the execution of its surrounding async function", "the caller of the async function resumes execution". 같은 문서 "Control flow effects of await"에서는 중간에 끼어드는 실행이 "introduce unnecessary race conditions"할 수 있다고 쓴다.
  - MDN JavaScript execution model — https://developer.mozilla.org/en-US/docs/Web/JavaScript/Event_loop ("Run-to-completion"): 함수는 "cannot be preempted". 동기 코드 한 덩어리가 중간에 끊기지 않는다는 뜻이므로, 걱정이 없는 범위는 "동기로 끝나는 코드"까지다.
- **수정 제안**: "자바스크립트는 기본적으로 한 스레드라, 겟 인스턴스가 기다림 없이 끝나면 이 걱정이 없어요." 화면: "자바스크립트: 기본적으로 한 스레드 → 동기 코드면 해당 없음". 설명란에도 같은 완화를 넣는다.

### 3. [오해 소지] "자바스크립트는 new를 못 막는다"

- **위치**: `outro` 나레이션 "자바스크립트는 뉴를 못 막으니 생성자에서 리턴해요", 정리 목록 EXEC[1] "JS는 new를 못 막음 → 생성자에서 return"
- **문제**: 자바스크립트에 **private 생성자 문법**이 없는 것은 맞지만, `new`를 막는 것 자체는 가능하다. 생성자에서 static private 플래그를 확인해 `TypeError`를 던지면 된다(MDN이 이 방법을 예시로 보여 준다. 직접 실행했을 때도 `new Database()`가 막혔다). 게다가 영상의 `guard` 장면 제목이 "생성자로 막기"라서, 정리의 "못 막음"과 서로 어긋난다. `trap` 장면 설명 "자바스크립트엔 private 생성자가 없다"는 정확하다.
- **근거**
  - MDN Private properties, "Simulating private constructors" — https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/Private_properties#simulating_private_constructors : JS는 "does not have a native way to do this, but it can be accomplished by using a private static flag."
- **수정 제안**: EXEC "JS엔 private 생성자가 없음\n→ 생성자에서 return", 나레이션 "자바스크립트는 프라이빗 생성자가 없으니 생성자에서 리턴해요". 33자 제한·정리 줄 강조 키워드(`EXEC_SAID` "자바스크립트는")는 그대로 쓸 수 있다.

### 4. [개선 제안] 모듈은 "한 번만 실행" — 같은 경로(URL)일 때

- **위치**: `module` 나레이션 "모듈은 처음 임포트될 때 한 번만 실행되고, 그 결과가 재사용돼요", 화면 "모듈은 처음 import될 때 한 번만 실행", 설명 3번
- **문제**: 영상 범위(같은 파일을 같은 경로로 import)에서는 정확하다. 다만 Node는 모듈을 **URL 단위**로 캐시하므로, 쿼리·조각이 다른 지정자(`./db.js?v=2`)로 불러오면 다시 실행된다. 실제로 그렇게 불러오니 `연결!`이 두 번 찍히고 `false`가 나왔다. CommonJS와 ES 모듈로 같은 파일을 따로 불러오는 경우(범위 밖)도 마찬가지다. 스펙에서 "한 번 실행·재사용까지만 말한다"고 정했으므로 지금 문장은 그대로 둬도 된다. 고친다면 아주 짧게만 보탠다.
- **근거**
  - Node.js ESM 문서 "URLs" — https://nodejs.org/api/esm.html#urls : "ES modules are resolved and cached as URLs." · "file: URLs" 절: "Modules are loaded multiple times if the import specifier … has a different query or fragment."
  - ECMAScript 사양 HostLoadImportedModule — https://tc39.es/ecma262/#sec-HostLoadImportedModule : 같은 (referrer, moduleRequest)는 같은 결과를 내야 한다. Evaluate()/InnerModuleEvaluation — https://tc39.es/ecma262/#sec-innermoduleevaluation : 상태가 이미 "evaluated"면 다시 실행하지 않는다.
- **수정 제안**(선택): 화면 메모에 `<small>같은 경로로 import하면</small>` 정도만 덧붙인다. 나레이션은 그대로 둬도 된다.

### 5. [개선 제안] "정의는 두 가지예요"

- **위치**: `hook` 나레이션 "정의는 두 가지예요."
- **문제**: GoF의 Intent는 두 요소로 된 **한 문장**이다. "정의가 두 개 있다"로 들릴 수 있다. 화면은 1·2 번호 목록이라 시각적으로는 문제가 없다.
- **근거**: GoF Singleton 절(MIT에 있는 책 HTML판) — https://people.csail.mit.edu/addy/pattern/pat3e.htm "Intent": "Ensure a class only has one instance, and provide a global point of access to it."
- **수정 제안**: "정의는 두 부분으로 돼 있어요." 또는 "정의에는 두 가지가 들어 있어요."

---

## 확인된 사실

| 주장 (위치) | 판정 | 근거 |
|---|---|---|
| 1994년 GoF 『Design Patterns』, 저자 4명 (hook, 설명) | 맞음. 출간 1994-10-31, 판권 표기는 1995라서 댓글에서 "1995"라는 지적이 나올 수는 있다 | 출판사 InformIT — https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780201633610 (Gamma, Helm, Johnson, Vlissides · "Published Oct 31, 1994") |
| 23개 패턴 (hook, 화면) | 맞음 | 같은 출판사 페이지 설명: "these 23 patterns allow designers…" |
| 생성 5 · 구조 7 · 행위 11, 싱글톤은 생성 패턴 (hook 칩, GLOSSARY) | 맞음 | 2차 출처: https://en.wikipedia.org/wiki/Design_Patterns (패턴 목록 절. Creational 목록에 Singleton) |
| 정의: 객체가 오직 하나임을 보장 + 전역 접근점 제공 (hook, outro, 설명) | 맞음(원문을 충실히 옮김) | https://people.csail.mit.edu/addy/pattern/pat3e.htm "Intent" (위 인용) |
| 생성 패턴 = 객체를 만드는 방법을 다룸 | 맞음(요지) | 2차 출처: Wikipedia Design Patterns "Creational" 분류 설명 |
| `#` 필드는 클래스 밖에서 쓸 수 없음 (basic) | 맞음. 실행하면 `SyntaxError: Private field '#i' must be declared in an enclosing class` | MDN Private properties — https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/Private_properties : "It is a syntax error to refer to # names from outside of the class." |
| 자바스크립트엔 private 생성자가 없다 (trap 화면) | 맞음 | 같은 MDN 페이지 "Simulating private constructors": "JavaScript does not have a native way to do this" |
| 생성자가 객체를 리턴하면 new의 결과가 그 객체 (guard) | 맞음. base 클래스라도 `this` 객체는 먼저 만들어졌다가 버려지지만, "new의 결과"에 대한 설명은 정확하다 | MDN `new` — https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new : "this return value becomes the result of the whole new expression" · ECMAScript [[Construct]] — https://tc39.es/ecma262/#sec-ecmascript-function-objects-construct-argumentslist-newtarget : "If result.[[Value]] is an Object, return result.[[Value]]" |
| 모듈은 처음 import될 때 한 번 실행되고 재사용 (module) | 맞음(같은 URL 기준. 지적 4) | ECMAScript InnerModuleEvaluation(이미 evaluated면 다시 실행 안 함), Node.js ESM "URLs"(URL 단위 캐시) |
| JS는 기본적으로 한 스레드 (trap) | 맞음. "기본적으로" 완화가 적절하다(워커는 범위 밖). 참고로 워커는 각자 에이전트를 가지므로 워커마다 싱글톤이 따로 생긴다 | MDN execution model — https://developer.mozilla.org/en-US/docs/Web/JavaScript/Event_loop : "An agent is a thread", "each worker creates its own agent" |
| 자바 private 생성자 → 클래스 밖 new는 컴파일 오류, 문구 `has private access` (trap) | 맞음. javac 25에서 `Database() has private access in Database`. "클래스 밖"은 정확히는 "최상위 클래스 본문 밖"(중첩 클래스는 접근 가능)이지만, 입문자용으로는 충분하다 | JLS SE 25 §6.6.1 — https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.6.1 : "Access occurs from within the body of the top level class…" |
| 동기화 없는 게으른 getInstance는 경쟁 시 객체가 여러 개 (trap) | 맞음(직접 실행: 스레드 8개 → 서로 다른 객체 7개). 범위는 지적 1 참고 | JLS §12.4.2 서두: "some other thread may be trying to initialize the same class… at the same time"(초기화 잠금이 필요한 이유) |
| leak: 김이 기다리는 동안 리가 덮어써 김의 결과도 리 | 맞음. 출력이 `kim → lee`, `lee → lee` | MDN `await`: await에서 함수가 멈추고 호출자가 계속 실행된다 |
| 장점: 어디서나 같은 하나, 비싼 자원 한 번 (pros) | 일반적인 설명과 맞음. GoF Consequences의 "Controlled access to sole instance"에 해당. "자원 절약"은 GoF가 아닌 실무 설명 | https://people.csail.mit.edu/addy/pattern/pat3e.htm "Consequences" |
| 단점: 전역 상태, 테스트 어려움·가짜 객체로 바꾸기 어려움 (cons) | 널리 알려진 비판과 맞음 | 2차 출처: https://en.wikipedia.org/wiki/Singleton_pattern "Criticism"("introduces global state", "difficulties with unit testing" — Brian Button 2004, Miško Hevery 2008 인용) |
| 화면 코드 = 실제 실행 코드 | 일치 | `examples.txt`와 `build.py`의 DB/USE/TRAP_JS/GUARD/MOD/LEAK을 대조하고 다시 실행 |

## 근거 미확보 의견

- `cons` 셋째 "서버에서는 모든 요청이 같은 객체를 함께 써요"는 Node 한 프로세스를 기준으로 하면 맞다. 여러 프로세스(cluster)나 서버리스에서는 프로세스마다 따로 생긴다. 범위 밖(여러 프로세스 환경)이라 지적하지 않는다.
- `leak` 장면의 교훈("사용자마다 다른 데이터는 싱글톤에 넣지 않기")은 싱글톤만이 아니라 모듈 수준 변수 전반에 해당한다. 영상 맥락상 문제는 없어 의견으로만 남긴다.

## 반영 (2026-11-30)

지적 5건 모두 반영 — 대본·화면·유튜브 설명 수정 후 음성 재생성, 검증·렌더링 다시 통과(2:38).

1. trap 자바 메모·나레이션·설명: "처음 부를 때 만드는 방식이면 … synchronized 같은 처리"
2. trap JS: "기본적으로 한 스레드 · getInstance 안에 await가 없으면 해당 없음"
3. 정리 목록·나레이션: "JS엔 private 생성자가 없음 → 생성자에서 return", guard 나레이션 "뉴로도 같은 객체가 나오게 하려면"
4. module: "같은 경로의 모듈은 처음 import될 때 한 번만 실행"
5. hook: "정의는 두 부분으로 돼 있어요"
