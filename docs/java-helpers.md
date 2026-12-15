# 자바 영상 빌드 헬퍼 (`tools/javashorts.py`)

자바 입문 영상의 `build.py`는 장면만 담고, 타이밍·나레이션 합치기·예제 실행·자막·`index.html` 출력은 공용 모듈 `tools/javashorts.py`가 한다. 새 영상은 가장 최근 자바 영상의 `build.py`를 복사해 장면만 바꾼다. 헬퍼를 고치면 모든 영상에 반영되므로, 고친 뒤 기존 영상 두 편 이상을 다시 빌드해 `index.html`·`examples.txt`가 그대로인지(`git diff`) 확인한다.

## build.py 골격

```python
import javashorts as J
J.load(speed=1.2)          # vo.json → 장면 시작 시각 + assets/narration.mp3
from javashorts import *
J.FILE = "scores.txt"      # 필요할 때만: 예제가 남기는 파일 (fterm·file= 대조)
J.IMPORTS = ["import java.util.*;", ""]
J.MAIN_THROWS = "IOException"
scenes = {"hook": ..., ...}; PROG = {"write": 1, ...}   # PROG: 장면 id → 진행 칸(1~5)
J.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))
```

`J.CLASSPATH = "spring"`: 예제를 `tools/lib/spring/`의 jar(Spring Security 7.2.0 + Spring Framework 7.1.0, 부트 제외)와 함께 컴파일·실행한다. jar는 `tools/fetch-spring-jars.sh`로 받으며(버전 고정, Maven Central `.sha1` 확인) git에 올리지 않는다. jar가 없으면 빌드가 그 스크립트를 실행하라며 멈춘다. 이 설정을 켜면 스프링 부트 빌드처럼 `-parameters`로 컴파일한다(SpEL `#파라미터` 이름에 필요). 기본값 `None`이면 JDK만 쓴다(기존 영상 그대로).

장면 도중 설정을 바꿀 때는 `J.MAIN_THROWS = ""`처럼 모듈을 거친다(`*`로 가져온 이름을 바꾸면 반영되지 않는다).

## 예제 실행·대조

화면의 자바 코드는 모두 컴파일·실행되고, 결과가 대본과 다르면 빌드가 멈춘다. 결과 상자는 실제 결과로 그린다. 모든 예제는 `examples.txt`에 남는다.

| 헬퍼 | 대조하는 것 |
|---|---|
| `jcode(sid, lines, expect, mark=, pre=, hidden=, file=)` | 출력이 `expect`와 같음. `pre`·`hidden`은 보이지 않게 앞뒤로 실행 |
| `jshow(sid, lines)` | 줄 끝 `// 결과` 주석이 그 줄의 출력과 같음 |
| `jrt(sid, lines, runtime, before=)` | 실행 중 예외 문구에 `runtime`이 들어 있음 |
| `jce(sid, lines, error, detail=)` | 컴파일 오류 문구에 `error`가 들어 있음 |
| `jok(sid, lines)` | 컴파일·실행만 되면 됨 (그리지 않음) |
| `jmulti(sid, lines, shown_out, each=, all_=, runs=20, label=, note=)` | 실행할 때마다 다른 출력(스레드). 한 번 컴파일해 `runs`번 실행하고, 매 출력이 `each(out)`, 전체 목록이 `all_(outs)`를 만족해야 함. 화면 상자는 고정 예시 `shown_out`(그 자체도 `each` 통과 필수) |
| `jhang(sid, lines, secs=3, each=)` | "끝나지 않는다"는 주장(멈추지 않는 스레드). 한 번 컴파일해 `secs`초 실행하고, 그때도 돌고 있으면 강제로 끝내고 통과. 그동안의 전체 출력이 `each(out)`도 만족해야 함(예: 멈춤 요청 뒤에도 계속 일했는지 — 다른 이유로 멈춰 있는 프로그램을 걸러냄). 그 안에 끝나거나 오류가 나면 빌드 중단. 결과 상자는 없음(`examples.txt`에 "끝나지 않음"과 그 사이 출력 처음 몇 줄). 반환값을 쓰지 않으면 그리지 않고 검증만. `LAST`를 바꾸지 않으므로 뒤의 `term()`은 그 앞 예제를 그린다 |
| `jmulti(..., err=)` | `err(stderr)`: 매 실행의 표준 오류도 검사(종료 코드는 0이어야 함). 스레드의 잡지 않은 예외처럼 "오류 메시지가 나오지만 프로그램은 정상 종료"를 검증. 첫 실행의 stderr는 `LAST["err"]`와 `examples.txt`(`[stderr]` 줄)에 남음. 기본값(None)이면 지금처럼 종료 코드 0인 실행의 stderr는 보지 않음 |
| `eterm(lines, label=)` | 마지막 `jmulti(err=)`의 stderr 첫 줄을 빨간 상자로 그림. `lines`는 화면 줄바꿈이고, 줄마다 그대로 또는 공백 하나로 이어 붙이면 실제 첫 줄과 정확히 같아야 함. 바로 앞 `jmulti`가 `err=`를 쓰지 않았으면 빌드 중단 |
| `jscode(sid, lines, expect, mark=, pre=, hidden=)` | 자바스크립트: `main.js`로 저장해 `node`로 실행한 출력이 `expect`와 같음. 던진 오류도 빌드 중단 |
| `xshow(sid, lines, mark=, fname=)` | 실행하지 않음(React·Next.js 코드). 33자 제한·하이라이트만. `examples.txt`에 "실행하지 않음"으로 남음 |

