# 05: 정리 + 검증 + 렌더링 + 업로드 문구 + 내용 검토

**What to build:** 정리 장면과 영상 완성까지.

- outro: 목록 전체를 먼저 보여 주고, 나레이션이 항목을 말하는 순간 그 줄을 강조한 뒤 "👍 구독 · 좋아요"를 보여 준다. 목록 초안은 스펙의 Further Notes를 따른다
- 내용 검토: 별도 에이전트가 1차 출처(GoF HTML판 Strategy의 Intent·Applicability·Consequences, InformIT 출판 정보, MDN `Array.prototype.sort`)와 대조해 `.scratch/cs-strategy-shorts/review.md`를 쓰고, 지적 사항을 반영한다
- 업로드 문구: `.scratch/cs-strategy-shorts/youtube.md`
- 작업 보고서: `.scratch/cs-strategy-shorts/report.md`

**Blocked by:** 03, 04

**Status:** resolved

- [x] outro의 줄 강조가 나레이션 단어 시점(`word_time`)에 맞는다
- [x] `tools/verify-video.sh cs-strategy-shorts` 통과: HyperFrames check 오류 0건, 겹침·넘침 없음(`line_unread` 경고는 허용), 대사 중 자막 없는 시간 0초
- [x] snapshot 시트를 직접 열어 모든 장면을 확인했고, problem·strategy를 390px 폭으로 확인했다
- [x] `output/cs-strategy-shorts.mp4` 렌더링, `ffprobe`로 1080×1920·오디오 트랙 확인. 길이 3분 이하
- [x] 썸네일 `output/cs-strategy-shorts-thumb.png`
- [x] `review.md`를 쓰고 지적 사항을 반영했다(반영 후 음성 재생성·재렌더링)
- [x] 유튜브 제목·설명을 `docs/youtube-upload.md` "CS 시리즈" 형식으로 작성했다(꺾쇠 금지, 편 번호 없음). 제목 초안: `CS: 전략 패턴 | 자바스크립트 · 팩토리 패턴과 다른 점 #shorts`
- [x] 업로드 후 README "영상 목록"에 행 추가(사용자가 URL을 알려 준 뒤 — ready-for-human)

## Comments

- 2026-12-02 영상 2:40, check 오류 0건, 자막 공백 0초, 1080×1920·오디오 확인. 썸네일 output/cs-strategy-shorts-thumb.png. review.md 4건 + 코드 리뷰(strategy 결과 색) 반영 후 재렌더링.
- 남은 일: 사용자가 업로드한 뒤 URL을 받아 README 행 추가.
- 2026-12-02 최신 공식 문서 대조 2차 검토(review-2.md) 7건 반영 후 재렌더링. 2:44, check 오류 0건, 자막 공백 0초.
- 2026-12-02 업로드: https://www.youtube.com/watch?v=Hc9ajLuu2wY · README 행 추가.
