# 03: 직접 확인(probe · probe_run)

**What to build:** probe: 스펙의 `close.mjs` 코드(12줄, 33자 이하, 숨긴 코드 없음). probe_run: 빌드가 실행 전 `netstat -an -p tcp | grep 127.0.0.1.3000`이 비어 있는지 확인하고, `node close.mjs` 뒤 같은 명령을 실제로 실행해 줄이 하나 · 상대 `127.0.0.1.3000` · `TIME_WAIT`인지 대조한다. 터미널 박스에 실제 줄을 그대로 보여 주고 `TIME_WAIT` · 상대 주소 강조, "먼저 끊은 클라이언트 쪽" 라벨, 윈도우 명령 메모. 결과는 `examples.txt`에 기록.

**Blocked by:** 01

**Status:** resolved

- [x] 실행 전 3000번 연결이 남아 있거나 결과가 기대와 다르면 빌드가 이유를 말하고 멈춘다
- [x] 로컬 포트(실행마다 바뀜)는 대조하지 않는다
