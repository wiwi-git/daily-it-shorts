# 03: STEP 2 new 함정 + 생성자로 막기

**What to build:** 자바스크립트의 `getInstance()`만으로는 객체 하나를 보장할 수 없다는 함정과, 그 해결을 보여 주는 두 장면.

- trap: 위 카드 자바스크립트 — `getInstance()` 뒤에 `new Database()`를 직접 부르면 `연결!`이 다시 찍히고 `a === c` → `false`. 아래 카드 자바 — `private` 생성자인 클래스에 `new Database()` → 컴파일 오류(`has private access`). 위아래로 쌓고 카드마다 라벨·결과 상자. 하단 `.note`: 자바는 동시 호출 시 객체 2개 위험 → `synchronized` · 자바스크립트는 기본적으로 한 스레드라 해당 없음
- guard: 생성자 안에서 이미 있는 객체를 `return` → `new`를 두 번 해도 `연결!` 한 번, `true`

**Blocked by:** 02

**Status:** resolved

- [x] trap의 JS 예제가 `node`로, 자바 예제가 컴파일 오류 대조로 확인되고, 기대가 틀리면 빌드가 멈춘다
- [x] guard 예제가 `node`로 실행·대조된다
- [x] 스레드 메모를 나레이션에서 말하고 화면에도 보여 준다. "한 스레드"는 "기본적으로"로 완화한다
- [x] 자바 비교 카드가 기존 용어(접근 제어자, 경쟁 조건, 동기화)를 쓴다
- [x] 코드 한 줄 33자 이하. 생성자 안의 긴 `if … return` 줄은 의미 단위로 나눈다
- [x] trap 장면이 하단 300px(쇼츠 UI 영역)을 침범하지 않고 겹침·넘침이 없다
- [x] 나레이션이 화면 결과와 같은지 직접 확인했다

## Comments

- trap: JS `연결! 연결! false`, 자바 `Database() has private access in Database`(OpenJDK 25.0.4.1).
- guard: `연결!`/`true`.
