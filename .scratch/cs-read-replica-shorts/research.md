# 읽기 부하 분산: 공식 자료 사실 확인

조사일: 2026-12-28. 아래 문장은 모두 원문 페이지를 직접 받아 확인했다.

| # | 주장 | 출처 |
|---|---|---|
| 1 | 복제로 읽기를 레플리카에 나누는 구성은 읽기가 많고 쓰기가 적은 환경에 가장 잘 맞는다. 쓰기는 소스로, 읽기는 소스나 레플리카로 보낸다 | [MySQL 8.4, Using Replication for Scale-Out](https://dev.mysql.com/doc/refman/8.4/en/replication-solutions-scaleout.html) |
| 2 | 읽기 전용이라 프라이머리의 쓰기 부담을 직접 줄이지는 않는다 | [Azure Database for PostgreSQL, Read replicas](https://learn.microsoft.com/en-us/azure/postgresql/read-replica/concepts-read-replicas) |
| 3 | 복제는 기본적으로 비동기다 | [MySQL 8.4, Replication](https://dev.mysql.com/doc/refman/8.4/en/replication.html), [PostgreSQL 19, Log-Shipping Standby Servers](https://www.postgresql.org/docs/current/warm-standby.html) |
| 4 | 커밋과 스탠바이에 보이는 시점 사이에 작은 지연이 있다. 스탠바이 성능이 부하를 따라가면 보통 1초 미만 | PostgreSQL 19, 같은 문서 |
| 5 | 스탠바이의 데이터는 프라이머리와 최종적 일관성(eventually consistent) 관계다 | [PostgreSQL 19, Hot Standby](https://www.postgresql.org/docs/current/hot-standby.html) |
| 6 | 쓰기 후 읽기 일관성이 필요하면 프라이머리에서 읽는다 | [Amazon DocumentDB](https://docs.aws.amazon.com/documentdb/latest/devguide/how-it-works.html), [Memorystore for Redis](https://docs.cloud.google.com/memorystore/docs/redis/about-read-replicas) |
| 7 | 레플리카가 특정 트랜잭션을 적용할 때까지 기다릴 수 있다(`WAIT_FOR_EXECUTED_GTID_SET`) | [MySQL 8.4, GTID Functions](https://dev.mysql.com/doc/refman/8.4/en/gtid-functions.html) |
| 8 | `synchronous_commit = remote_apply`는 동기 스탠바이가 적용해 조회에 보일 때까지 커밋이 기다리며, 커밋 지연이 훨씬 커진다 | [PostgreSQL 19, Write Ahead Log](https://www.postgresql.org/docs/current/runtime-config-wal.html) |
| 9 | 프록시가 읽기는 읽기 전용 인스턴스로, 쓰기는 읽기·쓰기 인스턴스로 보낼 수 있다 | [MySQL Router 8.4, Read/Write Splitting](https://dev.mysql.com/doc/mysql-router/8.4/en/router-read-write-splitting.html) |
| 10 | 레플리카의 지연은 `ReplicaLag` 지표로 지켜볼 수 있다 | [Amazon RDS, Monitoring read replication](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.Monitoring.html) |

"레플리카도 변경을 모두 적용해야 한다"는 데이터베이스 전체를 복제하는 구성 기준이다. 일부 테이블만 복제하는 구성도 있어 화면 메모로 밝힌다.
"조회가 쓰기보다 훨씬 많다"는 쇼핑몰 예시의 가정이며 통계로 쓰지 않는다.
