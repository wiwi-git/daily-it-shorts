# 완료 보고: CS TCP/IP 4계층

2026-12-18 · 영상 `output/cs-tcpip-layers-shorts.mp4` (1080×1920, 오디오 있음, 2:23) · 썸네일 `output/cs-tcpip-layers-shorts-thumb.png`

- 구현: 프로젝트 규칙(AGENTS.md)대로 메인 폴더에서 티켓 01 → 04 순서로 진행. 커밋하지 않음
- 장면 10개: hook · layers · app · transport · internet · link · encap · decap · pdu · outro (스펙 그대로)
- 앞 편과 다른 점: 실행 코드 장면 없이 그림으로만 설명(사용자 요청). 그림의 바이트 수(37 · 57 · 77 · 95)는 빌드가 계산하고 대본 숫자와 대조. encap · decap 애니메이션은 나레이션 단어 시점(`word_time`)에 맞춰 이 편의 `build.py`가 `index.html`에 덧붙임(공용 헬퍼는 고치지 않음)
- 근거: 책이 아니라 최신 공식 자료(RFC 1122 · 9293 · 791 · 768 · 894 · 9112 · 5737 · 7042). 그래서 OSI 대응 · ARP · "물리 = 비트"는 빼고, 데이터 단위 이름은 RFC 1122 용어. 이더넷 필드 크기만 IEEE 802.3 원문 미열람(research.md)
- 검증: hyperframes check 오류 0건, 대사 중 자막 공백 0초, 장면 시트 · 휴대폰 폭 시트 · 장면 끝 스냅샷 확인, ffprobe 1080×1920 · 오디오 · 2:23
- 화면 검토와 수정 내역: review.md(구현자 검토, 독립 검토 아님). 업로드 문구: youtube.md
- 남은 일: 업로드 후 README "영상 목록"에 행 추가, 커밋
