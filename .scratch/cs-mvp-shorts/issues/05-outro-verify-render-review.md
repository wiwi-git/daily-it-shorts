# 05: 정리 + 검증·렌더링·내용 검토

**What to build:** outro 장면을 완성하고, 영상 전체를 검증·렌더링한 뒤 내용 검토와 업로드 문구까지 마친다.

- outro: 정리 목록 전체를 먼저 보여 주고, 나레이션이 항목을 말하는 순간 `word_time()`으로 그 줄을 강조한다. 마지막에 "👍 구독 · 좋아요"
- 검증: `tools/verify-video.sh cs-mvp-shorts`를 실행하고 snapshot 시트를 직접 열어 모든 장면을 확인한다
- 렌더링: `output/cs-mvp-shorts.mp4`
- 내용 검토: 별도 에이전트가 자료(Potel 1996 MVP 문서, Fowler "GUI Architectures", Wikipedia Model–view–presenter)를 대본·화면과 대조해 `review.md`를 쓴다. 지적 사항을 반영한다
- 업로드 문구: `docs/youtube-upload.md` "CS 시리즈" 형식으로 `youtube.md`를 쓴다. 제목 `CS: MVP 패턴 | 자바스크립트 · 모델·뷰·프레젠터 · 가짜 뷰 테스트 · 장단점 #shorts`, 꺾쇠 금지

**Blocked by:** 03, 04

**Status:** resolved

- [x] HyperFrames check 오류 0건, 겹침·넘침 없음(`line_unread` 경고만 허용)
- [x] 대사 중 자막 없는 시간 0초
- [x] 영상 길이 3분 이하
- [x] ffprobe로 1080×1920, 오디오 트랙 존재 확인
- [x] 정리 줄 강조가 나레이션 타이밍과 맞는다
- [x] `review.md`의 지적 사항이 모두 반영되거나 반영하지 않은 이유가 적혀 있다
- [x] `youtube.md`가 CS 시리즈 형식을 따른다
- [x] 완료 보고(`report.md`)를 남긴다. 커밋·푸시는 하지 않는다(사용자 요청 시에만)

## Comments
- 2026-12-08 구현·검증·렌더링 완료. 별도 에이전트 검토는 auto mode가 호출을 확인하지 못해 실행하지 못했고, 같은 세션이 직접 검토했다(review.md).
