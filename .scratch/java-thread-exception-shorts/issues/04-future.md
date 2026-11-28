# 04: STEP 4 풀에서는 Future로

**What to build:** 24편처럼 try-with-resources 풀에 `submit(() -> checkScore(120))`, `f.get()`을 `catch (ExecutionException e)`로 잡고 `e.getCause().getMessage()`를 출력한다.

자세한 결정은 [../spec.md](../spec.md).

**Blocked by:** 02

**Status:** resolved

- [x] future 예제 20회 통과(`원인: 점수 오류: 120` 한 줄, stderr 없음 · 화면 높이 때문에 `main 끝` 줄은 뺌)
- [x] 가장 빽빽한 장면 390px 확인 (`import` 라벨은 높이 때문에 빼고 24편 풀과 같은 코드임을 나레이션으로 알림)

## Comments

- 구현·검증 완료. 독립 검토 반영 내용은 [../review.md](../review.md).
- 화면 높이 때문에 `main 끝` 줄과 import 라벨을 뺌(티켓 기준 정정).
