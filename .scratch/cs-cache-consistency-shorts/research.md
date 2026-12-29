# 캐시 정합성: 공식 자료 사실 확인

조사일: 2026-12-29. 1~8은 원문을 직접 읽어 확인했다.

| # | 주장 | 출처 |
|---|---|---|
| 1 | 캐시 어사이드: 캐시를 보고, 없으면 저장소에서 읽어 캐시에 넣고 돌려준다 | [Azure, Cache-Aside pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside) (2026-11-24 갱신) |
| 2 | 저장소를 먼저 바꾸고 캐시 항목을 지운다. 먼저 지우면 그 사이 조회가 옛날 값을 다시 캐시에 넣을 수 있다 | Azure, 같은 문서 |
| 3 | 이 패턴은 저장소와 캐시의 일관성을 보장하지 않는다. 쓰기 뒤 잠깐 옛날 값이 보일 수 있다 | Azure, 같은 문서 |
| 4 | 만료 시간이 너무 짧으면 저장소를 자주 읽고, 너무 길면 옛날 값이 남는다 | Azure, 같은 문서 |
| 5 | TTL은 값이 너무 오래되는 것을 막지만 최신임을 보장하지는 않는다 | [Amazon ElastiCache, Caching strategies](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html) |
| 6 | 쓰기는 DB에 SQL을 보낸 뒤 캐시에 삭제를 보낸다. 삭제는 멱등이라 갱신 대신 삭제를 골랐다 | [Scaling Memcache at Facebook, NSDI 2013](https://www.usenix.org/conference/nsdi13/scaling-memcache-facebook) §2 |
| 7 | 동시에 캐시를 갱신하면 DB와 반대 순서로 끝나 틀린 값이 남을 수 있다 | [MIT 6.824 Memcache FAQ](https://pdos.csail.mit.edu/6.824/papers/memcache-faq.txt) |
| 8 | 만료 시간이 지난 키는 자동으로 삭제된다 | [Redis, EXPIRE](https://redis.io/docs/latest/commands/expire/) |

- "캐시 삭제가 실패하면 옛날 값이 남는다"와 "결제 금액은 DB에서 확인"은 위 사실에서 끌어낸 설명이며, 문서의 문장을 옮긴 것이 아니다.
- DB를 먼저 바꿔도 늦게 도착한 조회가 옛날 값을 캐시에 넣는 경우(stale set)가 있다(6 §3.2.1, 7). 대본에서는 빼고 화면 메모로만 밝힌다.
