# 계층별 네트워크 장비 — 공식 1차 자료 사실 확인

조사일: 2026-12-21 · 근거: ITU-T, IETF RFC(rfc-editor.org), IEEE 표준 본문·IEEE 공식 페이지·IEEE 802 작업반 문서

## 열지 못한 자료 (추측하지 않음)

- **IEEE 802.1Q-2022, 802.3-2022, 802.11-2024 본문**: IEEE GET Program으로 무료지만 IEEE Xplore 로그인이 있어야 해서 본문을 열지 못했다. 그래서 조항 번호나 문구가 필요한 부분은 표준 소개 페이지(초록), IEEE 802 작업반 공개 문서, 대체된 IEEE Std 802-2001 본문(IEEE 서버의 공개 PDF)으로 확인했다.
- IEEE Std 802-2001은 지금 802-2014로 대체됐다. 아래 "bridge/switch" 문장이 802-2014에도 그대로 있는지는 확인하지 못했다.

## 결과표

| # | 주장 | 판정 | 출처(문서·절) | 짧은 인용 | URL |
|---|---|---|---|---|---|
| 1a | X.200은 ISO/IEC 7498-1과 같은 문서다 | 맞음 | ITU-T X.200 (07/1994), 서문(Foreword) | "The identical text is also published as ISO/IEC International Standard 7498-1." | https://www.itu.int/rec/T-REC-X.200-199407-I/en |
| 1b | X.200은 무료로 받을 수 있다 | 맞음 | ITU 권고 페이지: "Status: In force", "Access: Freely available items" (PDF 영·불·서) | "Freely available items" | https://www.itu.int/rec/T-REC-X.200-199407-I/en (PDF: https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-X.200-199407-I!!PDF-E&type=items) |
| 1c | 7계층은 (1부터) 물리·데이터 링크·네트워크·전송·세션·표현·응용이다 | 맞음 | X.200 6.1.2 | "the Physical Layer (layer 1)" … "the Application Layer (layer 7)" | 위 PDF, 6.1.2 |
| 2 | 라우터는 목적지 IP 주소(네트워크 계층)를 보고 네트워크 사이에서 IP 데이터그램을 전달하는 장치다 | 맞음 (RFC 1812에 한 문장짜리 정의는 없음) | RFC 1812 §1 Introduction, §2.2.3 Routers, §2.3 Router Characteristics | §1: "devices that perform the network layer forwarding function"; §2.2.3: "connected together by IP datagram forwarders which are called routers" | https://www.rfc-editor.org/rfc/rfc1812 |
| 2-보조 | (같은 내용) 용어집의 정의 | 맞음 | RFC 1983 (FYI 18, Informational) "router" | "forwarding decision is based on network layer information and routing tables" | https://www.rfc-editor.org/rfc/rfc1983 |
| 2-보조 | (같은 내용) RFC 4949의 정의 | 맞음 | RFC 4949 "router" 1a, 1c | "forwards IP packets that are not addressed to the computer itself" | https://www.rfc-editor.org/rfc/rfc4949 |
| 3a | IEEE 802.1Q(현행판)는 MAC Bridge를 정의한다 | 맞음 | IEEE 802.1Q-2022 표준 페이지 초록 (현행, 2023~2025 개정 포함) | "operation of MAC Bridges and VLAN Bridges" | https://standards.ieee.org/ieee/802.1Q/10323/ |
| 3b | 브리지는 출발지 MAC 주소로 Filtering Database를 학습해 프레임을 전달한다 | 맞음 (현행판 본문은 못 열었음) | IEEE 802.1 작업반 제안 문서(P802.1Qay, 2008): 802.1Q 8.7 "The Learning Process" 수정안. 정식 표준이 아니라 초안 기여 문서다 | "The Learning Process receives the source MAC Addresses and VIDs" | https://grouper.ieee.org/groups/802/1/files/public/docs2008/ay-seaman-proposed-changes-to-clause8-0908.pdf |
| 3b-보조 | 브리지는 MAC 주소로 전달·필터링한다 | 맞음 | IEEE Std 802-2001 6.3.2.2 | "on the basis primarily of MAC addressing information" | https://grouper.ieee.org/groups/802/secmail/pdfYD89wBpRqH.pdf |
| 3c | 목적지를 모르는 프레임은 다른 모든 포트로 플러딩한다 | 근거 없음 (원문 확인 불가) | 802.1Q 본문(8.8 FDB 조회 규칙)에 있을 것으로 보이나 로그인이 필요해 열지 못했다. 공개 자료에서 이 규칙을 그대로 쓴 IEEE 문장은 찾지 못했다 | — | — |
| 3d | IEEE는 흔히 L2 스위치라 부르는 장비를 "bridge"라고 부른다 | 맞음 | IEEE Std 802-2001 6.3.2.1 (대체된 판) | "this standard only uses the term bridge" | https://grouper.ieee.org/groups/802/secmail/pdfYD89wBpRqH.pdf |
| 3d-보조 | 위 판단의 근거 | — | 같은 절 | "The term switch is often used to refer to some classes of bridge" | 같은 PDF |
| 4a | 리피터는 세그먼트를 잇는 물리 계층 장치다 | 맞음 | IEEE Std 802-2001 6.3.1 "Physical-layer interconnection: repeaters and hubs" | "used to interconnect segments of the physical communications media" | https://grouper.ieee.org/groups/802/secmail/pdfYD89wBpRqH.pdf |
| 4b | 리피터는 신호를 복원·재생한다 | 맞음 (802.3 본문은 못 열었음) | IEEE P802.3da 작업반 발표(2022), 802.3 Clause 9·27 설명 | "Repeaters restore signal waveform & timing" | https://www.ieee802.org/3/da/public/040622/zimmerman_3da_01_03312022.pdf |
| 4c | 허브는 흔히 멀티포트 리피터를 말한다 | 맞음 | IEEE Std 802-2001 6.3.1 | "star-wired network topologies are frequently referred to as hubs" | 같은 PDF |
| 4d | 802.3 본문이 "repeater hub"라는 용어를 쓰는가 | 근거 없음 (원문 확인 불가) | 802.3-2022 본문을 열지 못했다. 표준 페이지 초록에는 "Repeaters which are defined for operational speeds up to 1000 Mb/s"만 있다. Clause 9는 새 설치에 권장하지 않는 상태다(작업반 자료) | "Repeaters which are defined for operational speeds up to 1000 Mb/s" | https://standards.ieee.org/ieee/802.3/10422/ |
| 5a | AP의 정의 | 맞음 (문구가 조금 바뀜) | 802.11-2012/2016: "…access to the distribution services…". 802.11-2024: "…access to the distribution system services…" + AP는 STA와 DSAF로 이루어진다(IEEE 802.11 TGbp 메일링 리스트, 2024-11-14 인용) | "An entity that contains one station (STA) and provides access to the distribution" | https://www.ieee802.org/11/email/stds-802-11-tgbp/msg00147.html · https://mentor.ieee.org/802.11/dcn/13/11-13-0115-15-0arc-considerations-on-ap-architectural-models.doc |
| 5b | 정의를 보면 AP는 물리 계층만이 아니라 MAC(데이터 링크)에서도 동작한다 | 맞음 (추론) | STA 자체가 802.11 MAC+PHY 인스턴스이고, 802.11은 "MAC and PHY Specifications" 표준이다. 분배 시스템 서비스(DSS)는 "MAC이 MSDU를 나르게 하는 서비스"로 정의된다. "AP = L2 장비"라는 문장이 표준에 그대로 있지는 않다 | "Wireless LAN Medium Access Control (MAC) and Physical Layer (PHY) Specifications" | https://standards.ieee.org/ieee/802.11/7028/ (2020판, 현재는 2024판으로 대체) |
| 6a | NIC에 대한 공식 표준 정의가 있다 | 근거 없음 | 확인한 RFC 1983·4949·IEEE 802-2001에 "NIC/network interface card" 정의가 없다. 802.3은 장비가 아니라 MAC·PHY 같은 기능 계층을 규정하고, 단말은 DTE로 부른다(본문 미확인) | — | — |
| 6b | 이더넷 NIC은 PHY와 MAC을 둘 다 구현한다 | 맞음 (통념, 표준이 기능을 규정함) | 802.3-2022 초록: 공통 MAC 규격과 PHY 규격을 함께 정의한다. 실제로 NIC이 둘 다 담는지는 제품 구현의 문제다 | "using a common media access control (MAC) specification" | https://standards.ieee.org/ieee/802.3/10422/ |
| 7a | L3/L4/L7 스위치에 IETF/IEEE 표준 정의가 있는가 | 정의 없음 (주장대로) | RFC Index 제목에 "layer 3/4/7 switch", "content switch"가 하나도 없다. RFC 3234에도 해당 용어가 없다(유일한 "switches"는 "Bridges and switches that snoop ARP"). IEEE도 "switch"를 정의하지 않고 bridge만 쓴다(3d) | "Bridges and switches that snoop ARP, IGMP etc." (RFC 3234 §3) | https://www.rfc-editor.org/rfc-index.txt · https://www.rfc-editor.org/rfc/rfc3234 |
| 7b | 로드 밸런서에 표준 정의가 있는가 | 정의 없음 (RFC에 설명은 있음) | RFC 3234 §2.8, §2.18이 미들박스의 한 종류로 설명하고, 방식이 독점 기술이라고 적었다. RFC 7098(Informational)은 "layer 3/4 load balancers"와 "layer 7 reverse proxy"를 관용 표현으로 쓴다 | "To date these techniques are proprietary" (RFC 3234 §2.8) / "commonly known as layer 3/4 load balancers" (RFC 7098 §1) | https://www.rfc-editor.org/rfc/rfc3234 · https://www.rfc-editor.org/rfc/rfc7098 |
| 7c | 헬스 체크에 표준 정의가 있는가 | 정의 없음 | RFC Index 제목에 "health check"가 없다. RFC 3234 §2.8은 failover만 언급한다 | "a sophisticated solution would also be able to handle failover" | https://www.rfc-editor.org/rfc/rfc3234 |

