# 01: 프로젝트 골격 + 대본 전체 + 사실 확인 + 도입·STEP 1(hook · parts · decode)

**What to build:** `cs-httponly-shorts`의 음성 생성·빌드 스크립트(`N.load(speed=1.2)`, TTS `+34%`)를 복사해 `cs-jwt-shorts`를 만든다. 브랜드 `<em>JWT</em> 정리`, pill `CS · 웹 보안`, 진행 표시 5칸(parts·decode→1, sign→2, verify·exp→3, session→4, trap→5). 9장면 대본 전체를 쓰고 음성으로 길이를 확인한다. RFC 7519·7515·7518·8725와 OWASP 원문으로 사실을 확인해 research.md에 남긴다. hook · parts · decode를 화면까지 완성하고 나머지는 자리표시로 둔다.

**Blocked by:** None (can start immediately)

**Status:** resolved

- [x] 디자인 토큰·글꼴·모션은 그대로다
- [x] decode 예제가 `jsrun`으로 실행·대조되고, 기대 결과를 틀리게 바꾸면 빌드가 멈춘다
- [x] 대본이 `docs/glossary/web.md` 표기(JWT, 클레임, 서명, Base64url)를 따르고 "JWT 토큰", "암호화된 토큰"을 쓰지 않는다
- [x] 편 번호·이전 편 언급·다음 편 예고가 없다
- [x] 사실 확인 항목(spec "사실 표현 주의")을 research.md에 남기고 대본에 반영했다
- [x] 대본 전체가 3분 이하, 코드 한 줄 33자 이하
