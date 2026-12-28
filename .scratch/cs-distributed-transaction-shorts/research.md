# 분산 트랜잭션: 공식 자료 사실 확인

조사일: 2026-12-26

| # | 주장 | 출처 |
|---|---|---|
| 1 | 2단계 커밋: 1단계에서 모두에게 준비를 묻고, 2단계에서 모두 가능하면 커밋, 하나라도 안 되면 롤백 | MySQL 8.4 매뉴얼 XA Transactions |
| 2 | 준비된 트랜잭션은 잡고 있던 잠금을 계속 유지한다 | PostgreSQL 문서 PREPARE TRANSACTION |
| 3 | 사가는 로컬 트랜잭션을 차례로 실행하고, 실패하면 보상 트랜잭션으로 앞 단계를 되돌린다. 격리가 없어 중간 상태가 보일 수 있다 | Azure Architecture Center, Saga |
| 4 | 보상은 원래 상태를 그대로 복원하는 것이 아니다 | Azure Architecture Center, Compensating Transaction |
| 5 (영상에서 뺌) | 코레오그래피는 중앙 제어 없이 이벤트로, 오케스트레이션은 오케스트레이터가 지시한다. 단순한 흐름은 앞쪽, 복잡한 흐름은 뒤쪽이 맞다 | Azure Saga, AWS Prescriptive Guidance |
| 6 | 주문을 PENDING으로 만들고 결과에 따라 승인·거절한다 | microservices.io Saga |
| 7 | 같은 멱등 키로 다시 요청하면 작업을 반복하지 않고 처음 결과를 돌려준다(Stripe API v1 기준, 키는 24시간 이상 지나면 지워질 수 있음) | Stripe 문서 Idempotent requests |
| 8 (영상에서 뺌) | 아웃박스: 업무 데이터와 메시지를 한 트랜잭션으로 저장하고 릴레이가 따로 전송한다. 중복 전송될 수 있어 소비자도 멱등해야 한다 | microservices.io Transactional outbox |

"외부 결제 서비스는 보통 2단계 커밋에 참여할 수 없다"는 출처를 직접 찾지 않은 일반적 설명이라 "보통"으로 완화했다.
