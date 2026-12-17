# 01: 프로젝트 골격 + 대본 전체 + 도입·분류(hook · classify)

**What to build:** 바로 앞 네트워크 편(`cs-network-topology-shorts`)의 음성 생성·빌드 스크립트(`N.load(speed=1.2)`, TTS `+34%`)를 복사해 `cs-network-commands-shorts`를 만든다. 브랜드 `네트워크 <em>명령어</em> 정리`, pill `CS · 네트워크`, 진행 표시 5칸(classify→1, ping→2, netstat→3, nslookup→4, traceroute→5, hook·order·outro는 칸 없음). 스펙의 8장면 대본 전체를 `script.json`에 쓰고 음성으로 길이를 확인한다. hook(150px `.big` `네트워크 <em>분류</em>와 <em>명령어</em>` + 칩)과 classify(LAN ⊂ MAN ⊂ WAN 동심원 그림 + `구분 | 범위 | 속도 · 혼잡` 표)를 화면까지 완성하고, 나머지 장면은 자리표시로 둔다.

**Blocked by:** None (can start immediately)

**Status:** resolved

- [x] 디자인 토큰·글꼴·화면 구성·모션은 앞 편 그대로다
- [x] 대본이 `docs/glossary/network.md` 표기(랜·맨·완, 아이씨엠피, 디엔에스, 홉, 포트)를 따른다
- [x] 분류의 속도·혼잡은 "대체로"로 완화하고, 거리 수치(km)는 말하지 않는다
- [x] 편 번호·다른 편 언급·다음 편 예고가 없다
- [x] 음성 전체 길이가 3분 이하(예상 약 2분)
- [x] 캡처 파일은 다시 만들지 않는다(2026-12-17 캡처를 그대로 쓴다)
