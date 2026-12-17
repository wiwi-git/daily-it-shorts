# 완료 보고: CS 네트워크 분류와 명령어

2026-12-17 · 영상 `output/cs-network-commands-shorts.mp4` (1080×1920, 오디오 있음, 2:05) · 썸네일 `output/cs-network-commands-shorts-thumb.png`

- 구현: 프로젝트 규칙(AGENTS.md)대로 메인 폴더에서 티켓 01 → 04 순서로 진행. 커밋하지 않음
- 장면 8개: hook · classify · ping · netstat · nslookup · traceroute · order · outro (스펙 그대로)
- 출력: ping · nslookup · traceroute는 2026-12-17 캡처(`captures/`, 공인 주소 ●●●)에서 줄을 골라 쓰고, 빌드가 줄과 숫자를 캡처와 대조. netstat은 빌드가 Node 서버 + `nc`로 실제 실행해 상태를 대조
- 검증: hyperframes check 오류 0건, 대사 중 자막 공백 0초, 장면 시트 · 휴대폰 폭 시트 확인, ffprobe 1080×1920 · 오디오 · 2:05
- 사실 확인: research.md(윈도우 `ping -n`은 Microsoft Learn `ping` 문서로 확인함). 화면 검토와 수정 내역: review.md(구현자 검토, 독립 검토 아님)
- 업로드 문구: youtube.md
- 남은 일: 업로드 후 README "영상 목록"에 행 추가, 커밋
- 다시 빌드할 때: 3000번 포트를 쓰는 프로그램이 있으면 netstat 장면에서 빌드가 멈춘다. 캡처를 다시 하면(`capture.py`) 대본 숫자도 다시 맞춰야 한다(빌드가 알려 줌)
