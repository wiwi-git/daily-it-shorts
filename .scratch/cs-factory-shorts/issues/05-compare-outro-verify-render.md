# 05: 셋 비교 + 정리 + 검증 + 렌더링 + 업로드 문구

**What to build:** 비교 장면, 정리 장면, 그리고 영상 완성까지.

- compare(진행 5칸): 표 하나로 비교한다
  - 무엇을 만드나: 객체 하나 / 객체 하나 / 객체 묶음
  - 무엇으로 바꾸나: `if` 분기 / 하위 클래스 / 팩토리 객체
  - GoF: ❌ / ✅ / ✅
  - 언제: 종류가 적고 잘 안 바뀔 때 / 종류가 계속 늘 때 / 짝이 맞아야 하는 묶음일 때
- outro: 목록 전체를 먼저 보여 주고, 나레이션이 항목을 말하는 순간 그 줄을 강조한 뒤 "👍 구독 · 좋아요"를 보여 준다. 목록 초안은 스펙의 Further Notes를 따른다. 실행 안내에는 확인한 Node.js 버전을 쓴다
- 내용 검토: 싱글톤 때처럼 `.scratch/cs-factory-shorts/review.md`를 쓴다. GoF 정의를 1차 출처(MIT GoF HTML판 pat3a·pat3c "Intent")와 대조하고, 지적 사항을 반영한다
- 업로드 문구: `.scratch/cs-factory-shorts/youtube.md`

**Blocked by:** 04

**Status:** resolved

- [x] compare 표가 390px 폭에서도 읽힌다(4행 × 3열이 넘치면 표현을 줄인다)
- [x] outro의 줄 강조가 나레이션 단어 시점(`word_time`)에 맞는다
- [x] `tools/verify-video.sh cs-factory-shorts` 통과: HyperFrames check 오류 0건, 겹침·넘침 없음(`line_unread` 경고는 허용), 대사 중 자막 없는 시간 0초
- [x] snapshot 시트를 직접 열어 모든 장면을 확인했고, method·abstract를 390px 폭으로 확인했다
- [x] `output/cs-factory-shorts.mp4` 렌더링, `ffprobe`로 1080×1920·오디오 트랙 확인. 길이 3분 이하
- [x] `review.md`를 쓰고 지적 사항을 반영했다
- [x] 유튜브 제목·설명을 `docs/youtube-upload.md` "CS 시리즈" 형식으로 작성했다(꺾쇠 금지, 편 번호 없음). 제목 초안: `CS: 팩토리 패턴 | 자바스크립트 · 심플 팩토리 · 팩토리 메서드 · 추상 팩토리 #shorts`
- [x] 업로드 후 README "영상 목록"에 행 추가(사용자가 URL을 알려 준 뒤)

## Comments

- 2026-12-01 영상 2:33, check 오류 0건, 자막 공백 0초, 1080×1920·오디오 확인. 썸네일 output/cs-factory-shorts-thumb.png.
- 내용 검토(review.md) 6건 반영 후 음성 재생성·재렌더링.
- 남은 일: 사용자가 업로드한 뒤 URL을 받아 README 행 추가.
- 2026-12-01 업로드: https://www.youtube.com/watch?v=_37ifV3zVE4 · README 행 추가.
