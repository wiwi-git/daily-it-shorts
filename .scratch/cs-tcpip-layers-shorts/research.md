# 사실 확인: CS — TCP/IP 4계층

2026-12-18 기획 단계에서 대본 초안의 사실을 **최신 공식 자료**(IETF RFC, 개정 여부 포함)로 확인했다.
주제는 『면접을 위한 CS 전공지식 노트』 목차에서 골랐지만, 내용은 책이 아니라 아래 공식 자료를 따른다. 책과 다르면 공식 자료가 기준이다.
근거 칸에는 직접 연 문서만 적는다. 공식 원문을 열지 못한 것은 그렇다고 밝힌다.

## 문서 상태

- RFC 1122(STD 3, 1989)는 폐기되지 않은 현행 인터넷 표준이다. 일부 절이 RFC 1349 · 6093 · 6298 · 6864 · 9293 등으로 개정됐지만
  이 편에서 쓰는 §1.1.3(계층 구조) · §1.3.3(용어) · §2.3.2(ARP 위치)는 개정 대상이 아니다
- TCP는 RFC 793을 폐기하고 대체한 **RFC 9293**(2022)을, HTTP/1.1은 **RFC 9112**(2022)를 쓴다

## 결과 요약

| 대본 내용 | 판정 | 근거(공식) | 반영 |
|---|---|---|---|
| 인터넷 호스트의 통신은 애플리케이션 · 전송 · 인터넷 · 링크, 네 계층 | 맞음 | RFC 1122 §1.1.3 "The protocol layers used in the Internet architecture are as follows": Application · Transport · Internet · Link Layer | 도입에 그대로 |
| 원래 이름은 인터넷 프로토콜 묶음, 흔히 TCP/IP | 맞음 | RFC 1122 §1.1.3은 "Internet protocol suite"라고 부른다 | "흔히 TCP/IP라고 불러요" |
| 링크 계층 = 직접 연결된 네트워크와 통신 | 맞음 | RFC 1122 §1.1.3 Link Layer: "To communicate on its directly-connected network…" | "바로 옆 장비까지" |
| 인터넷 계층 프로토콜: IP · ICMP | 맞음 | RFC 1122 §1.1.3: "The Internet layer protocols IP, ICMP, and IGMP" | 칩 IP · ICMP |
| ARP는 인터넷 계층 (초안) | **공식 자료와 다름** | RFC 1122는 ARP를 2장 **링크 계층** §2.3.2에서 다룬다 | 인터넷 계층 칩에서 뺀다. 이 편은 ARP를 다루지 않는다 |
| 애플리케이션 계층 = OSI 5~7계층 (초안 Q4) | **공식 자료와 다름** | RFC 1122 §1.1.3: 애플리케이션 계층은 OSI의 **위 두 계층(표현 · 응용)**의 기능을 합친 것 | OSI 대응 그림은 RFC 1122대로 두지 않고 **뺀다**(아래 "OSI 대응") |
| TCP 헤더 최소 20바이트 | 맞음 | RFC 9293 §3.1: Data Offset = 헤더의 32비트 워드 수. 고정 필드 5워드 = 20바이트, 옵션이 붙으면 커진다 | "옵션 없이 최소 20바이트" |
| IPv4 헤더 최소 20바이트 | 맞음 | RFC 791 §3.1 IHL: "the minimum value for a correct header is 5"(5 × 4바이트) | 같음 |
| 이더넷 헤더 14바이트 + FCS 4바이트 | 맞음(공식 원문 미열람) | IEEE 802.3 원문은 열지 못했다. RFC 894: IP는 타입 `0800`인 표준 이더넷 프레임에 실리고 데이터 필드 최소 46옥텟. 필드 크기(MAC 6 + 6, 타입 2, FCS 4)는 Wireshark 위키 등 여러 자료가 일치 | 그대로. 구현 전에 IEEE 802.3 원문(IEEE GET 프로그램)을 열 수 있으면 확인 |
| 95바이트 프레임에 채움(패딩)이 필요 없음 | 맞음 | RFC 894: 데이터 필드 최소 46옥텟. 이 예의 데이터 77바이트 ≥ 46 | 말하지 않음 |
| 메시지 37바이트 | 맞음 | RFC 9112 §2.1: 시작 줄 CRLF, 필드 줄 CRLF, 빈 줄 CRLF. `GET / HTTP/1.1␍␊Host: example.com␍␊␍␊`를 Node `Buffer.byteLength`로 잼 | 빌드가 다시 잰다 |
| 예시 IP 192.0.2.10 · 203.0.113.80 | 문서용 | RFC 5737: 192.0.2.0/24 · 203.0.113.0/24는 문서용 | "예시용 주소" 표시 |
| 예시 MAC 00-00-5E-00-53-01 · 02 | 문서용 | RFC 7042 §2.1.2: 00-00-5E-00-53-00~FF는 문서용 유니캐스트 | 같음 |

