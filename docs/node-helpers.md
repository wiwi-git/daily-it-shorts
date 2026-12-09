# Node.js 영상 헬퍼 (`tools/nodeshorts.py`)

자바스크립트 예제를 쓰는 영상(CS 시리즈 등)의 공용 빌드 모듈. 화면 요소(장면 틀·코드 블록·33자 제한·결과 상자·자막·빌드)는
[javashorts](java-helpers.md)의 것을 그대로 다시 내보내고, 이 모듈은 **자바스크립트를 `node`로 실행해 출력을 대조하는 일**만 더한다.
디자인을 두 벌로 만들지 않기 위해서다.

```python
import nodeshorts as N
N.load(speed=1.2)          # vo.json → 타이밍 + assets/narration.mp3
from nodeshorts import *   # javashorts 헬퍼(head, code, term, jce …) + 아래 헬퍼
scenes = {...}; PROG = {...}
N.build(scenes, PROG, BRAND, CSS, outro=(EXEC, EXEC_SAID, EXEC_END))
```

| 헬퍼 | 하는 일 |
|---|---|
| `jsrun(sid, lines, expect, mark=, pre=, hidden=, sm=)` | `pre`+`lines`+`hidden`을 `main.js`(일반 스크립트)로 저장해 `node`로 실행. 출력이 `expect`와 정확히 같아야 함. 화면엔 `lines`만 |
| `jsfiles(sid, files, expect, entry="main.js", show=, mark=, sm=True)` | `{파일 이름: 줄 목록}`을 ES 모듈(`package.json`의 `"type": "module"`)로 저장해 `node entry` 실행·대조. 파일마다 이름 라벨 + 코드 블록. `mark`는 `{파일 이름: 줄 번호들}` |
| `webrun(sid, files, expect, path="/", show=, mark=, pre=, hidden=, extra=, sm=True, wait=800)` | 브라우저 예제. `files`에 `server.js`(node:http, `.listen(3000)`은 빈 포트로 바뀜)와 `index.html` 등을 넣으면 서버를 띄우고 헤드리스 Chrome(`tools/chrome-console.mjs`, DevTools 프로토콜)으로 `http://localhost:<포트><path>`를 연다. load 뒤 `wait`ms까지 페이지가 찍은 콘솔 출력이 `expect`와 같아야 함. `pre`/`hidden`은 실행만 하고 그리지 않는 앞뒤 줄, `extra`는 그리지 않는 파일 전체(바로 앞 장면에 전체가 나온 코드만). `Content-Type` 없이 보내므로 페이지는 `<!doctype html>` + `<meta charset="utf-8">`로 시작한다 |
| `jsshow(sid, lines, mark=, sm=, fname=)` | 실행 없이 그리기만(33자·하이라이트 적용). `examples.txt`에 "실행하지 않음" |
| `NODE` | 확인한 Node.js 버전 문자열 (`v24.11.1`) |
| `CHROME_VER` | 확인한 Chrome 버전 문자열 (`Google Chrome 157…`), `webrun`이 쓴다 |
| `N.build(...)` | `javashorts.build()` + 파일 라벨 CSS + node용 `examples.txt` 머리말 |

- 빌드가 멈추는 경우: 출력이 다름, 예외·0이 아닌 종료 코드, `TIMEOUT`(10초) 초과, 코드 줄 33자 초과(실행 전에 검사)
- `setTimeout`·`await` 같은 비동기 예제도 `node`가 끝날 때까지 기다리므로 전체 출력으로 대조된다
- `term()`은 마지막으로 실행한 예제의 실제 출력을 그린다
- 자바스크립트 하이라이트 키워드에 `static`을 더한다. 이 모듈을 쓰는 영상에만 적용되므로 javashorts를 직접 쓰는 영상(Next.js 클로저)의 색은 바뀌지 않는다
- 자바 비교 카드는 javashorts의 `jcode`·`jce`를 그대로 쓴다
- `load()`는 반드시 `N.load()`로 부른다(다시 내보낸 `S`·`vo` 등의 타이밍 값을 갱신한다)
