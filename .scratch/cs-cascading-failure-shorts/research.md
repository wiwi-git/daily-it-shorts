# 사실 확인: 장애 전파

2027-01-02에 아래 문서를 내려받아 해당 부분을 확인했다.

| 대본의 말 | 근거 |
|---|---|
| 일부의 장애가 다른 부분의 장애 확률을 높이며 커진다 | [Google SRE Book 22장](https://sre.google/sre-book/addressing-cascading-failures/) |
| 세 계층이 3번씩 재시도(4번 시도)하면 최대 64번 | 같은 글 |
| 기다리는 요청이 스레드·커넥션을 붙잡아 자원이 고갈된다 | [Amazon Builders' Library](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) |
| 타임아웃이 나도 부작용은 일어났을 수 있어 멱등해야 안전하게 재시도한다 | 같은 글 |
| 재시도에는 무작위를 섞은 지수 백오프를 쓴다 | Google SRE Book, Amazon Builders' Library |
| 닫힘·열림·반열림의 동작 | [Azure Circuit Breaker](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) |
| 배의 격벽에서 온 이름, 자원을 나눠 전파를 막는다 | [Azure Bulkhead](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead) |

## 사례

- AWS, 2020-11-25: [AWS 장애 보고서](https://aws.amazon.com/message/11201/). Cognito는 API 사용 기록을 Kinesis로 보낸다. Kinesis 장애가 길어지자 버퍼 코드의 잠재 버그로 Cognito 웹 서버가 밀린 버퍼에서 막혔고, 외부 사용자가 인증하지 못했다.
- GitHub, 2026-08-17: [가용성 보고서](https://github.blog/news-insights/company-news/github-availability-report-august-2026/), [후속 글](https://github.blog/news-insights/company-news/the-august-17-outage-and-the-work-ahead/). 로드밸런서 한계와 사이드카 확장 실패로 인증 경로가 느려졌고, 클라이언트 재시도 버그가 Copilot 토큰 서비스의 복구를 늦췄다. 최고 56.07%는 영향받은 서비스로 온 요청 중 실패하거나 느려진 비율이다.
- GitHub 장애 시간은 두 글이 다르게 적어서(약 6시간 44분, 7시간 47분) 대본에 넣지 않았다.
- 쓰지 않은 사례: Google Cloud 2025-06-12([보고서](https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW)). 백오프 부재가 복구를 늦춘 사례라 GitHub와 겹친다.