## PDU 이름 — 초안을 바꿈

초안(책 기준) "애플리케이션 = 메시지, 전송 = 세그먼트, 인터넷 = 패킷, 링크 = 프레임"은 공식 용어와 다르다.

| 계층 | 공식 용어 | 근거 |
|---|---|---|
| 애플리케이션 | 애플리케이션 데이터. HTTP에서는 **HTTP 메시지** | RFC 1122 §1.3.3(Segment = TCP header + application data), RFC 9112 §2.1(HTTP-message) |
| 전송 | TCP는 **세그먼트**, UDP는 **사용자 데이터그램** | RFC 1122 §1.3.3 Segment, RFC 9293, RFC 768("user datagram") |
| 인터넷 | **IP 데이터그램**. 인터넷 계층과 링크 계층 사이를 오가는 단위는 **패킷**(데이터그램 전체 또는 조각) | RFC 1122 §1.3.3 IP Datagram · Packet, RFC 791 |
| 링크 | **프레임** = 링크 계층 헤더 + 패킷 | RFC 1122 §1.3.3 Frame |

- RFC 1122는 "메시지"를 **전송 계층**의 단위로 정의한다("a TCP segment is a message"). 그래서 애플리케이션 계층 PDU를 일반적으로 "메시지"라고 단정하지 않고, HTTP의 경우에만 "HTTP 메시지"라고 한다
- "물리 계층 = 비트"는 TCP/IP 4계층 공식 문서에 없는 구분이라 말하지 않는다

## OSI 대응

RFC 1122는 애플리케이션 계층만 OSI와 비교한다(위 두 계층). 나머지 계층의 대응을 정한 공식 문서는 찾지 못했다.
OSI 모델 자체(ISO/IEC 7498-1)는 유료 표준이라 열지 못했다. 공식 근거로 그릴 수 있는 것이 한 줄뿐이라 이 편에서는 OSI 대응 그림을 뺀다.

## 출처

- [RFC 1122 — Requirements for Internet Hosts: Communication Layers](https://www.rfc-editor.org/rfc/rfc1122) §1.1.3, §1.3.3, §2.3.2 · [문서 정보](https://www.rfc-editor.org/info/rfc1122)
- [RFC 9293 — Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293) §3.1
- [RFC 791 — Internet Protocol](https://www.rfc-editor.org/rfc/rfc791) §3.1
- [RFC 768 — User Datagram Protocol](https://www.rfc-editor.org/rfc/rfc768)
- [RFC 894 — Transmission of IP Datagrams over Ethernet Networks](https://www.rfc-editor.org/rfc/rfc894)
- [RFC 9112 — HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112) §2.1
- [RFC 5737 — IPv4 Address Blocks Reserved for Documentation](https://www.rfc-editor.org/rfc/rfc5737)
- [RFC 7042 — IEEE 802 Parameters](https://www.rfc-editor.org/rfc/rfc7042) §2.1.2
- 공식 원문이 아닌 참고: [Wireshark Wiki — Ethernet](https://wiki.wireshark.org/Ethernet)(이더넷 필드 크기)
