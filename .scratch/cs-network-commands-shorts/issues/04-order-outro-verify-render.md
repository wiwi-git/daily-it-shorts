# 04: 확인 순서 + 정리 + 검증 + 렌더링 + 내용 검토

**What to build:** order 장면("예를 들면 이 순서로": `nslookup`(주소를 찾나) → `ping`(닿나) → `traceroute`(어디서 막히거나 느린가), 내 서버의 포트는 `netstat`)과 정리 장면(목록 먼저, 나레이션에 맞춰 줄 강조, 👍 구독 · 좋아요). `thumbnail.html`, `tools/verify-video.sh` 검증, 렌더링, 사실 대조 내용 검토(review.md), 업로드 문구(youtube.md), 완료 보고(report.md).

**Blocked by:** 03

**Status:** resolved

- [x] hyperframes check 오류 0건, 자막 공백 0초, ping · traceroute 390px 폭 확인, snapshot 시트를 직접 열어 봤다
- [x] ffprobe 1080×1920, 오디오 있음, 3분 이하
- [x] 나레이션 문장("세 번 다 돌아왔고", "주소가 두 개", "여덟 번째 홉", "두 줄 생겨요")이 화면 · 캡처와 같은지 직접 확인했다
- [x] 캡처 파일과 `examples.txt`에 `●●●` 말고 공인 주소(example.com 주소 제외)가 남지 않았다
- [x] youtube.md가 `docs/youtube-upload.md` 형식(제목 끝 `#shorts`, 꺾쇠 없음)이다
