# 완료 보고: CS 선언형과 함수형 프로그래밍

2026-12-11 · 영상 `output/cs-declarative-functional-shorts.mp4` (1080×1920, 오디오 있음, 2:48) · 썸네일 `output/cs-declarative-functional-shorts-thumb.png`

- 구현: AGENTS.md대로 워크트리 없이 메인 폴더에서 티켓 01 → 04 순서. 커밋하지 않음
- 장면 10개(스펙 그대로): hook · imperative · declarative · compare · pure · immutable · higher · compose · trap · outro
  - trap은 스펙의 ✗ · ✓ 두 블록 대신 한 프로그램(toSorted 먼저 → sort)으로 합쳤다. 원본이 그대로였다가 바뀌는 순서가 한 출력에 보이고 코드도 짧아진다
  - pure는 ✗ · ✓ 두 블록을 따로 실행(각각 화면만 보고 따라 칠 수 있음)
- 예제: 실행 8개가 빌드에서 대조됨(24300 ×3, 10800/21600, 10800/10800, 4/5/5, true/[12000, 15000], 정렬 결과 3줄)
- 검증: hyperframes check 오류 0건, 대사 중 자막 공백 0초, 장면 시트 · 390px 폭(pure · trap) 확인, ffprobe 통과
- 사실 확인: research.md (MDN · ECMAScript 명세 · Backus 논문 DOI. amturing.acm.org · dl.acm.org는 403이라 수상 사유는 IEEE CS · Wikipedia 2차 출처)
- 내용 검토: 독립 검토 에이전트가 공식 문서 기준으로 15건 지적(필수 1 · 권장 5 · 참고 9) → 13건 반영, 1건 보류, 1건 유지 후 재렌더링 (review.md "반영 결과")
- 업로드 문구: youtube.md
- 남은 일: 업로드 후 README "영상 목록"에 행 추가, 커밋
