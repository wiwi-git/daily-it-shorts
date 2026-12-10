# 유튜브 업로드: CS JWT

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈". 꺾쇠(`< >`) 없음.

## 제목

```
CS: JWT | 헤더·페이로드·서명 · Base64url · HS256 · 위조 검증 · exp · 세션 비교 #shorts
```

## 설명

```
CS, JWT! JSON Web Token이 헤더 · 페이로드 · 서명 세 부분으로 어떻게 생겼는지, 서버가 서명으로 위조를 어떻게 알아내는지 Node.js 내장 crypto로 직접 만들어 보며 알아봐요. 만료(exp), 세션 방식과의 차이, 알고리즘 고정과 보관 위치까지 정리해요.

📌 오늘 배우는 것
0. JWT(JSON Web Token) = 두 당사자가 주고받을 클레임을 짧은 문자열 하나에 담는 형식 (IETF RFC 7519, 2015)
1. 구조: 헤더(알고리즘) . 페이로드(클레임) . 서명 — 점으로 나뉜 세 부분
   ⚠️ 페이로드는 Base64url로 바꿨을 뿐, 서명만 한 JWT는 암호화가 아님 → 토큰을 가진 누구나 읽으니 비밀번호 · 개인정보는 넣지 않기
2. 서명: b64(Base64url)와 hmac(HMAC-SHA256)으로 헤더.페이로드를 비밀키로 계산 = HS256. 직접 만든 서명이 토큰의 서명과 똑같음
3. 검증: 서명을 다시 계산해 맞춰 보면 원본은 통과, role을 admin으로 바꾼 위조는 서명 불일치
   만료: exp는 1970-01-01 UTC부터 센 초 단위 시각, 그 시각이 되면 만료
4. 세션과 비교: 세션은 서버가 저장하고 요청마다 찾음 / JWT는 기본적으로 서버가 토큰을 따로 저장하지 않고 서명만 확인 → 만료 전 무효화가 어려우니 만료를 짧게
5. 주의: alg를 none으로 바꾼 토큰은 알고리즘을 HS256으로 고정해 거부 (실무에선 검증된 라이브러리에 algorithms를 정해 줌)
   보관: localStorage · sessionStorage는 XSS 스크립트가 그대로 읽음 → OWASP는 HttpOnly 쿠키를 권장, 쿠키면 CSRF 대책도 함께

💡 실제 HS256 비밀키는 'my-secret' 같은 짧은 문자열이 아니라 32바이트 이상 무작위 값을 쓰고, 코드에 직접 적지 않아요

✅ 영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1)
📚 근거: IETF RFC 7519(JWT) · RFC 7515(JWS) · RFC 7518(JWA) · RFC 8725(JWT 모범 사례) · OWASP JSON Web Token / Session Management Cheat Sheet

#CS #웹보안 #JWT #자바스크립트 #javascript #shorts
```

## 썸네일

`output/cs-jwt-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-jwt-shorts-thumb.png" "file://$PWD/cs-jwt-shorts/thumbnail.html"
```
