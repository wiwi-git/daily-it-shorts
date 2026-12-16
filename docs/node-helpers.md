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
| `npxrun(sid, files, steps)` | npx로만 실행하는 도구(openapi-typescript·`tsc`) 예제. `files`(`{파일 이름: 문자열 또는 줄 목록}`)를 임시 폴더에 쓰고 `steps`를 차례로 실행한다. `npx_step(cmd, out=None, exit=0, err=None, files=None)`: 종료 코드가 `exit`와 같아야 하고, `out`·`err`(표준 출력·오류 출력)와 `files`(`{이름: 내용}`, 실행 뒤 폴더에 있어야 할 생성 파일)는 준 것만 정확히 대조한다(`None`은 대조 안 함). `npx_write(files)`: 명령 사이에 파일을 바꾼다(바뀐 스키마로 다시 생성). 단계 함수 이름에 `npx_`를 붙인 이유: `from nodeshorts import *`가 다시 내보내는 javashorts의 `run(src, fname)`을 가리지 않기 위해서다. 생성 파일 대조가 다르면 처음 다른 줄 번호와 두 줄을 보여 주고 멈춘다. 그리지 않고 `NpxResult`를 돌려준다: `.outs`(각 `npx_step`의 표준 출력)·`.files`(끝난 뒤 폴더의 모든 파일, 생성 파일 포함) — 장면에서 필요한 부분만 잘라 그린다. `code()`·`term(out=)`을 써도 되고, 장면이 직접 만든 마크업으로 그려도 된다(예: `cs-openapi-typescript-shorts`의 `cmd_box`가 명령·출력 줄을 터미널 모양으로 그림). 어느 쪽이든 그리는 값은 `NpxResult`에서 잘라 쓴다 |
| `jsshow(sid, lines, mark=, sm=, fname=)` | 실행 없이 그리기만(33자·하이라이트 적용). `examples.txt`에 "실행하지 않음" |
| `openapi_ts(*args)` · `tsc(*args)` | 고정 버전 npx 명령 줄. 예: `openapi_ts("openapi.json", "-o", "schema.d.ts")`, `tsc("-p", ".")`. `node`는 `["node", "use.ts"]`처럼 그대로 쓴다(Node 24는 `.ts`의 타입을 지우고 실행) |
| `typed(cmd)` | 빌드가 실행하는 명령 줄을 **시청자가 그대로 칠 수 있는** 단어 목록으로 바꾼다(화면에 그릴 때). `-y`를 빼고, openapi-typescript는 `npx openapi-typescript@7.13.0 …`로 줄인다(npx가 peer인 typescript를 최신 `^5.x`로 직접 설치 — 2026-12-15 기준 5.9.3, 같은 파일을 만드는 것을 직접 확인. 빌드는 새 5.x가 나와도 결과가 바뀌지 않게 `-p typescript@5.9.3`을 유지). `tsc`는 `npx -p typescript@5.9.3 tsc` 그대로: typescript가 없는 폴더에서 맨 `npx tsc`는 이름만 같은 `tsc` 패키지(폐기된 TypeScript 2.0)를 받는다. 화면 명령을 손으로 적지 않고 이 함수로 만들면 화면과 실행이 어긋나지 않는다 |
| `OPENAPI_TS` · `TYPESCRIPT` | npx로 받는 도구 버전(`7.13.0` · `5.9.3`). `@latest`·`^` 범위는 쓰지 않는다. TypeScript를 5로 고정하는 이유는 openapi-typescript의 `peerDependencies`가 `typescript: ^5.x`이기 때문 |
| `NODE` | 확인한 Node.js 버전 문자열 (`v24.11.1`) |
| `CHROME_VER` | 확인한 Chrome 버전 문자열 (`Google Chrome 157…`), `webrun`이 쓴다 |
| `N.build(...)` | `javashorts.build()` + 파일 라벨 CSS + node용 `examples.txt` 머리말 |

- 빌드가 멈추는 경우: 출력이 다름, 예외·0이 아닌 종료 코드, `TIMEOUT`(10초) 초과, 코드 줄 33자 초과(실행 전에 검사)
- `npxrun`이 멈추는 경우: 종료 코드가 `exit`와 다름(기대하지 않은 실패도, 기대한 실패가 안 나는 것도), 대조한 출력·생성 파일이 다름, 제한 시간 초과. npx 명령은 첫 실행 때 패키지를 내려받으므로 `NPX_TIMEOUT`(300초), 그 밖의 명령(`node`)은 `TIMEOUT`
- `npxrun`은 저장소에 `package.json`·`node_modules`를 만들지 않는다(npx 캐시와 빌드 임시 폴더만 쓴다). 한계: openapi-typescript의 하위 의존성은 npx로도 `^` 범위로 받는다
- `npxrun`의 `examples.txt` 기록에는 파일·명령·종료 코드와 **대조한 출력만** 남는다. 대조하지 않는 출력(openapi-typescript의 `[14ms]` 같은 시간 표시)을 남기면 빌드할 때마다 바뀌기 때문이다. 이 헬퍼를 쓰면 머리말에 openapi-typescript·typescript 버전이 붙는다
- `setTimeout`·`await` 같은 비동기 예제도 `node`가 끝날 때까지 기다리므로 전체 출력으로 대조된다
- `term()`은 마지막으로 실행한 예제의 실제 출력을 그린다
- 자바스크립트 하이라이트 키워드에 `static`을 더한다. 이 모듈을 쓰는 영상에만 적용되므로 javashorts를 직접 쓰는 영상(Next.js 클로저)의 색은 바뀌지 않는다
- 자바 비교 카드는 javashorts의 `jcode`·`jce`를 그대로 쓴다
- `load()`는 반드시 `N.load()`로 부른다(다시 내보낸 `S`·`vo` 등의 타이밍 값을 갱신한다)