## 대본에 줄 시사점

- **L2 스위치**: IEEE의 표준 용어는 "bridge"다. "스위치는 표준 용어로 브리지예요" 정도로 말하면 정확하다.
- **L4/L7 스위치·로드 밸런서·헬스 체크**: 표준 용어가 아니라 업계 관용어다. "흔히 ~라고 부른다"처럼 완화해서 말해야 한다. RFC 3234도 로드 밸런서 기법을 독점 기술이라고 적었다.
- **플러딩(목적지를 모르면 모든 포트로)**: 정설이지만 이번 조사에서 표준 원문으로 확인하지 못했다. 필요하면 IEEE GET Program에 로그인해 802.1Q-2022 8.8절(Filtering Database) 본문을 직접 확인한다.
- **AP**: 현행 802.11-2024 문구는 "distribution system services"다. 화면에 정의를 인용하면 이 문구를 쓴다.
- **라우터**: RFC 1812에 "router is …" 꼴의 한 문장 정의는 없다. §1의 "network layer forwarding function"과 §2.2.3을 근거로 쓴다.

## 그릴링에서 정한 것 (2026-12-21)

1라운드(Q1~Q9)와 2라운드(Q10~Q14)를 모두 추천안대로 정했다.

- **계층 번호**(Q1): 장비 이름의 숫자는 OSI 참조 모델(ITU-T X.200) 계층 번호라고 밝히고, 이 편에서는 OSI 계층 이름만 쓴다. TCP/IP 4계층과의 대응은 공식 근거가 없어 말하지 않는다.
- **표준 정의가 없는 말**(Q4): L7·L4·L3 스위치, 로드밸런서, 헬스 체크는 "흔히 부르는 이름"으로 소개한다(7a~7c).
- **플러딩**(Q10): 802.1Q 본문은 열지 못했지만 IEEE 802.1 작업반 문서로 확인했다(아래 "플러딩 추가 확인"). 사용자 결정(2026-12-21)으로 l2 장면에 넣는다. 나레이션은 "모르는 주소면 기본적으로 다른 포트로 모두 보내요"로 완화하고, 허브(모든 포트로)와 대비한다.
- **NIC**(Q11): 계층을 단정하지 않는다. "컴퓨터를 네트워크에 연결하는 부품, 맥 주소가 여기 들어 있다"(6a·6b).
- **AP**(Q12): "무선 장치들을 유선 네트워크에 이어 주는 장치, 데이터 링크 계층의 일도 한다"(5a·5b). 책처럼 물리 계층 장비로만 분류하지 않는다.
- **허브**(Q6): "여러 장치를 잇는 리피터를 흔히 허브라고 부른다"(4c).
- **라우터**: RFC 1812 §1 "네트워크 계층의 전달 기능을 하는 장치"(2).
- **헬스 체크 실험**(Q2·Q13·Q14): localhost의 서버 A(3001)·B(3002)와 함수로 만든 분배기 `send()`. B를 끄기 전 `A` `B`, 끈 뒤 `A` `A`(2026-12-21, macOS · Node v24.11.1에서 3번 실행해 매번 같음). 코드 35줄을 probe_servers · probe_check · probe_run 세 장면으로 나눈다. "실제 로드밸런서는 클라이언트와 서버 사이에서 이 일을 한다"는 메모를 붙인다.

