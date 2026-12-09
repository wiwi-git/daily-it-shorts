# 유튜브 업로드: CS 쿠키 · XSS · HttpOnly 쿠키 (과제 3편)

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈". 꺾쇠(`<` `>`)는 쓰지 않았다. 올리는 순서: 쿠키 → XSS → HttpOnly.

---

## 1. 쿠키 — `output/cs-cookie-shorts.mp4`

### 제목

```
CS: 쿠키 | Set-Cookie · document.cookie · Max-Age · Domain · SameSite · 서드파티 쿠키 #shorts
```

### 설명

```
CS, 쿠키! 서버가 브라우저에 저장해 두고, 브라우저가 요청마다 실어 보내는 작은 데이터예요. 상태가 없는 HTTP에서 로그인을 어떻게 이어 가는지, 쿠키의 수명 · 범위 · 보안 속성을 실제 브라우저 예제로 알아봐요.

📌 오늘 배우는 것
0. 쿠키 = 서버가 Set-Cookie 헤더로 저장시키고, 브라우저가 Cookie 헤더로 자동 전송하는 작은 이름=값 데이터 (IETF RFC 6265, 2011 · 그 전엔 넷스케이프 쿠키 명세)
1. 문제: HTTP는 요청마다 따로라서 /login 뒤 /me를 보내도 서버는 누군지 모름 → 누구세요?
2. 주고받기: 로그인 응답에 Set-Cookie: sid=abc123 → 다음 요청부터 Cookie로 자동 전송 → 민지님 안녕하세요
   document.cookie: 대입하면 쿠키 하나가 추가(덮어쓰지 않음), 읽으면 보이는 쿠키가 한 줄로
3. 수명: Expires · Max-Age가 없으면 세션 쿠키(기본적으로 브라우저를 닫으면 사라짐), 둘 다 있으면 Max-Age가 우선, Max-Age=0이면 삭제
   범위: Domain을 안 적으면 그 호스트에만, 적으면 하위 도메인까지 넓어짐 · Path는 범위를 좁힐 뿐 보안 수단이 아님
4. 보안 속성: Secure(HTTPS 요청에만) · SameSite(다른 사이트에서 시작된 요청에 실을지, 안 적었을 때 기본값은 브라우저마다 다르니 직접 적기) · HttpOnly(JS가 못 읽음)
   서드파티 쿠키: 사파리는 기본 차단, 파이어폭스는 사이트별로 따로 보관, 크롬은 2025년 폐지 계획을 접어 기본 허용
5. localStorage와 비교: 쿠키는 조건이 맞는 요청마다 서버로 감 → 작게 유지. 쿠키 하나는 이름과 값을 합쳐 4KB 안팎이 한도

✅ 영상 속 예제는 모두 Node.js 서버와 Chrome(헤드리스)으로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1 · Chrome 157)
📚 근거: IETF RFC 6265 · draft-ietf-httpbis-rfc6265bis · MDN Using HTTP cookies · Set-Cookie · Google Privacy Sandbox 공지(2025) · WebKit Full Third-Party Cookie Blocking · Mozilla Total Cookie Protection

#CS #웹 #쿠키 #cookie #자바스크립트 #javascript #shorts
```

### 썸네일

`output/cs-cookie-shorts-thumb.png`

---

## 2. XSS — `output/cs-xss-shorts.mp4`

### 제목

```
CS: XSS | innerHTML · onerror · 저장형·반사형·DOM · textContent · 이스케이프 · CSP #shorts
```

### 설명

