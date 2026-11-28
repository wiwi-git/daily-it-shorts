# 스펙: 자바 입문 스물아홉 번째 — 스레드 기초 보충 (Runnable · extends Thread · 이름 · 상태)

Status: resolved

## Problem Statement

22편부터 `new Thread(() -> …)`를 계속 썼지만, 기초 몇 가지를 설명 없이 넘어갔다.

- 람다식이 실제로는 무엇인지(함수형 인터페이스 `Runnable`의 `run()`을 구현한 것) — 22편은 "람다식으로 할 일을 넘겨요"까지만 말함
- 22편 메모 한 줄로만 나온 `extends Thread` 방식과, 보통 `Runnable`을 쓰는 이유
- 22편 `run-trap`의 `Thread-0`, 27편 오류 메시지의 `Thread-1` — 스레드 이름이 어떻게 붙는지
- 스레드의 상태(`getState()`)와, 끝난 스레드를 `start()`로 다시 시작할 수 없다는 점

기준 자료: [../java-thread-shorts/not-covered.md](../java-thread-shorts/not-covered.md)의 `Runnable` 이름·`extends Thread` 코드(중간), 스레드 이름·스레드 상태(낮음). 2026-11-28 사용자가 A·B·D 세 편 제작을 맡기며 내용 결정을 위임했다. 스레드 입문 시리즈의 마무리 편이다.

## Solution

시리즈 스물아홉 번째 영상을 기존 영상과 같은 디자인·제작 방식으로 만든다. 썸네일도 하나 만든다.

- 영상 규격: 1080×1920, 2분 30초 이하, 1.2배 템포
- 핵심 메시지: 스레드에 넘기는 할 일은 **`Runnable`**이다(람다식은 그 짧은 표현). `Thread`를 물려받을 수도 있지만 보통 `Runnable`을 넘긴다. 스레드에는 **이름**과 **상태**가 있고, 한 번 끝난 스레드는 다시 시작할 수 없다
- 예시: 22편의 민수 85(k1)·서준 92(k2)

| id | 장면 | 진행 표시 | 내용 |
|---|---|---|---|
| hook | 도입 | — | 150px "스레드 <em>기초</em> 보충" + 22편부터 쓴 `new Thread(() -> …)` 한 줄 + 질문 세 개(람다의 정체 · Thread-0 · 다시 start?) |
| runnable | 1. 람다의 정체 Runnable | 1 | `Runnable task = () -> System.out.println("민수 85");` → `new Thread(task)` → 출력 `민수 85`. `.note` `Runnable` = `run()` 하나뿐인 함수형 인터페이스(19편) |
| extends | 2. Thread 물려받기 | 2 | `class Worker extends Thread { @Override public void run() { … "서준 92" } }` + `new Worker().start()` → `서준 92`. `.note` 클래스는 하나만 물려받을 수 있어서 보통은 `Runnable`을 넘긴다 |
| name | 3. 스레드 이름 | 3 | `new Thread(task)`의 `getName()` → `Thread-0`, `new Thread(task, "민수")` → `민수`. 22편 `Thread-0`·27편 `Thread-1` 연결 |
| state | 4. 상태와 start 두 번 | 4 | `getState()` → `NEW`, `start`·`join` 뒤 → `TERMINATED`, 다시 `t.start()` → `IllegalThreadStateException`. `.note` 그 사이 상태 이름(RUNNABLE·BLOCKED·WAITING·TIMED_WAITING) |
| outro | 정리 | — | 5줄 + "스레드 편 마무리" + 👍 구독 · 좋아요 |

## User Stories

1. 시청자로서, 22편부터 써 온 `new Thread(() -> …)`의 람다식이 무엇인지 알고 싶다. 외워서 쓰던 코드를 이해할 수 있기 때문이다.
2. 시청자로서, 람다식을 `Runnable` 변수에 담아 `new Thread(task)`에 넘기는 코드를 보고 싶다. 같은 일이라는 것을 확인할 수 있기 때문이다.
3. 시청자로서, `Runnable`이 `run()` 하나뿐인 함수형 인터페이스라는 것을 19편과 이어서 듣고 싶다.
4. 시청자로서, `Thread`를 물려받아 `run()`을 오버라이딩하는 방식을 보고 싶다. 다른 자료에서 이 코드를 만나면 알아볼 수 있기 때문이다.
5. 시청자로서, 이 방식에서도 `run()`이 아니라 `start()`를 불러야 한다는 것(22편 함정)을 다시 듣고 싶다.
6. 시청자로서, 보통 `Runnable`을 넘기는 이유(클래스는 하나만 물려받을 수 있음)를 한 문장으로 듣고 싶다.
7. 시청자로서, 이름을 안 주면 `Thread-0`처럼 자동 이름이 붙고, 생성자 두 번째 인자로 이름을 줄 수 있다는 것을 보고 싶다.
8. 시청자로서, 22편 `Thread-0`과 27편 오류 메시지의 `Thread-1`이 같은 규칙이라는 연결을 듣고 싶다.
9. 시청자로서, `getState()`로 `NEW`와 `TERMINATED`를 확인하는 코드를 보고 싶다.
10. 시청자로서, 끝난 스레드를 다시 `start()`하면 `IllegalThreadStateException`이 나는 것을 보고 싶다. 같은 스레드를 재사용하려는 실수를 막을 수 있기 때문이다.
11. 시청자로서, 정리 장면에서 스레드 편이 여기서 마무리된다는 말을 듣고 싶다.
12. 시청자로서, 단어 단위 자막과 모바일에서 읽히는 화면을 원한다.
13. 제작자로서, 모든 예제의 출력·실행 오류를 빌드가 실행해 대조하길 원한다.

