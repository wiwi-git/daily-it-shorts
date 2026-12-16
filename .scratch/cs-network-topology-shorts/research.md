# 사실 확인: CS — 네트워크 토폴로지

2026-12-16 웹 검색으로 대본(`cs-network-topology-shorts/script.json`)의 사실을 확인했다. 교재(Kurose·Ross), 장비 제조사(Cisco) 문서, IEEE 자료를 우선했고, 벤더 용어집·교육 블로그는 여러 곳이 일치할 때만 근거로 썼다.

## 결과 요약

| 대본 내용 | 판정 | 근거 | 반영 |
|---|---|---|---|
| 토폴로지 = 노드와 링크가 이어진 모양 | 맞음 | IEEE TechNav, TechTarget: 통신 네트워크의 노드·링크 배치 | 그대로 |
| 토폴로지는 수학의 위상에서 빌려 온 말 | **확인 안 됨** | 그래프 이론(위상수학의 한 분야)과 이어진다는 설명은 있으나, 용어의 어원을 밝힌 자료는 찾지 못함 | **도입에서 뺐다**(그릴링 Q6 변경) |
| 처리량 = 실제로 보낸 양, 대역폭 = 최대치, 단위 bps | 맞음 | TechTarget, ManageEngine: 대역폭은 이론상 최대치, 처리량은 실제 전송률이며 대역폭을 넘지 못함 | 그대로 |
| 지연 시간의 영향 요인 | 보완 | 경로의 지연은 구간별 지연의 합이다. 구성은 전파(매체·거리), 전송(패킷 크기 ÷ 대역폭), 처리(라우터), 큐잉(혼잡 시 대기). 인터넷 지연의 대부분은 큐잉이라는 자료도 있음 | 칩과 대본에 **혼잡 대기**를 추가 (매체·거리 · 패킷 크기 · 라우터 처리 · 혼잡 대기). 용어(전파·전송·큐잉 지연)는 쓰지 않음 |
| 구간 지연을 더하면 편도, 두 배가 왕복 | 맞음(단순화) | 경로 지연 = 구간 지연의 합. 실제 왕복은 돌아오는 길의 지연이 다를 수 있음 | 예제 숫자이므로 그대로 |
| 버스형: 회선 공유 → 한 번에 하나, 충돌 | 맞음 | 여러 자료: 공유 매체에서 CSMA/CD로 충돌을 감지하고 다시 보냄 | "기본적으로" 유지 |
| 버스형: 회선이 끊기면 | 보완 | 자료마다 "전체가 멈춘다" 또는 "둘로 갈라진다". 끝의 종단 저항이 없으면 신호 반사로 오류 | 대본은 "에이에서 이까지 닿지 않아요"만 말한다(두 경우 모두 참). 양쪽이 각자 통신한다고는 말하지 않음 |
| 스타형: 중앙 고장 → 전체 단절, 끝 노드 고장은 영향 없음 | 맞음 | 표준 설명(여러 자료 일치) | 그대로 |
| 트리형: 상위 노드 고장 → 하위 가지 단절 | 맞음 | 표준 설명 | 그대로 |
| 링형: 한 방향 링은 노드 하나 고장에 끊김, 이중 링은 우회 | 맞음 | Cisco FDDI 문서: 이중 링은 장애 시 접어서(wrap) 하나의 링으로 동작. 단일 링은 장애를 견디지 못함 | 그대로("이중 링이라면 반대 방향으로") |
| 메시형 링크 수 n(n−1)/2, 5개면 10 | 맞음 | Sandia JAS, GeeksforGeeks 등: 각 노드 n−1개, 양끝이 겹쳐 ÷2 | 그대로 |
| 경로 처리량은 가장 좁은 구간(병목)을 넘지 못함 | 맞음 | Kurose·Ross 연습 문제: 종단 간 최대 처리량은 경로의 가장 작은 용량 | 그대로 |

## 대본 점검

- 길이: 공백 제외 1,116자. 이전 CS 편(JWT 1,027자 → 153초, OOP 1,078자 → 164초) 비율로 약 **2분 50초**. 3분 이하지만 목표(2:30)보다 길다. 2026-12-16 사용자 결정: 이 길이를 유지한다(3분을 넘을 때만 latency · hook부터 줄인다)
- 나레이션 수치와 기대 결과 대조(초안 코드 실행 결과): 80 Mbps · 편도 10 / 왕복 20 ms · bus A→E false · star A 고장 true / S 고장 false · tree B 고장 A→D false · ring C 고장 B→D false · mesh true, 10 · 병목 100 Mbps — 모두 일치
- compare "링크 수는 버스 넷, 스타 다섯, 트리 넷, 링 다섯, 메시 열"은 `links.length`와 일치. "링크가 적으면 고장이 크게 번진다"는 경향이라 "대체로"로 완화했다
- 다른 편 언급 · 편 번호 · 다음 편 예고 없음

## 출처

- [IEEE TechNav — Network Topology](https://technav.ieee.org/area/network-topology/)
- [TechTarget — What is network topology](https://www.techtarget.com/searchnetworking/definition/network-topology)
- [TechTarget — Network bandwidth vs. throughput](https://www.techtarget.com/searchnetworking/feature/Network-bandwidth-vs-throughput-Whats-the-difference)
- [ManageEngine — Network Bandwidth vs Throughput](https://www.manageengine.com/ca/products/netflow/network-throughput-vs-bandwidth.html)
- [Wikipedia — Latency (engineering)](https://en.wikipedia.org/wiki/Latency_(engineering))
- [U. Minnesota Duluth — Delays and losses](https://www.d.umn.edu/~gshute/net/delays-losses.html)
- [GeeksforGeeks — What happens to the bus topology if the main cable is cut](https://www.geeksforgeeks.org/what-happens-to-the-bus-topology-if-the-main-cable-is-cut/)
- [USF FCIT — What is a Topology?](https://fcit.usf.edu/NETWORK/chap5/chap5.htm)
- [Cisco — FDDI troubleshooting (dual ring wrap)](https://www.cisco.com/en/US/docs/internetworking/troubleshooting/guide/tr1905.html)
- [Sandia JAS — Fully connected topology](https://jastoolbox.sandia.gov/topic/joint-architecture-standard-overview/network-topologies/fully-connected/)
- [Kurose·Ross interactive — End-to-end throughput](https://www-net.cs.umass.edu/kurose_ross/interactive/end-end-throughput-simple.php)
