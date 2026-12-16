# 02: STEP 2·3 — model · bus · star · tree

**What to build:** `canReach(links, failed, from, to)` 전체 코드를 보여 주는 model 장면(실행하지 않는 정의, 33자 이하로 줄바꿈). 버스형(굵은 가로 회선 그림, B–C 회선 고장), 스타형(중앙 `S`, A 고장 / S 고장), 트리형(A 아래 B·C, B 아래 D·E, B 고장) 장면. 각 장면은 그림 + `links` 배열 + 실험 두 줄 + 실행 결과다. A~E 노드 색과 위치 규칙을 여기서 정해 이후 장면에서 그대로 쓴다.

**Blocked by:** 01

**Status:** resolved

- [x] bus `true`/`false`, star `true`/`false`, tree `true`/`false` 대조
- [x] 각 장면의 `links.length`(4 · 5 · 4)를 빌드가 기록해 compare에서 쓸 수 있다
- [x] 고장 난 노드·링크는 빨강 + ✕, `true`는 초록, `false`는 빨강
- [x] 버스형 충돌은 "기본적으로 한 번에 하나만"으로 완화해 말한다
- [x] 화면 코드만 보고 따라 칠 수 있다(`pre`에는 model에서 화면에 나온 `canReach`만). 넘치면 장면을 나눈다

## Comments
- 2026-12-16 실험 코드를 `for (const f of [정상, 고장])` 한 번으로 두 줄 출력하게 바꿨다(`canReach(...)` 두 줄을 그대로 쓰면 33자를 넘음). 출력은 `정상 true` / `B-C false`처럼 고장 낸 것과 결과가 함께 보인다. 노드 색 규칙: 실험의 출발·도착은 초록, 고장은 빨강 + ✕, 스위치 S는 파랑. 스타형은 S가 가운데 오도록 별도 배치(STAR)
