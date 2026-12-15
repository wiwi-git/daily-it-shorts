# 05: 정리 장면 · 전체 검증 · 업로드 문구

**What to build:** 영상을 완성한다. 정리 장면에서 목록을 먼저 보여 주고 나레이션이 항목을 말할 때 그 줄을 강조하며 마지막에 "👍 구독 · 좋아요". 전체 길이를 2분 30초 안팎(3분 이하)으로 맞추고, 검증 기준을 모두 통과한 최종 렌더링과 업로드용 제목·설명을 낸다. 스펙: [../spec.md](../spec.md)

**Blocked by:** 03 (URL 쪽 나머지 장면), 04 (선언적 인가 장면)

**Status:** resolved

- [x] 3분을 넘으면 chain을 default에 합치거나 manual을 declare 앞 ✗ 카드로 줄인다
- [x] `tools/verify-video.sh cs-spring-security-shorts` 통과, snapshot 시트를 직접 열어 확인(겹침·넘침 없음, 390px 가독성)
- [x] 자막: 대사 중 자막 없는 시간 0초
- [x] `output/cs-spring-security-shorts.mp4` ffprobe 1080×1920·오디오 트랙 확인
- [x] docs/youtube-upload.md CS 형식으로 제목·설명(`CS: 스프링 시큐리티 | …`, 끝 `#shorts`, 꺾쇠 금지)
- [x] 커밋·푸시는 사용자가 요청할 때만

## Comments

- 2026-12-15: 15장면(users 분리), 2:57. verify-video 통과(check 0건, 자막 공백 0초, snapshot 직접 확인), output/cs-spring-security-shorts.mp4 1080×1920·오디오. 업로드 문구 [../youtube.md](../youtube.md), 썸네일 output/cs-spring-security-shorts-thumb.png. 코드 리뷰(표준·스펙 두 축) 지적 반영. 커밋은 하지 않음.
