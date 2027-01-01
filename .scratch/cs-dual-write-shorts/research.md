# 사실 확인: DB와 메시지 발행의 불일치

2027-01-01에 아래 문서를 내려받아 해당 부분을 확인했다.

| 대본의 말 | 근거 |
|---|---|
| 서로 다른 두 시스템에 쓰는 것이 이중 쓰기이고, 한쪽이 실패하면 어긋난다 | [AWS Prescriptive Guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) |
| 2단계 커밋은 DB나 브로커가 지원하지 않을 수 있다 | [microservices.io](https://microservices.io/patterns/data/transactional-outbox.html) Forces |
| 메시지를 업무 데이터와 한 트랜잭션으로 저장하고 별도 프로세스가 보낸다 | microservices.io Solution |
| 둘 중 하나라도 실패하면 전체가 롤백된다 | AWS, Implementation |
| 릴레이의 두 방식은 폴링과 트랜잭션 로그 읽기다 | microservices.io Related patterns |
| 보낸 뒤 기록하기 전에 멈추면 다시 보낸다. 소비자는 처리한 ID를 기록해 멱등해야 한다 | microservices.io, AWS |
| 브로커에서도 중복 전달이 생길 수 있어 소비자가 대비해야 한다 | [RabbitMQ Reliability Guide](https://www.rabbitmq.com/docs/reliability) |
| 아웃박스는 서비스 내부 상태와 이벤트의 불일치를 막는다 | [Debezium Outbox Event Router](https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html) |

- 500점은 예시 값이다.
- `node:sqlite`는 v25.7.0부터 release candidate다([Node.js 문서](https://nodejs.org/api/sqlite.html)).
