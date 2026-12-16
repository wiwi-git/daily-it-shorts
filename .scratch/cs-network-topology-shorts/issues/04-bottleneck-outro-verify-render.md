# 04: STEP 5 병목 + 정리 + 전체 검증 + 렌더링 + 내용 검토

**What to build:** latency와 같은 경로 그림(A→S→R→서버)에 대역폭 `[1000, 100, 1000]` Mbps를 붙이고 `Math.min` = `100 Mbps`, S→R 구간을 빨강으로 표시하는 bottleneck 장면. 정리 장면(목록 먼저, 나레이션에 맞춰 줄 강조, 👍 구독 · 좋아요). `thumbnail.html`, `tools/verify-video.sh` 검증, 렌더링, 사실 대조 내용 검토(review.md), 업로드 문구(youtube.md), 완료 보고(report.md).

**Blocked by:** 03

**Status:** resolved

- [x] bottleneck `100 Mbps` 대조, 경로 그림이 latency 장면과 같은 모양이다
- [x] hyperframes check 오류 0건, 자막 공백 0초, model · compare 390px 폭 확인
- [x] ffprobe 1080×1920, 오디오 있음, 3분 이하
- [x] 나레이션 문장이 실행 결과와 같은지 직접 확인했다
- [x] youtube.md가 `docs/youtube-upload.md` 형식(제목 끝 `#shorts`, 꺾쇠 없음)이다
