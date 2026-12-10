# 완료 보고: CS JWT

2026-12-10 · 영상 `output/cs-jwt-shorts.mp4` (1080×1920, 오디오 있음, 2:38) · 썸네일 `output/cs-jwt-shorts-thumb.png`

- 구현: 프로젝트 규칙(AGENTS.md)대로 워크트리 · 병렬 에이전트 없이 메인 폴더에서 티켓 01 → 04 순서로 진행. 커밋하지 않음
- 장면 12개: hook · parts · decode · helpers · sign · verify · forge · exp · session · trap · store · outro. 스펙의 9장면에서 가독성 때문에 sign · verify · trap을 둘로 나눴다(코드가 한 화면에 21줄 · 17줄이라 글자가 너무 작았음)
- 예제: Node 내장 crypto만 사용. 실행 7개가 빌드에서 대조됨(통과 / 서명 불일치 / 만료 / 알고리즘 거부, 헤더 · 서명 문자열)
- 검증: hyperframes check 오류 0건, 대사 중 자막 공백 0초, 장면 시트 · 휴대폰 폭 시트 확인, ffprobe 통과
- 사실 확인: research.md(RFC 7519 · 7515 · 7518 · 8725, OWASP, Node 문서). 반영 내용은 review.md
- 내용 검토: 별도 검토 에이전트 실행이 자동 모드에서 막혀(훅이 입력을 바꿈) 구현자가 research.md 대조로 대신했다. 독립 검토는 아니다
- 업로드 문구: youtube.md
- 남은 일: 업로드 후 README "영상 목록"에 행 추가, 커밋(용어집 분리 변경과 함께)
- 2차 검토(최신 공식 자료): RS256 예시 삭제, 비밀키 하드코딩 금지 메모·나레이션 추가 후 재렌더링(review.md "2차 검토")
