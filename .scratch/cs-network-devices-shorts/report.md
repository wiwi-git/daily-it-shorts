# 완료 보고: CS 네트워크 장비

2026-12-21 · 영상 `output/cs-network-devices-shorts.mp4` (1080×1920, 오디오 있음, 2:55) · 썸네일 `output/cs-network-devices-shorts-thumb.png`

- 구현: AGENTS.md대로 워크트리 없이 메인 폴더에서 티켓 01 → 05 순서. 커밋하지 않음
- 구현 전 최신 자료 재검토(research.md "최신 자료 재검토"): NIC는 "기본 맥 주소"로 완화(IEEE 802.11bh · RFC 9797 무작위 MAC), 리피터 · 허브는 IEEE 802.3이 새 설치에 권장하지 않는다는 메모를 화면에만 추가. X.200 · RFC 1812 · 802.1Q-2022 · 802.11-2024는 현행. L7/L4/L3 스위치 · 로드밸런서 · 헬스 체크는 여전히 표준 정의 없음 → "흔히 부르는 이름"
- 장면 13개: hook · osi · range · l7 · l4 · health · probe_servers · probe_check · probe_run · l3 · l2 · l1 · outro (스펙 그대로)
- 실행 예제 하나: `lb.mjs`(Node v24.11.1, 3001 · 3002번 서버 + healthCheck + 라운드 로빈). 빌드가 포트가 비었는지 확인하고 실행해 `A B A A`를 대조. 기대값을 바꾸면 멈추는 것 확인
- 화면 숫자(X.200 · RFC 1812 · 3001 · 3002)는 빌드 상수에서 그리고 대본 숫자 단어와 대조. 대본을 바꾸면 멈추는 것 확인
- 용어집: `docs/glossary/network.md`에 OSI 참조 모델 · 처리 범위 · L2/L3/L4/L7 스위치 · 브리지 · MAC 주소 테이블 · 라우터 · 로드밸런서 · 헬스 체크 · 리피터 · 허브 · NIC · AP 추가
- 검증: hyperframes check 오류 0건, 대사 중 자막 공백 0초, 장면 시트 · 장면 끝 프레임 확인, ffprobe 1080×1920 · 오디오 · 2:55
- 화면 검토와 수정 내역: review.md(구현자 검토, 독립 검토 아님). 업로드 문구: youtube.md
- 남은 일: 업로드 후 README "영상 목록"에 행 추가, 커밋
