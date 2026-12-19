# 사실 확인: CS — TCP와 UDP

확인일: 2026-12-19 · 공식 자료(RFC) 원문 기준. 책에 묶이지 않는다.

- RFC 9293 (TCP, 2022, RFC 793 대체): https://www.rfc-editor.org/rfc/rfc9293
- RFC 768 (UDP, 1980): https://www.rfc-editor.org/rfc/rfc768
- RFC 7766 (DNS over TCP): https://www.rfc-editor.org/rfc/rfc7766

| 주장 | 판정 | 근거 | 영상 표현 |
|---|---|---|---|
| TCP는 믿을 수 있고 순서대로 전달한다 | 맞음 | RFC 9293 §2.2 "reliable, in-order, byte-stream service" | "믿을 수 있게, 순서대로" |
| TCP 신뢰성 = 시퀀스 번호로 손실 감지, 체크섬으로 오류 감지, 재전송으로 바로잡기 | 맞음 | RFC 9293 §2.2 | order · retransmit 장면 |
| 시퀀스 번호는 바이트마다 매긴다, 확인 응답은 누적("X 앞까지 다 받음") | 맞음 | RFC 9293 §3.4 | 세그먼트 라벨을 바이트 범위로, ACK는 "다음에 받을 번호" |
| 흐름 제어: 받는 쪽이 윈도우 필드로 받을 수 있는 범위를 알린다 | 맞음 | RFC 9293 §3.3.1 send window = 받는 쪽 window 필드 값 | flow 장면 |
| 혼잡 제어는 TCP가 반드시 구현한다 | 맞음 | RFC 9293 §3.8.2 MUST-19, 세부는 RFC 5681 | "네트워크가 붐비면 줄여요". 알고리즘 이름은 말하지 않음 |
| UDP는 최소한의 장치로 보내고, 도착 · 중복 방지를 보장하지 않는다 | 맞음 | RFC 768 Introduction | hook · retransmit |
| UDP 헤더 8바이트(출발 포트 · 도착 포트 · 길이 · 체크섬) | 맞음 | RFC 768 Format, Length 최소 8 | header 장면 |
| UDP에도 체크섬이 있다 | 맞음(단서) | RFC 768. IPv4에서는 0으로 보내 생략할 수 있다(RFC 768), IPv6에서는 필수(RFC 8200) | "UDP에도 체크섬은 있어요" — 생략 가능 여부는 말하지 않음 |
| TCP 헤더 최소 20바이트 | 맞음 | RFC 9293 §3.1 Data Offset (3편 research.md와 같음) | "옵션이 없을 때 최소" |
| DNS는 기본적으로 UDP, TCP도 쓴다 | 맞음 | RFC 7766 §5: 모든 범용 DNS 구현은 UDP와 TCP를 모두 지원해야 함(MUST) | "기본적으로 유디피, 응답이 크면 티씨피도" |

## 실험 확인 (probe)

macOS · Node v24.11.1, localhost의 닫힌 포트에 보내기를 3번 실행해서 3번 모두 같은 결과가 나왔다.
- TCP `net.connect` → `error` 이벤트, `ECONNREFUSED`
- UDP `dgram` `send` → 콜백 오류 없음("보냄")
