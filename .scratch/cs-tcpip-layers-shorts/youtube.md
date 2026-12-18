# 유튜브 업로드: CS TCP/IP 4계층

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈". 꺾쇠(`< >`) 없음.

## 제목

```
CS: TCP/IP 4계층 | 애플리케이션·전송·인터넷·링크 · 캡슐화 #shorts
```

## 설명

```
CS, TCP/IP 4계층! 인터넷 표준 문서 RFC 1122가 나눈 네 계층과 계층별 프로토콜, 데이터를 보낼 때 헤더가 붙고 받을 때 떨어지는 과정을 그림으로 정리해요.

📌 오늘 배우는 것
1. 네 계층: 애플리케이션 · 전송 · 인터넷 · 링크. 각 계층은 바로 아래 계층의 기능을 쓰고, 한 계층을 바꿔도 나머지는 그대로
2. 애플리케이션 = 사용자에게 서비스 (HTTP · DNS · SSH · FTP · SMTP)
3. 전송 = 포트 번호로 받을 프로그램까지 (TCP: 연결 · 순서 · 도착 보장 / UDP: 연결 없이 빠르게)
4. 인터넷 = IP 주소로 목적지 컴퓨터까지 (IP · ICMP) / 링크 = MAC 주소로 바로 옆 장비까지 (이더넷 · 와이파이)
5. 캡슐화: 보낼 때 계층마다 헤더가 붙음. 37바이트 HTTP 메시지 → TCP 20 → 57 → IP 20 → 77 → 이더넷 14 + 트레일러 4 → 95바이트 (옵션 없는 최소 헤더)
6. 비캡슐화: 받을 때 아래부터 MAC · IP · 포트를 확인하며 헤더를 뗌
7. 데이터 단위 이름 (RFC 1122): 세그먼트(UDP는 사용자 데이터그램) · IP 데이터그램(흔히 패킷) · 프레임

✅ 화면의 주소는 문서용으로 예약된 예시 주소예요 (RFC 5737 · RFC 7042)
📚 근거: RFC 1122 · RFC 9293(TCP) · RFC 791(IP) · RFC 768(UDP) · RFC 894 · RFC 9112(HTTP/1.1)

#CS #네트워크 #TCPIP #캡슐화 #shorts
```

## 썸네일

`output/cs-tcpip-layers-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-tcpip-layers-shorts-thumb.png" "file://$PWD/cs-tcpip-layers-shorts/thumbnail.html"
```
