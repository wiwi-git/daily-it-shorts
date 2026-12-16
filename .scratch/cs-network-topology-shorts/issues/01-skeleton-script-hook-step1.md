# 01: 프로젝트 골격 + 대본 전체 + 사실 확인 + 도입·STEP 1(hook · throughput · latency)

**What to build:** 가장 최근 CS 자바스크립트 영상(`cs-spring-security-shorts` 또는 `cs-jwt-shorts`)의 음성 생성·빌드 스크립트(`N.load(speed=1.2)`, TTS `+34%`)를 복사해 `cs-network-topology-shorts`를 만든다. 브랜드 `네트워크 <em>토폴로지</em> 정리`, pill `CS · 네트워크`, 진행 표시 5칸(throughput·latency→1, model→2, bus~mesh→3, compare→4, bottleneck→5). 12장면 대본 전체를 쓰고 음성으로 길이를 확인한다. 처리량·대역폭·지연 시간·토폴로지 5종·병목의 정의를 신뢰할 수 있는 자료로 확인해 research.md에 남긴다. hook · throughput · latency를 화면까지 완성하고 나머지는 자리표시로 둔다.

**Blocked by:** None (can start immediately)

**Status:** resolved

- [x] 디자인 토큰·글꼴·모션은 그대로다
- [x] throughput `80 Mbps`, latency 편도 10 ms / 왕복 20 ms가 `jsrun`으로 실행·대조되고, 기대 결과를 틀리게 바꾸면 빌드가 멈춘다
- [x] throughput에 대역폭/처리량 `.vs` 카드, latency에 A→S→R→서버 경로 그림과 영향 요인 칩(매체·거리 · 패킷 크기 · 라우터 처리 · 혼잡 대기)이 있다
- [x] 대본이 `docs/glossary/network.md` 표기를 따르고 처리량과 대역폭을 섞어 쓰지 않는다
- [x] 편 번호·다른 편 언급·다음 편 예고가 없다
- [x] 대본 전체가 3분 이하, 코드 한 줄 33자 이하