```
CS, XSS! 믿을 만한 사이트에 공격자의 스크립트를 끼워 넣어, 다른 사용자의 브라우저에서 실행되게 하는 공격이에요. 댓글 하나가 어떻게 코드가 되는지 실제 브라우저로 보여 주고, 막는 방법을 여러 겹으로 정리해요.

📌 오늘 배우는 것
0. XSS(Cross-Site Scripting) = OWASP가 인젝션의 한 종류로 보는 공격 · 이름은 2000년 1월 마이크로소프트 보안 엔지니어들 · OWASP Top 10:2025에서는 A05 Injection
1. 문제: 댓글을 innerHTML로 넣으면 img 태그의 onerror 코드가 실행됨 (innerHTML로 넣은 script 태그는 실행되지 않음)
2. 종류: 저장형(서버에 저장돼 보는 사람마다) · 반사형(요청의 값이 응답에 그대로) · DOM 기반(페이지 JS가 주소 같은 값을 그대로 넣음)
   피해: 실행된 스크립트가 document.cookie로 로그인 쿠키를 읽거나, 사용자 대신 요청을 보냄
3. 방어 ① textContent: 같은 댓글을 글자로만 넣음
   방어 ② 출력할 때 이스케이프: & 꺾쇠 " ' 다섯 글자를 바꿈. 입력이 아니라 출력할 때, 속성 · URL · JS 안은 문맥마다 방법이 다름
4. 방어 ③ CSP: nonce가 맞는 스크립트만 실행 → 끼워 넣은 onerror는 차단. 추가 방어막일 뿐이고, X-XSS-Protection 헤더는 폐기됨
   프레임워크: React · Vue는 기본적으로 자동 이스케이프, dangerouslySetInnerHTML · v-html은 예외 → HTML을 허용해야 하면 DOMPurify 같은 도구로 정제
5. 여러 겹: 출력 처리 → 정제 → CSP → 로그인 쿠키엔 HttpOnly(뚫려도 쿠키는 못 읽게)

✅ 영상 속 예제는 모두 Node.js 서버와 Chrome(헤드리스)으로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1 · Chrome 157)
📚 근거: OWASP Cross Site Scripting · XSS Prevention Cheat Sheet · DOM based XSS Prevention Cheat Sheet · OWASP Top 10:2025 A05 · MDN innerHTML · CSP · web.dev Strict CSP · Microsoft, Happy 10th birthday Cross-Site Scripting!(2009)

#CS #웹보안 #XSS #자바스크립트 #javascript #shorts
```

### 썸네일

`output/cs-xss-shorts-thumb.png`

---

## 3. HttpOnly 쿠키 — `output/cs-httponly-shorts.mp4`

### 제목

```
CS: HttpOnly 쿠키 | document.cookie · XSS · 요청엔 실린다 · 서버만 설정 · Secure · SameSite #shorts
```

### 설명

```
CS, HttpOnly 쿠키! 쿠키에 붙이면 자바스크립트로는 읽을 수 없고, HTTP 요청에만 실리게 하는 속성이에요. 무엇을 막고 무엇은 못 막는지 실제 브라우저 예제로 확인해요.

📌 오늘 배우는 것
0. HttpOnly = document.cookie 같은 HTTP 외 API에서 쿠키를 숨기는 속성 (IETF RFC 6265 · 2002년 무렵 IE6 SP1에서 처음, OWASP)
1. 문제: 보통 쿠키는 document.cookie로 세션 ID까지 그대로 보임 → XSS로 끼워 넣은 스크립트가 읽어서 밖으로 보낼 수 있음
2. 붙이기: 서버의 Set-Cookie에 HttpOnly 한 단어 → document.cookie에는 theme=dark만 보임
   그래도 요청엔 실림: fetch로 /me를 요청하면 서버는 민지님 안녕하세요
3. 서버만: JS로 HttpOnly 쿠키를 만들거나 같은 이름으로 덮어쓰려 하면 무시됨
4. 한계: XSS 자체는 못 막음. 끼워 넣은 스크립트의 요청에도 쿠키가 자동으로 실림 → 출력 이스케이프 · CSP와 함께
   OWASP 권장 조합: __Host- 접두사 · Path=/ · Secure · HttpOnly · SameSite=Strict
5. 저장 위치: 세션 ID를 localStorage 같은 웹 스토리지에 두지 않기(OWASP) · 쿠키는 자동으로 실리니 SameSite · CSRF 토큰 같은 CSRF 대책도 함께

✅ 영상 속 예제는 모두 Node.js 서버와 Chrome(헤드리스)으로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1 · Chrome 157)
📚 근거: IETF RFC 6265 4.1.2.6 · draft-ietf-httpbis-rfc6265bis · OWASP HttpOnly · Session Management Cheat Sheet · HTML5 Security Cheat Sheet · MDN Set-Cookie · Document.cookie

#CS #웹보안 #HttpOnly #쿠키 #자바스크립트 #javascript #shorts
```

### 썸네일

`output/cs-httponly-shorts-thumb.png`

---

썸네일은 저장소 루트에서 렌더링(영상 폴더 이름만 바꿔 세 번):

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-cookie-shorts-thumb.png" "file://$PWD/cs-cookie-shorts/thumbnail.html"
```
