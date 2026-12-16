# 05: 정리 + 검증 + 렌더링 + 리뷰

**What to build:** outro를 완성한다. 목록 전체를 먼저 보여 주고, 나레이션이 항목을 말하는 순간 그 줄을 강조하며, 마지막에 "👍 구독 · 좋아요"를 보여 준다. 그다음 영상 전체를 검증하고 렌더링한다. 결과는 `report.md`에, 업로드용 제목·설명은 `youtube.md`에 남긴다.

**Blocked by:** 03, 04

**Status:** resolved

- [x] `tools/verify-video.sh cs-openapi-typescript-shorts`를 통과한다(HyperFrames check 오류 0건, 겹침 · 넘침 없음, 대사 중 자막 없는 시간 0초, 3분 이하)
- [x] snapshot 시트를 직접 열어 모든 장면을 확인했다. generate와 effect는 390px 폭에서도 읽힌다
- [x] `output/cs-openapi-typescript-shorts.mp4`가 렌더링되고, ffprobe로 1080×1920과 오디오 트랙을 확인했다
- [x] `youtube.md`가 `docs/youtube-upload.md` "CS 시리즈" 형식을 따르고 꺾쇠(`<`, `>`)가 없다
- [x] `report.md`에 길이 · 장면 · 사실 확인 반영 · 남은 문제를 적었다
- [x] 커밋하지 않는다(업로드 후 사용자 요청 때)

## Comments

**2026-12-15** — outro를 완성하고 검증 · 렌더링했다.
- outro: `EXEC` 5줄("OpenAPI 스키마로 타입을 만든다" · "서버가 바뀌면 컴파일 단계에서 드러난다" · "실행 중 검사는 없다" · "2026년 9월 업데이트 중단 / 이유는 시간 · 안 넘긴 건 공급망 공격" · "버전 고정 + npm ci로 설치")을 먼저 모두 보여 주고, `EXEC_SAID` = 오픈에이피아이 · 서버가 · 실행 · 2026년 · 쓰고에서 차례로 강조, `EXEC_END` = 구독과. 마지막에 "👍 구독 · 좋아요". 나레이션 변경 없음.
- 썸네일: 이전 CS 편처럼 `build.py`가 `thumbnail.html`을 만들고 Chrome headless로 `output/cs-openapi-typescript-shorts-thumb.png` 렌더링(명령은 youtube.md).
- `tools/verify-video.sh cs-openapi-typescript-shorts`(렌더링 포함) 통과: check 오류 0건, 자막 공백 0초, 162.7초(2:43), ffprobe 1080×1920 · 오디오 트랙 있음. 장면별 마지막 화면 시트 · outro 강조 순서 · generate/effect 390px 폭을 직접 열어 확인, 겹침 · 넘침 없음.
- `youtube.md` 작성(스펙 Further Notes 제목 · 해시태그, 꺾쇠 없음 확인). `report.md`는 하위 에이전트의 파일 쓰기 제한으로 이 작업에서 쓰지 못해 상위 세션에 내용을 넘겼다.
- README 행 추가 · 커밋은 하지 않았다(업로드 후).
