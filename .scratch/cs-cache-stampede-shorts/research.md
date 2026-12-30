# 캐시 스탬피드: 자료 사실 확인

조사일: 2026-12-30. 아래 자료는 모두 문서 본문을 읽어 확인했다(논문은 PDF에서 텍스트를 뽑아 읽음).

## 대본의 근거

| # | 주장 | 장면 | 출처 |
|---|---|---|---|
| 1 | 자주 찾는 캐시 항목이 만료되면 여러 요청이 동시에 캐시 미스를 보고 같은 값을 다시 만든다. 이 현상이 캐시 스탬피드다 | hook · expire | [Optimal Probabilistic Cache Stampede Prevention, VLDB 2015](https://www.vldb.org/pvldb/vol8/p886-vattani.pdf) §1, [Redis, cache-aside](https://redis.io/docs/latest/develop/use-cases/cache-aside/nodejs/) |
| 2 | 몰리는 요청 수는 요청 빈도와 값을 다시 만드는 데 걸리는 시간에 달려 있다 | window | VLDB 2015 §1 |
| 3 | 동시에 다시 만들수록 하나하나가 느려져 더 많은 요청이 몰린다. 그래서 연쇄 장애라고 부른다 | collapse | VLDB 2015 §1 |
| 4 | 같은 값의 요청은 진행 중인 것 하나만 두고, 나머지는 기다렸다가 같은 결과를 받는다 | coalesce · probe | [Go singleflight](https://pkg.go.dev/golang.org/x/sync/singleflight), [AWS, Caching challenges and strategies](https://aws.amazon.com/builders-library/caching-challenges-and-strategies/), [RFC 9111 §4](https://www.rfc-editor.org/rfc/rfc9111.html) |
| 5 | 프로세스 안의 요청 합치기는 다른 서버까지 미치지 않는다. 그래서 서버마다 하나씩 조회가 간다 | lock | [Microsoft, HybridCache](https://learn.microsoft.com/en-us/aspnet/core/performance/caching/hybrid?view=aspnetcore-10.0) |
| 6 | 만료 시간이 있는 락(`SET NX PX`)을 얻은 쪽만 원본을 읽고, 나머지는 캐시를 다시 확인하며 기다린다 | lock | Redis, cache-aside |
| 7 | 새 값을 가져오는 동안 옛날 값을 돌려준다 | swr | [RFC 5861 §3](https://www.rfc-editor.org/rfc/rfc5861.html), [Caffeine, Refresh](https://github.com/ben-manes/caffeine/wiki/Refresh) |
| 8 | 여러 키가 같은 때 만료되지 않도록 TTL에 무작위 시간을 더한다 | jitter | [AWS, Caching Best Practices](https://aws.amazon.com/caching/best-practices/), [Redis 블로그](https://redis.io/blog/how-to-tame-the-thundering-herd-problem/) |

## 실제로 쓰이는 곳

| 제품 | 하는 일 |
|---|---|
| [Facebook Memcache, NSDI 2013](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf) §3.2.1 | 캐시를 채울 권한(lease)을 키마다 10초에 한 번만 준다. 몰림에 취약한 키들의 최대 DB 조회가 초당 1만 7천 번에서 1천 3백 번으로 줄었다 |
| [nginx `proxy_cache_lock`](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | 새 캐시 항목을 한 번에 요청 하나만 채운다. 기본값은 꺼짐 |
| [Spring `@Cacheable(sync = true)`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/cache/annotation/Cacheable.html) | 같은 키를 여러 스레드가 불러올 때 호출을 동기화한다. 기본값은 꺼짐, 캐시 제품에 따라 지원하지 않을 수 있다 |
| [Cloudflare](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/) · [CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/RequestAndResponseBehaviorCustomOrigin.html) | 동시에 온 같은 요청을 합쳐 원본에 보낸다. 범위는 데이터 센터·엣지 로케이션 하나 |

## 주의할 점

- "지터는 인기 있는 값 하나에 몰리는 것을 막지 못한다"는 문서의 문장이 아니라 8에서 끌어낸 설명이다. 키가 하나면 언제 만료되든 그 순간은 하나이기 때문이다.
- Facebook의 사례는 만료가 아니라 잦은 쓰기로 캐시가 무효화될 때의 몰림(thundering herd)이다. 만료 사례의 수치처럼 쓰지 않는다.
- RFC 5861과 RFC 9111은 HTTP 캐시 문서다. 대본은 같은 방식을 애플리케이션 캐시에 적용해 설명한다.
- Redis [SET 문서](https://redis.io/docs/latest/commands/set/)는 단순 `SET NX` 락보다 Redlock을 권한다. 락이 어긋나도 조회가 한 번 더 갈 뿐이라 화면 메모로만 밝힌다.
