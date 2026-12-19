# 완료 보고: CS TCP와 UDP

2026-12-19 · 영상 `output/cs-tcp-udp-shorts.mp4` (1080×1920, 오디오 있음, 2:31) · 썸네일 `output/cs-tcp-udp-shorts-thumb.png`

- 구현: 프로젝트 규칙(AGENTS.md)대로 워크트리 없이 메인 폴더에서 티켓 01 → 04 순서로 진행. 커밋하지 않음
- 장면 12개: hook · connect · probe · probe_run · order · retransmit · flow · header · usage · more · compare · outro (스펙 그대로. probe는 코드와 결과를 두 장면으로 나눈 채 둠)
- 실행 예제 하나: 닫힌 포트 실험(Node v24.11.1 `net` · `dgram`). 빌드가 9999번 포트가 비어 있는지 확인한 뒤 실행해 `UDP: 보냄` / `TCP: ECONNREFUSED`와 대조
- 나머지는 그림. 화면 숫자(RFC 번호 · 포트 · ACK · 헤더 크기)는 빌드 상수에서 그리고 대본 숫자 단어와 대조. 애니메이션은 나레이션 단어 시점(`word_time`)에 맞춰 이 편의 `build.py`가 `index.html`에 덧붙임(공용 헬퍼는 고치지 않음)
- 근거: 책이 아니라 최신 공식 자료(RFC 9293 · 768 · 7766 · 5737) — research.md
- 검증: hyperframes check 오류 0건, 대사 중 자막 공백 0초, 장면 시트 · 휴대폰 폭 시트 · 장면 끝 스냅샷 확인, ffprobe 1080×1920 · 오디오 · 2:31
- 화면 검토와 수정 내역: review.md(구현자 검토, 독립 검토 아님). 업로드 문구: youtube.md
- 남은 일: 업로드 후 README "영상 목록"에 행 추가, 커밋
