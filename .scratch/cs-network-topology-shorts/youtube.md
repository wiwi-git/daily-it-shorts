# 유튜브 업로드: CS 네트워크 토폴로지

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈". 꺾쇠(`< >`) 없음.

## 제목

```
CS: 네트워크 토폴로지 | 처리량·대역폭 · 지연 시간 · 버스·스타·트리·링·메시 · 병목 #shorts
```

## 설명

```
CS, 네트워크 토폴로지! 네트워크 성능을 재는 처리량과 지연 시간, 노드와 링크를 잇는 다섯 가지 모양(버스 · 스타 · 트리 · 링 · 메시), 그리고 병목까지 정리해요. 어디가 고장 나면 무엇이 끊기는지 Node.js 코드로 직접 실험해 봐요.

📌 오늘 배우는 것
0. 토폴로지 = 노드와 링크가 어떤 모양으로 이어졌는지
1. 처리량 = 단위 시간에 실제로 보낸 데이터 양(bps). 100MB를 10초에 보내면 80Mbps
   대역폭 = 링크가 낼 수 있는 최대치. 대역폭이 100Mbps여도 처리량은 80Mbps일 수 있음
   지연 시간 = 데이터가 한쪽에서 다른 쪽까지 가는 데 걸리는 시간. 구간 지연을 더하면 편도 10ms, 왕복 20ms
   매체·거리, 패킷 크기, 라우터 처리, 혼잡할 때의 대기가 지연을 늘림
2. canReach 함수: 고장 난 노드나 링크를 빼고 출발 노드에서 도착 노드에 닿는지 확인
3. 버스형: 회선 하나를 함께 씀 → 기본적으로 한 번에 하나만, 동시에 보내면 충돌. 회선이 끊기면 통신이 끊김
   스타형: 가운데 스위치에 연결 → 끝 노드 고장은 괜찮지만 중앙이 고장 나면 전체가 끊김
   트리형: 위아래로 가지 → 상위 노드가 고장 나면 아래 가지 전체가 끊김
   링형: 기본적으로 한 방향으로 돔 → 노드 하나 고장에 끊김 (이중 링이면 반대 방향으로 우회)
   메시형: 모두 직접 연결 → 고장에 강하지만 링크 n(n-1)/2개, 노드 5개면 10개
4. 비교: 링크 수 버스 4 · 스타 5 · 트리 4 · 링 5 · 메시 10. 대체로 링크가 많을수록 비싸지만 고장에 강함
5. 병목 = 경로에서 가장 좁은 구간. 1000 · 100 · 1000Mbps 경로의 처리량은 100Mbps를 넘지 못함

✅ 영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1)
📚 근거: Kurose·Ross 컴퓨터 네트워킹(종단 간 처리량) · Cisco FDDI 문서(이중 링) · IEEE · TechTarget(대역폭과 처리량)

#CS #네트워크 #토폴로지 #자바스크립트 #javascript #shorts
```

## 썸네일

`output/cs-network-topology-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-network-topology-shorts-thumb.png" "file://$PWD/cs-network-topology-shorts/thumbnail.html"
```
