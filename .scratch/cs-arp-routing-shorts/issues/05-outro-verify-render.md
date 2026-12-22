# 05: 정리 · 검증 · 렌더링 · 업로드 문구

**What to build:** outro(목록 전체를 먼저 보여 주고 나레이션에 맞춰 줄 강조 + 👍 구독 · 좋아요), `thumbnail.html`, `tools/verify-video.sh cs-arp-routing-shorts` 통과, snapshot 시트 확인(table · probe_table · hop), `output/cs-arp-routing-shorts.mp4` 렌더링 + `ffprobe`, `youtube.md`, `review.md`, `report.md`.

**Blocked by:** 02, 03, 04

**Status:** resolved

- [x] `hyperframes check` 오류 0, 자막 공백 0초, 390px 가독성
- [x] 1080×1920, 오디오 트랙 있음, 3분 이하
- [x] 나레이션 문장이 화면과 같은지(주소 · 표 · 실행 결과 · 완화 표현) 직접 확인해 review.md에 적는다
- [x] 영상 폴더와 `.scratch/cs-arp-routing-shorts/`를 검색해 문서용이 아닌 IP · MAC 주소가 없는지 확인한다(`0.0.0.0/0`과 문서 절 번호는 제외)
- [x] 업로드 문구는 `docs/youtube-upload.md` 형식(제목 끝 `#shorts`, 꺾쇠 없음)
- [x] 커밋 · 푸시 · 업로드는 하지 않는다(사용자가 요청할 때만)

## Comments

- 2026-12-22: 검토에서 고친 것은 review.md. 커밋 · 푸시 · 업로드는 하지 않았다.
