# 06: 정리 + 전체 검증 + 렌더링 + 업로드 문구

**What to build:** 정리 5줄 강조 + 스레드 편 마무리 한 마디, `tools/verify-video.sh` 전체, `youtube.md`.

자세한 결정은 [../spec.md](../spec.md).

**Blocked by:** 02, 03, 04, 05

**Status:** resolved

- [x] check 오류 0건·자막 공백 0초·렌더링 1080×1920·오디오·2분 30초 이하
- [x] 설명란에 꺾쇠 없음, 끝 `#shorts`

## Comments

- 구현·검증 완료. 독립 검토 반영 내용은 [../review.md](../review.md).
- `tools/verify-video.sh` 전체 통과: check 오류 0건, 자막 공백 0초, `output/java-thread-basics-shorts.mp4` 1080×1920 · 오디오 · 1:48.
