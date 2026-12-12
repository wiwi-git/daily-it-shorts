# 보고: CS SOLID 원칙 (2026-12-12)

- 결과: `output/cs-solid-shorts.mp4` 1080×1920, 오디오 있음, **2:42**, 12장면. 썸네일 `output/cs-solid-shorts-thumb.png`
- 검증: hyperframes check 오류 0건, 자막 공백 0초, 예제 11개(화면 10 + 직사각형 20 대조 1) 실행·대조, 장면 시트 확인
- 사실 확인(research.md): Martin 2000 논문 · Feathers 2004년 무렵 · Meyer 1988(OCP) · Liskov 1987(LSP) · ISP 원문 · DI는 DIP를 지키는 방법 중 하나(Fowler 2004)
- 자체 검토로 고친 것: LSP의 "직사각형은 20"을 실제 실행으로 대조하도록 추가, 실제 브랜드(카카오페이) 대신 계좌이체, 정리 장면 TTS 단어 경계 오류("하나. 개") 수정, 자막과 겹치는 장면 분할(srp · isp · dip)
- hyperframes check가 놓친 겹침(srp-good · dip-bad 결과 상자)을 장면 시트로 찾아 고쳤다