## Implementation Decisions

- **새 영상 프로젝트**: `java-thread-basics-shorts`. 28편 스크립트를 복사해 장면만 바꾼다. 공용 모듈은 바꾸지 않는다.
- **상단 바 브랜드**: `자바 <em>스레드 기초</em> 정리`. 진행 표시: runnable 1 · extends 2 · name 3 · state 4.
- **용어**: 스레드, 메인 스레드, 람다식, 함수형 인터페이스, 부모 클래스·자식 클래스, 오버라이딩(GLOSSARY 기존). 새 용어 **스레드 이름**, **스레드 상태**를 GLOSSARY에 등록한다.
- **읽는 법**: 스레드 영·스레드 일(`Thread-0`·`Thread-1`, 22편과 같게), 러너블, 런, 익스텐즈 스레드, 오버라이드, 겟 네임, 겟 스테이트, 뉴, 터미네이티드, 일리걸 스레드 스테이트 익셉션.
- **예제 코드** (33자 이하, `J.MAIN_THROWS = "InterruptedException"`)
  - runnable: `Runnable task = () ->` / `System.out.println("민수 85");` / `Thread t = new Thread(task);` / `t.start();` / `t.join();` → `jcode` 기대 `민수 85`
  - extends: `top=` `class Worker extends Thread {` / `@Override` / `public void run() {` / `System.out.println("서준 92");` / `}` / `}`, main `Worker w = new Worker();` / `w.start();` / `w.join();` → `jcode` 기대 `서준 92`
  - name: `Runnable task = () -> {};` / `Thread t1 = new Thread(task);` / `Thread t2 =` / `new Thread(task, "민수");` / `System.out.println(t1.getName());` / `System.out.println(t2.getName());` → `jcode` 기대 `Thread-0\n민수\n`
  - state: `Thread t = new Thread(task);`(task는 보이지 않게) / `System.out.println(t.getState());` / `t.start();` / `t.join();` / `System.out.println(t.getState());` / `t.start();` → `jrt` 출력 `NEW\nTERMINATED\n` 뒤 `IllegalThreadStateException`
- **사실 표현의 정확성**
  - "람다식은 `Runnable`의 `run()`을 구현한 객체를 짧게 쓴 것"(19편 함수형 인터페이스 설명과 같게) — 나레이션·메모 모두에 넣는다
  - "보통은 `Runnable`을 넘긴다"는 권장이지 규칙이 아님("기본적으로", "보통")
  - 자동 이름은 `"Thread-" + 번호`(API는 형식만 보장, OpenJDK에서는 0부터). `new Thread` 기준이며 가상 스레드는 기본 이름이 없다. 번호 규칙 세부는 말하지 않는다. 읽기는 22편과 같게 "스레드 영, 스레드 일"(독립 검토 반영)
  - 한 번 시작한 스레드는 다시 `start()`할 수 없다(끝났어도). `start()`는 두 번 이상 부르면 예외
  - 상태는 `Thread.State` 여섯 가지(NEW, RUNNABLE, BLOCKED, WAITING, TIMED_WAITING, TERMINATED). 화면 메모는 "그 사이" 네 가지를 이름만
- **썸네일**: "JAVA 입문 · 29편" → 큰 "스레드 <em>기초</em> 보충" → "람다의 정체부터 상태까지" → 칩 `Runnable · Thread-0 · getState`.

## Testing Decisions

- 빌드가 예제 출력·실행 오류를 대조하고 다르면 멈춘다.
- `tools/verify-video.sh java-thread-basics-shorts`: check 오류 0건, 자막 공백 0초, snapshot(가장 빽빽한 state·extends), 렌더링 1080×1920·오디오.
- 독립 사실 검토: 새 에이전트가 Java SE API(`Runnable`, `Thread` 생성자·`getName`·`start`·`getState`, `Thread.State`, `IllegalThreadStateException`), JLS 9.8(함수형 인터페이스)·15.27(람다식), Oracle Tutorials(Defining and Starting a Thread)를 근거로 스펙·티켓·구현을 검토한다.

## Out of Scope

- 우선순위(`setPriority`) — 운영체제가 힌트로만 써서 실행 순서를 보장하지 않음. 실행 예제로 보여 줄 수 있는 결과가 없어 뺌
- 상태가 RUNNABLE·BLOCKED·WAITING으로 바뀌는 순간을 실행으로 보여 주기 — 타이밍에 따라 달라 고정 결과로 검증하기 어려움(메모로 이름만)
- `setName()`, `Thread.currentThread()`(22편에서 다룸), `ThreadGroup`
- `Thread.ofPlatform().name(…)` 빌더, 가상 스레드(24편 비교)
- `Callable`과의 차이(24편에서 다룸)

## Further Notes

- 유튜브 제목(안): "자바 입문 29편: 스레드 기초 보충 | Runnable · extends Thread · 스레드 이름 · getState #shorts".
- 커밋·푸시는 사용자가 요청할 때만 한다.