- `jscode`·`xshow`는 자바스크립트 키워드 목록(`JSKW`)과 `=>`로 칠한다(`code(js=True)`). 자바 블록의 색은 바뀌지 않는다
- `jmulti`: 순서만 다른 출력은 `each=same_lines("민수 85", "서준 92", "main 끝")`. 다음 `term()`의 라벨은 `label`(기본 "실행 결과 예시")이 되고, 다른 헬퍼를 부르면 "실행 결과"로 돌아간다. `examples.txt`에는 고정 예시와 "실행할 때마다 다를 수 있음" 주석이 남는다(관찰한 출력은 남기지 않아 다시 빌드해도 같다)

- 코드는 `main` 안에서 실행된다. `top=`은 `class Main` 위(다른 클래스), `members=`는 `Main` 안(`static` 메소드). `show_top`·`show_members`로 화면에 그릴지 정한다
- `file=`: 실행 뒤 `J.FILE` 내용이 정확히 이 문자열이어야 한다. 예제마다 임시 폴더에서 실행되므로 앞 장면의 파일 상태는 `pre=`로 다시 만든다
- 결과 상자: `term()`(출력), `fterm()`(파일 내용), `rterm()`(실행 중 예외), `cterm()`(컴파일 오류)
- 예제 id에 `-`를 붙이면(`append-trap`) `examples.txt`에서 그 앞부분과 같은 장면 id 중 가장 긴 것의 섹션 이름을 쓴다(장면 id에도 `-`가 들어갈 수 있다: `run-trap-run` → `run-trap`)

## 화면 조각

- `head(step, title, desc)`: STEP 라벨 + 제목 + 설명(`<b>`는 주황)
- `code(lines, mark=(), sm=False)`: 코드 블록 42px(`sm`은 34px), 한 줄 33자 넘으면 빌드 중단, `mark`는 핵심 줄 주황 배경
- `lab(text)`, `table(cols, rows, label)`, `card(small, big, span, k)`
- 정리 장면: `outro=(EXEC, EXEC_SAID, EXEC_END)`를 넘기면 나레이션이 `EXEC_SAID[i]`로 시작하는 단어를 말하는 순간 `#ex{i}` 줄을 강조한다. 단어를 못 찾으면 빌드 중단
- `word_time(sid, token)`: 장면 안에서 `token`으로 시작하는 단어의 절대 시각
- 공통 CSS는 `BASE_CSS`, 영상별 CSS는 `build()`의 `css` 인자
