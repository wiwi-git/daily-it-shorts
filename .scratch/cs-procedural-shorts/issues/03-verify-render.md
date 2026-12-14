# 03: 검증 · 렌더링 · 독립 검토 · 업로드 문구

**What to build:** `tools/verify-video.sh cs-procedural-shorts`를 통과시키고 snapshot 시트를 직접 확인한다(가장 빽빽한 procedural·call 장면은 390px 폭으로). 최신 자료로 사실을 다시 확인하고 독립 검토(review.md)를 반영한다. youtube.md(꺾쇠 금지), report.md를 쓴다.

**Blocked by:** 02

**Status:** resolved

- [x] check 오류 0, 자막 공백 0초, 레이아웃 겹침·넘침 없음, 3분 이하, 1080×1920 + 오디오
- [x] 자막과 코드가 겹치면 코드를 숨기지 않고 장면을 나눈다
- [x] review.md 지적 반영, report.md
- [x] youtube.md 제목이 docs/youtube-upload.md "CS 시리즈" 형식과 같다
