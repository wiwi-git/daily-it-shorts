# 사실 확인: CS — 네트워크 분류와 명령어

2026-12-17 기획 단계에서 대본 초안의 사실을 확인했다. 명령어는 이 컴퓨터(macOS)의 man 페이지와 실제 실행 결과,
윈도우 명령은 Microsoft 문서, 네트워크 분류는 IEEE·TechTarget 등 여러 자료가 일치하는 내용만 근거로 썼다.

## 결과 요약

| 대본 내용 | 판정 | 근거 | 반영 |
|---|---|---|---|
| LAN = 건물·집·사무실, MAN = 도시, WAN = 나라·대륙(인터넷) | 맞음 | 여러 자료가 크기 순서(LAN < MAN < WAN)와 범위(건물·캠퍼스 / 도시 / 주·국가·대륙)에 일치. 거리 수치는 자료마다 다름. 경계는 상대적이라는 설명(TechTarget) | 거리 수치(km)는 말하지 않는다 |
| 대체로 좁을수록 빠르고 혼잡이 적다 | 경향 | 교재 수준의 일반론. 예외가 있음 | "대체로"로 완화 |
| `ping`은 ICMP 에코 요청을 보내 응답을 받는다 | 맞음 | `man ping`: ICMP ECHO_REQUEST로 ECHO_RESPONSE를 이끌어 낸다 | 그대로 |
| ICMP를 막은 서버는 살아 있어도 응답하지 않을 수 있다 | 맞음 | 방화벽 일반론. traceroute에서도 응답하지 않는 홉은 `*`(아래) | "할 수 있어요"로 완화 |
| `netstat`은 연결과 열린 포트를 보여 준다. `LISTEN` = 연결 대기, `ESTABLISHED` = 연결됨 | 맞음 | `man netstat`: 프로토콜별 활성 소켓 목록과 상태. 2026-12-17 Node 서버로 실행해 확인(아래) | 그대로 |
| 접속하면 `ESTABLISHED` 줄이 생긴다 | 보완 | 같은 컴퓨터 안 접속이면 서버 쪽·클라이언트 쪽 **두 줄**이 생긴다(실행 확인) | 대본에 "두 줄"을 넣는다 |
| `nslookup`은 DNS 서버에 도메인의 주소를 묻는다 | 맞음 | `man nslookup`: 인터넷 도메인 네임 서버에 질의하는 프로그램 | 그대로 |
| `traceroute`는 거쳐 가는 홉과 홉마다의 지연 시간을 보여 준다 | 맞음 | `man traceroute`: 경로의 각 게이트웨이에서 ICMP TIME_EXCEEDED 응답을 이끌어 낸다 | 원리(TTL)는 말하지 않는다(그릴링 Q10) |
| 윈도우는 `tracert` | 맞음 | Microsoft Learn `tracert`. 윈도우는 ICMP 에코, macOS·리눅스 `traceroute`는 기본 UDP(Wikipedia) — 그래서 원리를 빼기로 함 | 메모로만 |
| 윈도우 `ping`은 횟수를 `-n`으로 준다 | 맞음 | Microsoft Learn `ping`: `-n <count>`로 보낼 에코 요청 수, 기본 4 | 메모 표기 `ping -n 3`. 2026-12-17 Microsoft Learn `ping` 문서로 확인(`-n` 횟수, 기본 4) |
| `*`는 시간 안에 응답이 없는 홉 | 맞음 | `man traceroute`: 시간 안에 응답이 없으면 `*`. Microsoft Learn: 만료 메시지를 돌려주지 않는 라우터는 별표 | 대본에 한 줄 |
| 1번 홉 = 우리 집 공유기 | 맞음(이 캡처에서) | 2026-12-17 1번 홉 주소가 기본 게이트웨이와 같고 사설 주소임을 확인 | 그대로 |
| 문제가 생기면 nslookup → ping → traceroute | 관례 | 정해진 표준 절차가 아님 | "예를 들면"으로 완화 |

## 캡처 (2026-12-17, macOS)

`cs-network-commands-shorts/capture.py`로 저장. 공인 주소는 example.com의 주소를 빼고 `●●●`로 가렸다.

- `ping -c 3 example.com`: 3개 보내 3개 받음, 손실 0.0%, `min/avg/max/stddev = 13.767/14.658/15.228/0.638 ms` → 나레이션 "평균 왕복 약 십사 점 칠 밀리초"
- `nslookup example.com`: 주소 2개(`172.66.147.243`, `104.20.23.154`) → "주소가 두 개"
- `traceroute -n -q 1 -w 1 -m 15 example.com`: 1번 홉 `192.168.0.1`(공유기), 2번 홉 `*`, 3~7번 가림, **8번 홉**에서 `104.20.23.154` 도착 → "여덟 번째 홉에서 도착", "별표는 응답하지 않은 홉"
- 홉 3(7.382 ms)보다 홉 4(4.323 ms)가 짧다. 홉마다 따로 잰 값이라 생기는 일이므로, "갈수록 늘어난다"처럼 단조 증가를 말하지 않는다

## netstat 실행 확인 (2026-12-17, Node 서버)

`127.0.0.1`의 3000번 포트에 서버를 띄우고 `netstat -an -p tcp`를 보면 `127.0.0.1.3000 *.* LISTEN` 한 줄, 접속 뒤에는
`ESTABLISHED` 두 줄(`127.0.0.1.3000 ↔ 127.0.0.1.<임시 포트>`)이 생긴다. 같은 포트 번호를 쓰는 **다른 기기와의 연결**
(`TIME_WAIT` 등)도 `grep 3000`에 섞여 나왔다 → 구현 때 겹치지 않는 포트와 필터를 고른다(스펙 참고).

## 출처

- `man ping`, `man traceroute`, `man netstat`, `man nslookup` (macOS)
- [Microsoft Learn — tracert](https://learn.microsoft.com/windows-server/administration/windows-commands/tracert)
- [Microsoft Support — How to use TRACERT](https://support.microsoft.com/kb/162326)
- [Wikipedia — Traceroute](https://en.wikipedia.org/wiki/Traceroute)
- [IEEE TechNav — Metropolitan area networks](https://technav.ieee.org/topic/metropolitan-area-networks/)
- [TechTarget — Metropolitan area network (MAN)](https://www.techtarget.com/it-infrastructure/definition/metropolitan-area-network-MAN)
- [Emory CS — Network types](https://www.cs.emory.edu/~cheung/Courses/455/Syllabus/1-intro/netw-types5.html)
- [FS Community — LAN vs MAN vs WAN](https://community.fs.com/blog/lan-vs-man-vs-wan-whats-the-difference.html)
- [Microsoft Learn — ping](https://learn.microsoft.com/windows-server/administration/windows-commands/ping)
