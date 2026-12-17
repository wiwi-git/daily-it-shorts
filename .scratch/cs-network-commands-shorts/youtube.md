# 유튜브 업로드: CS 네트워크 분류와 명령어

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈". 꺾쇠(`< >`) 없음.

## 제목

```
CS: 네트워크 분류와 명령어 | LAN·MAN·WAN · ping · netstat · nslookup · traceroute #shorts
```

## 설명

```
CS, 네트워크 분류와 명령어! 네트워크를 범위로 나누는 LAN · MAN · WAN, 그리고 코드에는 문제가 없는데 데이터가 안 올 때 네트워크 상태를 확인하는 명령어 네 개를 실제 실행 결과로 정리해요.

📌 오늘 배우는 것
1. LAN = 집·사무실·같은 건물 / MAN = 도시 / WAN = 나라·대륙(인터넷). 대체로 좁을수록 빠르고 혼잡이 적음
2. ping = ICMP로 신호를 보내 닿는지와 왕복 지연 시간 확인. example.com에 3번 → 3번 응답, 손실 0%, 평균 약 14.7ms
   ICMP를 막은 서버는 살아 있어도 응답하지 않을 수 있음 · 윈도우는 ping -n 3
3. netstat = 내 컴퓨터의 연결과 열린 포트. 서버를 띄우면 LISTEN(연결 대기), 접속하면 ESTABLISHED(연결됨)가 서버 쪽·접속한 쪽 두 줄
4. nslookup = DNS에 도메인의 IP 주소를 물음. example.com은 주소가 2개
5. traceroute = 거쳐 가는 홉과 홉마다의 지연 시간. 1번 홉은 공유기(LAN), 그 뒤 바깥(WAN), 8번째 홉에서 도착. * = 시간 안에 응답하지 않은 홉 · 윈도우는 tracert
6. 문제가 생기면 예를 들어 nslookup → ping → traceroute 순서로, 내 서버의 포트는 netstat으로

✅ ping · nslookup · traceroute는 2026-12-17 macOS에서 실제로 실행한 결과예요 (내 네트워크의 공인 주소는 가렸어요). netstat은 Node.js 서버를 띄워 직접 실행했어요 (Node.js v24.11.1)
📚 근거: macOS man 페이지(ping · netstat · nslookup · traceroute) · Microsoft Learn(tracert · ping) · IEEE · TechTarget(MAN)

#CS #네트워크 #ping #traceroute #nslookup #netstat #shorts
```

## 썸네일

`output/cs-network-commands-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-network-commands-shorts-thumb.png" "file://$PWD/cs-network-commands-shorts/thumbnail.html"
```
