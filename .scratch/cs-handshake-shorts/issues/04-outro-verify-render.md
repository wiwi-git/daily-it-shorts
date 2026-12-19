# 04: 정리 · 검증 · 렌더링 · 업로드 문구

**What to build:** outro(목록 전체를 먼저 보여 주고 나레이션에 맞춰 줄 강조 + 👍 구독 · 좋아요), `thumbnail.html`, `tools/verify-video.sh cs-handshake-shorts` 통과, snapshot 시트 확인(open · close · probe), `output/cs-handshake-shorts.mp4` 렌더링 + `ffprobe`, `youtube.md`, `review.md`, `report.md`.

**Blocked by:** 02, 03

**Status:** resolved

- [x] `hyperframes check` 오류 0, 자막 공백 0초, 390px 가독성
- [x] 1080×1920, 오디오 트랙 있음, 3분 이하
- [x] 나레이션 문장이 화면과 같은지(플래그 뜻, 화살표 순서, 상태 이름, TIME-WAIT 이유 두 가지) 직접 확인해 review.md에 적는다
- [x] 업로드 문구는 `docs/youtube-upload.md` 형식(제목 끝 `#shorts`, 꺾쇠 없음)
