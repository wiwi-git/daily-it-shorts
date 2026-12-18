# 01: 프로젝트 골격 + 대본 전체 + 도입·계층 구조(hook · layers)

**What to build:** 바로 앞 네트워크 편(`cs-network-commands-shorts`)의 음성 생성·빌드 스크립트(`N.load(speed=1.2)`, TTS `+34%`)를 복사해 `cs-tcpip-layers-shorts`를 만든다. 브랜드 `TCP/IP <em>4계층</em> 정리`, pill `CS · 네트워크`, 진행 표시 5칸(layers→1, app·transport→2, internet·link→3, encap→4, decap·pdu→5). 스펙의 10장면 대본 전체를 `script.json`에 쓰고 음성으로 길이를 확인한다. hook과 layers(4층 쌓기 그림, 층마다 역할, 와이파이 ↔ 유선 교체)를 완성하고, 나머지는 자리표시로 둔다. 바이트 수 계산(37·57·77·95)과 대본 숫자 대조도 이 티켓에서 만든다.

**Blocked by:** None (can start immediately)

**Status:** resolved

- [x] 디자인 토큰·글꼴·화면 구성·모션은 앞 편 그대로다. 실행 코드 장면은 없다
- [x] 대본이 `docs/glossary/network.md` 표기를 따르고, 용어는 RFC 1122 기준이다(OSI 대응·ARP·"물리 = 비트" 없음)
- [x] 바이트 수가 대본 숫자와 다르면 빌드가 멈춘다
- [x] 편 번호·다른 편 언급·다음 편 예고가 없다
- [x] 음성 전체 길이 3분 이하
