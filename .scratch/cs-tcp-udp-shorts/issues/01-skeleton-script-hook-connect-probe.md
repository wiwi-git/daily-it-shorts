# 01: 프로젝트 골격 + 대본 전체 + 도입 · 연결 장면(hook · connect · probe · probe_run)

**What to build:** 바로 앞 네트워크 편(`cs-tcpip-layers-shorts`)의 음성 생성 · 빌드 구조(`N.load(speed=1.2)`, TTS `+34%`)를 복사해 `cs-tcp-udp-shorts`를 만든다. 브랜드 `TCP와 <em>UDP</em> 정리`, pill `CS · 네트워크`, 진행 표시 5칸(connect · probe · probe_run → 1, order · retransmit → 2, flow → 3, header → 4, usage · more · compare → 5). 스펙의 12장면 대본 전체를 `script.json`에 쓰고 음성으로 길이를 확인한다.
hook(150px 제목 + 칩)과 connect(TCP `연결 맺기 → 데이터 → 연결 끊기` / UDP `데이터` 시간축 그림)를 완성한다. probe는 스펙의 닫힌 포트 실험 코드를 빌드가 실제로 실행해 `UDP: 보냄` / `TCP: ECONNREFUSED`와 대조하고, 실행 전에 9999번 포트가 닫혀 있는지 확인한다. probe_run은 결과와 해석. 코드와 결과가 한 장면에 들어가면 probe와 합친다.
화면 숫자(UDP 헤더 8 · TCP 헤더 최소 20 · 포트 9999 · 53 · 80 · `ACK 101` · `ACK 301`)를 빌드 상수에서 넣고 대본 숫자 단어와 대조하는 장치도 이 티켓에서 만든다. 나머지 장면은 자리표시로 둔다.

**Blocked by:** None (can start immediately)

**Status:** resolved

- [x] 디자인 토큰 · 글꼴 · 화면 구성 · 모션은 앞 편 그대로다
- [x] 대본이 `docs/glossary/network.md` 표기를 따르고, 내용은 RFC 9293 · 768 · 7766 기준이다(research.md)
- [x] probe 출력이 기대와 다르거나 9999번 포트가 열려 있으면 빌드가 멈춘다. 코드 줄은 33자 이하이고 숨긴 코드가 없다
- [x] 화면 숫자가 대본 숫자 단어와 다르면 빌드가 멈춘다(대본 숫자 하나를 바꿔 실제로 멈추는지 확인)
- [x] SYN · FIN 등 연결 과정 세부, 편 번호, 다른 편 언급, 다음 편 예고가 없다
- [x] 음성 전체 길이 3분 이하
