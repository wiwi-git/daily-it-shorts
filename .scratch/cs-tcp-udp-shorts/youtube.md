# 유튜브 업로드: CS TCP와 UDP

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈". 꺾쇠(`< >`) 없음.

## 제목

```
CS: TCP와 UDP | 연결형·비연결형 · 재전송 · 흐름 제어 · 헤더 #shorts
```

## 설명

```
CS, TCP와 UDP! 전송 계층의 두 프로토콜을 연결, 신뢰성, 헤더, 쓰임새로 비교해요. 표준 문서 RFC 9293(TCP)과 RFC 768(UDP)을 근거로 정리했어요.

📌 오늘 배우는 것
1. 연결형 vs 비연결형: TCP는 연결을 맺고 보내고 끊고, UDP는 연결 없이 바로 보냄
2. 직접 확인: 닫힌 포트에 보내면 TCP는 ECONNREFUSED 오류, UDP는 오류 없이 "보냄" (Node.js net · dgram)
3. 순서 보장: TCP는 바이트마다 시퀀스 번호를 매겨 뒤섞여 도착해도 원래 순서로 맞춤
4. 확인 응답과 재전송: ACK는 다음에 받을 번호. 확인 응답이 오지 않으면 다시 보냄. UDP는 다시 보내지 않음
5. 흐름 제어(받는 쪽 보호, 윈도우) vs 혼잡 제어(네트워크 보호)
6. 헤더: UDP 8바이트(포트 · 길이 · 체크섬) / TCP 옵션 없을 때 최소 20바이트(시퀀스 번호 · 확인 응답 번호 · 윈도우 포함)
7. 쓰임새: example.com 접속 때 DNS는 기본적으로 UDP 53, 웹은 TCP 80. 빠짐없이 받아야 하면 TCP, 늦지 않는 게 중요하면 UDP

✅ 영상 속 예제는 실제로 실행해서 확인한 결과예요 (Node.js v24.11.1)
✅ 화면의 IP 주소는 문서용으로 예약된 예시 주소예요 (RFC 5737)
📚 근거: RFC 9293(TCP) · RFC 768(UDP) · RFC 7766(DNS over TCP)

#CS #네트워크 #TCP #UDP #shorts
```

## 썸네일

`output/cs-tcp-udp-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-tcp-udp-shorts-thumb.png" "file://$PWD/cs-tcp-udp-shorts/thumbnail.html"
```
