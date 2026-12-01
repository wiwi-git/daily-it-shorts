# 06: 정리 + 검증 + 렌더링 + 업로드 문구

**What to build:** 정리 장면과 영상 완성. outro는 정의 두 줄로 돌아가 목록 전체를 먼저 보여 주고, 나레이션이 항목을 말하는 순간 그 줄을 강조한 뒤 "👍 구독 · 좋아요". 목록 초안: 싱글톤 = 객체 하나 보장 + 전역 접근점 / 자바스크립트는 `new`를 못 막음 → 생성자에서 `return` / 가장 쉬운 방법은 모듈 `export` / 장점: 함께 쓰기 · 자원 한 번 / 단점: 전역 상태 · 테스트 · 서버 요청 공유. 실행 안내에 확인한 Node.js·OpenJDK 버전.

**Blocked by:** 03, 04, 05

**Status:** resolved

- [x] outro의 줄 강조가 나레이션 단어 시점(`word_time`)에 맞는다
- [x] `tools/verify-video.sh cs-singleton-shorts` 통과: HyperFrames check 오류 0건, 겹침·넘침 없음(`line_unread` 경고는 허용), 대사 중 자막 없는 시간 0초
- [x] snapshot 시트를 직접 열어 모든 장면을 확인했고, 가장 빽빽한 장면을 390px 폭으로 확인했다
- [x] `output/cs-singleton-shorts.mp4` 렌더링, `ffprobe`로 1080×1920·오디오 트랙 확인. 길이 3분 이하
- [x] 유튜브 제목·설명을 `docs/youtube-upload.md` "CS 시리즈" 형식으로 작성(꺾쇠 금지, 편 번호 없음)
- [x] 업로드 후 README "영상 목록"에 행 추가(사용자가 URL을 알려 준 뒤)

## Comments

- verify-video.sh: check 오류 0건, 자막 공백 0초. 제목·설명은 youtube.md. README 행은 업로드 후.
- 내용 검토(review.md) 5건 반영 후 재생성: 영상 2:38, check 오류 0건, 자막 공백 0초, 1080×1920·오디오 확인.
- 2026-11-30 업로드: https://www.youtube.com/watch?v=YrODW07ecHs · README 행 추가.
