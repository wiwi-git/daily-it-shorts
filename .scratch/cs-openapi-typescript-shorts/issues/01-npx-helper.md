# 01: npx 실행·대조 헬퍼 + 회귀 확인

**What to build:** 공용 모듈 `nodeshorts`에 헬퍼 하나를 더한다. 이 헬퍼는 `{파일 이름: 내용}`을 임시 폴더에 쓰고, **정확한 버전을 지정한 npx 명령**을 차례로 실행한다(생성 → `tsc` → `node`). 그런 다음 결과(표준 출력·오류 출력 또는 생성된 파일)를 기대값과 정확히 대조하고, 다르면 빌드를 멈춘다. 저장소에는 `package.json`·`node_modules`를 두지 않는다. 사용법을 `docs/node-helpers.md`에 적는다. 이 헬퍼를 쓰는 영상은 티켓 02부터 만든다.

**Blocked by:** None (can start immediately)

**Status:** resolved

- [x] 도구 버전이 모듈 상수로 고정돼 있다(openapi-typescript `7.13.0`, typescript `5.9.3`). `@latest`나 `^` 범위를 쓰지 않는다
- [x] 명령 여러 개를 순서대로 이어서 실행할 수 있다(예: 생성 → `tsc` → 바뀐 스키마로 다시 생성 → `tsc`)
- [x] 실패가 기대 결과인 명령(`tsc` 종료 코드 2)을 대조할 수 있고, 기대하지 않은 실패나 종료 코드가 다르면 빌드가 멈춘다
- [x] 생성된 파일 내용을 대조할 수 있다. 화면에는 대조한 출력 중 필요한 부분만 그릴 수 있다
- [x] npx 첫 실행(패키지 내려받기)을 고려해 기존 `TIMEOUT`과 별도의 제한 시간이 있다
- [x] `examples.txt` 머리말에 openapi-typescript · typescript 버전이 남는다
- [x] 스펙의 기대 결과(generate · use · effect · caution)를 작은 임시 예제로 재현해, 기대값을 일부러 틀리게 바꾸면 빌드가 멈추는 것을 확인했다
- [x] 회귀: `cs-jwt-shorts`를 다시 빌드해도 `examples.txt`가 바뀌지 않는다
- [x] `docs/node-helpers.md` 헬퍼 표에 새 헬퍼가 있다

## Comments

**2026-12-15** — `tools/nodeshorts.py`에 `npxrun(sid, files, steps)`을 더했다. 단계는 `run(cmd, out=None, exit=0, err=None, files=None)`·`write(files)`, 명령 줄은 `openapi_ts(*args)`·`tsc(*args)`(상수 `OPENAPI_TS = "7.13.0"`, `TYPESCRIPT = "5.9.3"`), 제한 시간은 npx 명령만 `NPX_TIMEOUT = 300`초. 그리지 않고 `NpxResult(.outs, .files)`를 돌려주므로 장면이 필요한 부분만 잘라 그린다. `term()`은 마지막 `run`의 출력을 그린다. `examples.txt`에는 대조한 출력만 남긴다(openapi-typescript의 `[14ms]` 시간 표시가 빌드마다 바뀌어서). npx 예제가 있으면 머리말에 두 버전이 붙는다. `docs/node-helpers.md` 표와 주의 사항을 고쳤다.
검증: 세션 임시 폴더의 일회용 예제로 generate(User `{ id: number; name: string; email?: string; }`, 응답이 `components["schemas"]["User"]`) · use(`tsc` 0, `node use.ts` → `Minji`) · effect(`displayName`으로 다시 생성 → `tsc` 종료 코드 2, TS2353·TS2339 두 줄이 스펙과 똑같음) · caution(`node main.ts` → `undefined`)을 재현했다. tsc 오류 문자열, 종료 코드, node 출력, 생성 파일을 일부러 틀리게 바꾸거나 기대하지 않은 tsc 실패를 넣으면 6가지 모두 빌드가 멈췄다. 회귀: `cs-jwt-shorts`를 다시 빌드해도 `examples.txt`·`index.html` 둘 다 바뀌지 않았다.
