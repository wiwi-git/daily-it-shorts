# 01: 프로젝트 골격 + 대본 전체 + 용어집 + 도입 · 플래그 · 연결 맺기(hook · flags · open · why3)

**What to build:** 바로 앞 편 `cs-tcp-udp-shorts`의 음성 생성 · 빌드 구조(`N.load(speed=1.2)`, TTS `+34%`)를 복사해 `cs-handshake-shorts`를 만든다. 브랜드 `TCP <em>핸드셰이크</em> 정리`, pill `CS · 네트워크`, 진행 표시 5칸(flags → 1, open · why3 → 2, close · why4 → 3, timewait · reason → 4, probe · probe_run → 5). 스펙의 11장면 대본 전체를 `script.json`에 쓰고 음성으로 길이를 확인한다.
`docs/glossary/network.md`에 스펙의 용어(핸드셰이크 · 3-웨이 · 4-웨이(흔히 부르는 이름) · 제어 플래그 · SYN · FIN · 초기 시퀀스 번호 · 연결 상태 · MSL · TIME-WAIT)를 추가한다.
hook(150px 제목 + 칩), flags(재정의 두 줄 + 플래그 카드 셋), open(시퀀스 다이어그램, RFC Figure 6 숫자, 상태 라벨), why3(네 단계 → ②③ 합침)를 완성한다.
화면 숫자(RFC 9293 · seq 100 · 300 · ack 101 · 301 · 포트 3000 · MSL 2분)를 빌드 상수에서 넣고 대본 숫자 단어와 대조하는 장치도 이 티켓에서 만든다. 나머지 장면은 자리표시로 둔다.

**Blocked by:** None (can start immediately)

**Status:** resolved

- [x] 디자인 토큰 · 글꼴 · 화면 구성 · 모션은 앞 편 그대로다
- [x] ack 값은 `시작 번호 + 1`로 계산해서 넣는다
- [x] 화면 숫자가 대본 숫자 단어와 다르면 빌드가 멈춘다(대본 숫자 하나를 바꿔 실제로 멈추는지 확인)
- [x] 편 번호, 다른 편 언급, 다음 편 예고가 없다
- [x] 음성 전체 길이 3분 이하
