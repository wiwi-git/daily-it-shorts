# 06: 정리 장면 + 전체 검증 + 렌더링 + 업로드 문구

**What to build:** 정리 목록 5줄을 먼저 모두 보여 주고 나레이션에 맞춰 강조한다. 마지막은 "👍 구독 · 좋아요". 전체 검증·렌더링 후 업로드용 제목·설명을 `.scratch/java-deadlock-shorts/youtube.md`에 남긴다.

**Blocked by:** 02, 03, 04, 05

**Status:** resolved

- [x] 정리 5줄이 처음부터 보이고, 나레이션이 항목을 말할 때 그 줄이 강조된다
- [x] HyperFrames check 오류 0건(`line_unread`만 허용), 자막 공백 0초
- [x] 모든 장면 snapshot을 직접 확인
- [x] `output/java-deadlock-shorts.mp4`가 1080×1920, 오디오 있음, 2분 30초 이하
- [x] 유튜브 제목·설명이 `docs/youtube-upload.md` 형식(꺾쇠 금지, 끝 `#shorts`)

## Comments

- `tools/verify-video.sh java-deadlock-shorts` 전체 통과: check 오류 0건, 자막 공백 0초, `output/java-deadlock-shorts.mp4` 1080×1920 · 오디오 있음 · 2:07(검토 반영 후 재렌더링).
- 유튜브 초안 [../youtube.md](../youtube.md). 독립 사실 검토(공식 문서) 오류 0건, 반영 내용은 스펙 Further Notes.