## 플러딩 추가 확인 (2026-12-21, 802.1Q 본문 대신)

IEEE 계정 가입이 안 돼 802.1Q-2022 본문은 끝내 열지 못했다. 대신 IEEE 802.1 작업반이 공개한 문서 두 개에서 같은 내용을 확인했다. 둘 다 정식 표준이 아니라 작업반 문서다.

| 문서 | 내용 | 짧은 인용 | URL |
|---|---|---|---|
| P802.1aq/D1.5 수정 제안 본문(802.1Q 13절, 2009-05-12) | 목적지를 아직 학습하지 못한 프레임은 연결된 쪽으로 모두 복사돼 나간다 | "whose destination has not been learned … is copied to each of the connected subtrees" | https://www.ieee802.org/1/files/public/docs2009/aq-seaman-merged-spanning-tree-protocols-0509.pdf |
| 같은 문서 13.19 | 학습 정보를 지우면 목적지를 모르는 프레임의 플러딩이 늘어난다 | "more flooding of frames with unknown destination addresses" | 같은 PDF |
| IEEE 802.1 작업반 발표 "RPR and 802.1D Bridging Issues"(Yong Kim, 2001-05-15) | 802.1D 브리지는 MAC 주소를 학습하고, 모르는 유니캐스트는 플러딩한다 | "Broadcast (Flood) unknown [to local bridge] unicast" | https://www.ieee802.org/1/files/public/docs2001/yk_bridge_02.pdf |

