# 02: 연결 끊기 · TIME-WAIT(close · why4 · timewait · reason)

**What to build:** close: open과 같은 형식의 다이어그램, `FIN` → `ACK` → `FIN` → `ACK`, 상태(클라이언트 FIN-WAIT-1 → FIN-WAIT-2 → TIME-WAIT, 서버 CLOSE-WAIT → LAST-ACK → CLOSED), 숫자 없음, 메모 "FIN도 번호를 하나 차지해요", 라벨 "흔히 4-웨이 핸드셰이크".
why4: ②와 ③ 사이에 서버 → 클라이언트 데이터 화살표(초록 점선)와 "방향마다 따로 닫아요" 라벨.
timewait: TIME-WAIT 상자 + 줄어드는 타이머 + `2 × MSL`, MSL 정의와 "RFC 9293: MSL = 2분", 메모 "실제 대기 시간은 운영체제마다 달라요".
reason: ① 마지막 ACK 분실 → FIN 재전송 → 다시 ACK ② 옛 세그먼트가 새 연결에 닿기 전에 사라짐.
애니메이션은 모두 `word_time()`으로 나레이션 단어에 맞춘다.

**Blocked by:** 01

**Status:** resolved

- [x] 색이 영상 전체와 같다(클라이언트 → 서버 파랑 · 서버 → 클라이언트 초록 · 잃어버린 것 빨강 · 상태 보라)
- [x] CLOSING · RST · 운영체제별 시간 · `SO_REUSEADDR`이 화면과 나레이션에 없다
- [x] 바뀌는 순간이 나레이션과 맞는다(스냅샷으로 확인)
