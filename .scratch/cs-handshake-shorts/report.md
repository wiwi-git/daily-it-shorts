# 완료 보고: CS TCP 핸드셰이크

2026-12-19 · 영상 `output/cs-handshake-shorts.mp4` (1080×1920, 오디오 있음, 2:34) · 썸네일 `output/cs-handshake-shorts-thumb.png`

- 구현: 프로젝트 규칙(AGENTS.md)대로 워크트리 없이 메인 폴더에서 티켓 01 → 04 순서로 진행. 커밋하지 않음
- 장면 11개: hook · flags · open · why3 · close · why4 · timewait · reason · probe · probe_run · outro (스펙 그대로)
- 실행 예제 하나: `close.mjs`(Node v24.11.1 `net`). 빌드가 3000번 연결이 비어 있을 때까지 기다린 뒤 실행하고, `netstat`이 상대 `127.0.0.1.3000` · `TIME_WAIT` 한 줄을 내는지 대조
- 나머지는 그림(시퀀스 다이어그램 · 상자 · 막대). 화면 숫자(RFC 번호 · seq · ack · 포트 · MSL)는 빌드 상수에서 그리고 대본 숫자 단어와 대조. 애니메이션은 나레이션 단어 시점(`word_time`)에 맞춰 이 편의 `build.py`가 `index.html`에 덧붙임(공용 헬퍼는 고치지 않음)
- 근거: 책이 아니라 최신 공식 자료(RFC 9293) — research.md
- 용어집: `docs/glossary/network.md`에 핸드셰이크 · 3-웨이 · 4-웨이(흔히 부르는 이름) · 제어 플래그 · SYN · FIN · 초기 시퀀스 번호 · 연결 상태 · MSL · TIME-WAIT 추가, 확인 응답 항목의 "에이씨케이" 규칙을 플래그 이름일 때 허용하도록 고침
- 검증: hyperframes check 오류 0건, 대사 중 자막 공백 0초, 장면 시트 · 휴대폰 폭 시트 · 장면 끝 프레임 확인, ffprobe 1080×1920 · 오디오 · 2:34
- 화면 검토와 수정 내역: review.md(구현자 검토, 독립 검토 아님). 업로드 문구: youtube.md
- 남은 일: 업로드 후 README "영상 목록"에 행 추가, 커밋
