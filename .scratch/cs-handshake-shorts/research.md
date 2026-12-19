# 사실 확인: CS — TCP 핸드셰이크

확인일: 2026-12-19 · 공식 자료(RFC) 원문 기준. 책에 묶이지 않는다.

- RFC 9293 (TCP, 2022, RFC 793 대체): https://www.rfc-editor.org/rfc/rfc9293

| 주장 | 판정 | 근거 | 영상 표현 |
|---|---|---|---|
| 연결을 맺으려면 양쪽이 서로의 시작 번호(ISN)를 맞춰야 하고, SYN 비트를 담은 세그먼트로 주고받는다 | 맞음 | RFC 9293 §3.4 | hook · flags · open |
| 원래 네 단계(A→B SYN, B→A ACK, B→A SYN, A→B ACK)인데 2와 3을 한 메시지로 합쳐서 three-way handshake라고 부른다 | 맞음 | RFC 9293 §3.4 "steps 2 and 3 can be combined in a single message" | why3: 네 단계 → 합쳐서 세 번 |
| 3-웨이가 필요한 이유: 첫 SYN을 받은 쪽은 그것이 옛 세그먼트인지 알 수 없어 보낸 쪽에 확인을 요청해야 한다 | 맞음 | RFC 9293 §3.4, §3.5 "principal reason … prevent old duplicate connection initiations from causing confusion" | why3 `.note` "늦게 도착한 옛 연결 요청을 가려내요" |
| 기본 3-웨이 핸드셰이크 숫자: `SEQ=100 SYN` → `SEQ=300 ACK=101 SYN,ACK` → `SEQ=101 ACK=301 ACK` | 맞음 | RFC 9293 §3.5 Figure 6 | open 장면 숫자 그대로 |
| SYN과 FIN은 시퀀스 번호를 하나씩 차지한다 | 맞음 | RFC 9293 §3.4, 용어 FIN "occupying one sequence number" | open: 100 → `ack=101`. close 메모 "FIN도 번호를 하나 차지해요" |
| 시작 번호는 시계 기반 + 비밀 값 해시로 정해 예측하기 어렵게 한다 | 맞음 | RFC 9293 §3.4.1 | "실제 시작 번호는 예측하기 어려운 값" (무작위라고 단정하지 않음) |
| 정상 종료: FIN → ACK → FIN → ACK, 상태 FIN-WAIT-1 → FIN-WAIT-2 → TIME-WAIT / CLOSE-WAIT → LAST-ACK → CLOSED | 맞음 | RFC 9293 §3.6 Figure 12 | close 장면 |
| "4-way handshake"라는 이름 | RFC에 없음 | RFC 9293은 "Normal Close Sequence"라고만 부른다 | "흔히 포웨이 핸드셰이크라고 불러요" — RFC 이름으로 소개하지 않음 |
| CLOSE-WAIT: 자기 쪽 사용자가 종료할 때까지 기다리는 상태(그동안 데이터를 보낼 수 있음) | 맞음 | RFC 9293 §3.3.2 상태 정의, §3.6 | why4 |
| TIME-WAIT: 상대가 마지막 ACK를 받았는지 확실해질 때까지, 그리고 이전 연결의 늦은 세그먼트가 새 연결에 영향을 주지 않도록 기다린다 | 맞음 | RFC 9293 §3.3.2 TIME-WAIT 정의 | reason 장면 ①② |
| TIME-WAIT는 2 MSL 뒤 CLOSED | 맞음 | RFC 9293 Figure 12 "(2 MSL)" | timewait |
| MSL = 세그먼트가 네트워크에 있을 수 있는 시간, 임의로 2분 | 맞음 | RFC 9293 §4 용어 MSL "Arbitrarily defined to be 2 minutes" | "알에프씨는 이 분으로 정했어요" |
| 실제 대기 시간은 운영체제마다 다르다 | 맞음 | 실험 컴퓨터(macOS)는 `net.inet.tcp.msl: 15000`(15초) | "운영체제마다 달라요" — 구체적인 숫자는 말하지 않음 |

## 상태 이름 (RFC 9293 §3.3.2, 11개)

LISTEN, SYN-SENT, SYN-RECEIVED, ESTABLISHED, FIN-WAIT-1, FIN-WAIT-2, CLOSE-WAIT, CLOSING, LAST-ACK, TIME-WAIT, CLOSED.
영상은 CLOSING(동시 종료에서만)을 뺀 10개를 그린다.

## 실험 확인 (probe)

2026-12-19, macOS · Node v24.11.1. `node close.mjs` 후 `netstat -an -p tcp | grep 127.0.0.1.3000`을 35초 간격으로 3번 실행해서 3번 모두 한 줄이 나왔다.

```
tcp4  0  0  127.0.0.1.51197  127.0.0.1.3000  TIME_WAIT
```

- 로컬 주소의 포트(51197 등)는 실행할 때마다 바뀐다(클라이언트의 임시 포트). 상대 주소는 `127.0.0.1.3000` → 먼저 끊은 **클라이언트 쪽**이 TIME_WAIT
- 이 컴퓨터에서는 약 30초(2 × 15초) 뒤 사라진다. 그래서 빌드는 실행 전에 3000번 연결이 남아 있으면 멈춘다
