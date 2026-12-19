# 유튜브 업로드: CS TCP 핸드셰이크

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈". 꺾쇠(`< >`) 없음.

## 제목

```
CS: TCP 핸드셰이크 | SYN · ACK · FIN · 3-way · 4-way · TIME-WAIT #shorts
```

## 설명

```
CS, TCP 핸드셰이크! TCP가 연결을 맺을 때 세 번, 끊을 때 네 번 주고받는 이유와 TIME-WAIT를 정리해요. 표준 문서 RFC 9293을 근거로 했어요.

📌 오늘 배우는 것
1. 제어 플래그: SYN 연결 요청 · ACK 확인 응답 · FIN 연결 종료
2. 3-웨이 핸드셰이크: SYN(seq=100) → SYN+ACK(seq=300, ack=101) → ACK(ack=301), 양쪽 상태가 ESTABLISHED로
3. 왜 세 번?: 양쪽이 각자 시작 번호를 확인받는 네 단계 중 가운데 둘을 합쳐서. 늦게 도착한 옛 연결 요청을 가려내기 위해서도
4. 연결 끊기: FIN → ACK → FIN → ACK (흔히 4-웨이 핸드셰이크). FIN-WAIT-1 · FIN-WAIT-2 · CLOSE-WAIT · LAST-ACK
5. 왜 네 번?: TCP는 양방향이라 방향마다 따로 닫음. ACK와 FIN 사이에 남은 데이터를 보낼 수 있음
6. TIME-WAIT: 먼저 끊은 쪽이 2 × MSL 동안 대기 (RFC의 MSL은 2분, 실제 시간은 운영체제마다 다름)
7. 기다리는 이유: 마지막 ACK가 사라졌을 때 다시 답하기, 옛 세그먼트가 새 연결에 섞이지 않게
8. 직접 확인: Node.js로 클라이언트가 먼저 끊고 netstat으로 TIME_WAIT 확인

✅ 영상 속 예제는 실제로 실행해서 확인한 결과예요 (Node.js v24.11.1, macOS)
✅ 시작 번호 100 · 300은 RFC 9293 그림의 예시 값이에요 (실제로는 예측하기 어려운 값)
📚 근거: RFC 9293(TCP)

#CS #네트워크 #TCP #핸드셰이크 #shorts
```

## 썸네일

`output/cs-handshake-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-handshake-shorts-thumb.png" "file://$PWD/cs-handshake-shorts/thumbnail.html"
```