판정: **맞음(작업반 문서 근거)**. 화면 · 나레이션은 "모르는 주소면 기본적으로 다른 포트로 모두 보내요"처럼 완화한다.

## 최신 자료 재검토 (2026-12-21, 스펙 작성 뒤)

| 주장 | 판정 | 근거 | 영상 반영 |
|---|---|---|---|
| 허브(리피터)는 지금도 쓰는 장비처럼 말해도 된다 | **보완 필요** | IEEE 802.3 작업반 문서: Clause 9 · 13 리피터 앞에 "This repeater is not recommended for new installations", 2011년 9월부터 유지 보수 중단. 공유 매체 · 리피터 전반이 같은 상태(작업반 코멘트, 표준 본문 미열람) | l1 화면 메모 "IEEE 802.3은 리피터를 새로 설치하는 데 권장하지 않아요"(나레이션 없음) |
| NIC에 MAC 주소가 들어 있다 | **완화 필요** | IEEE 802.11bh-2024(무작위로 바뀌는 MAC 주소로 동작하기), RFC 9797(2025): 무선 장치는 연결할 때마다 MAC 주소를 무작위로 바꿀 수 있다 | "기본 맥 주소가 여기 들어 있어요" |
| X.200 · RFC 1812 · 802.1Q-2022 · 802.11-2024가 현행이다 | 맞음 | ITU 페이지 "In force", RFC 1812는 대체되지 않음(갱신 RFC만 있음), 802.1Q-2022 · 802.11-2024가 현행판 | 그대로 |
| L7 · L4 · L3 스위치 · 로드밸런서 · 헬스 체크에 표준 정의가 없다 | 맞음 | 재검색에서도 새 RFC · IEEE 정의 없음 | 그대로 |

- https://www.ieee802.org/3/bh/comments/P802d3_802d3_bh_D3p0_All_Clause.pdf
- https://www.ieee802.org/3/maint/requests/maint_1066.pdf
- https://standards.ieee.org/ieee/802.11bh/10525/
- https://www.rfc-editor.org/rfc/rfc9797.html
