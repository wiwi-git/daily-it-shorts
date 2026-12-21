# 유튜브 업로드: CS 네트워크 장비

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈". 꺾쇠(`< >`) 없음.

## 제목

```
CS: 네트워크 장비 | L2 · L3 · L4 · L7 스위치 · 라우터 · 로드밸런서 · 헬스 체크 #shorts
```

## 설명

```
CS, 네트워크 장비! L2 스위치, L3 스위치처럼 장비 이름에 붙는 숫자의 뜻과 계층별 장비를 정리해요. 국제 표준 ITU-T X.200, RFC, IEEE 표준을 근거로 했어요.

📌 오늘 배우는 것
1. 계층 번호: L 뒤의 숫자는 OSI 참조 모델의 계층 번호 (1 물리 ~ 7 응용)
2. 장비가 읽는 정보: L2 MAC 주소 · L3 IP 주소 · L4 포트 · L7 HTTP 내용
3. 처리 범위: 높은 계층 장비는 아래 계층의 일도 함. 거꾸로는 안 됨
4. L7 스위치: URL 경로 · 헤더 · 쿠키까지 보고 서버를 고름 (흔히 로드밸런서)
5. L4 스위치: IP 주소와 포트까지만 보고 나눔
6. 헬스 체크: 주기적으로 확인하고 응답 없는 서버는 분배에서 뺌
7. 직접 확인: Node.js로 서버 두 대를 띄우고 B를 끄면 A만 응답
8. 라우터: IP 주소를 보고 다른 네트워크로 전달 (RFC 1812). L3 스위치는 이 일을 스위치 하드웨어로
9. L2 스위치: 출발지 MAC 주소로 표를 채우고(학습) 필요한 포트로만. 모르는 주소는 다른 포트 모두로. 표준 이름은 브리지
10. 물리 계층: 리피터는 신호를 다시 만들고, 허브는 언제나 다른 포트 모두로. 랜카드 · AP

✅ 영상 속 예제는 실제로 실행해서 확인한 결과예요 (Node.js v24.11.1, macOS)
✅ L7 · L4 · L3 스위치, 로드밸런서, 헬스 체크는 표준 용어가 아니라 흔히 부르는 이름이에요
✅ 그림의 IP · MAC 주소는 문서용 예시 주소예요
📚 근거: ITU-T X.200(OSI 참조 모델), RFC 1812(라우터), IEEE 802.1Q(브리지), IEEE 802.3(리피터), IEEE 802.11(AP)

#CS #네트워크 #스위치 #라우터 #로드밸런서 #shorts
```

## 썸네일

`output/cs-network-devices-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-network-devices-shorts-thumb.png" "file://$PWD/cs-network-devices-shorts/thumbnail.html"
```
