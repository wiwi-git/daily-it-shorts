# 01: 프로젝트 골격 + 대본 전체 + 도입 · 계층 번호 · 처리 범위(hook · osi · range)

**What to build:** 바로 앞 편 `cs-handshake-shorts`의 음성 생성 · 빌드 구조(`N.load(speed=1.2)`, TTS `+34%`)를 복사해 `cs-network-devices-shorts`를 만든다. 브랜드 `네트워크 <em>장비</em> 정리`, pill `CS · 네트워크`, 진행 표시 5칸(osi · range → 1, l7 · l4 → 2, health · probe_servers · probe_check · probe_run → 3, l3 · l2 → 4, l1 → 5). 스펙의 13장면 대본 전체를 `script.json`에 쓰고 음성으로 길이를 확인한다. 3분에 가까우면 range를 osi에 합치고 l1 · l3 문장부터 줄인다(스펙의 대본 표도 함께 고친다).
hook(150px 제목 + 칩 L7 · L4 · L3 · L2 · L1), osi(7칸 막대 + 출처 `ITU-T X.200` + 읽는 정보 MAC 주소 · IP 주소 · 포트 · HTTP 내용), range(처리 범위 계단 그림 + "거꾸로는 안 돼요")를 완성한다.
화면 숫자(X.200 · RFC 1812 · 포트 3001 · 3002)를 빌드 상수에서 넣고 대본 숫자 단어와 대조하는 장치도 이 티켓에서 만든다. 나머지 장면은 자리표시로 둔다.

**Blocked by:** None (can start immediately)

**Status:** resolved

- [x] 디자인 토큰 · 글꼴 · 화면 구성 · 모션은 앞 편 그대로다
- [x] 계층 이름은 OSI 이름만 쓰고 TCP/IP 4계층과의 대응은 말하지 않는다
- [x] 화면 숫자가 대본 숫자 단어와 다르면 빌드가 멈춘다(대본 숫자 하나를 바꿔 실제로 멈추는지 확인)
- [x] 편 번호, 다른 편 언급, 다음 편 예고가 없다
- [x] 음성 전체 길이 3분 이하

## Comments

- 2026-12-21: 13장면 유지(음성 합계 169.5초, 빌드 전체 175.26초 = 2분 55초로 3분 이하라 range를 osi에 합치지 않음). 숫자 대조는 대본 "삼천일"을 "삼천삼"으로 바꿔 멈추는 것을 확인. verify(--no-render) 통과: check 오류 0, 자막 공백 0초, osi · range 휴대폰 폭 확인.
