# 스펙: CS — 쿠키 · XSS · HttpOnly (세 편)

Status: resolved

## Problem Statement

과제로 "쿠키, HttpOnly, XSS를 각각 쇼츠로 만들어 업로드"가 나왔다. 매일 올리는 쇼츠와 별개이며, 2026-12-09 당일에 세 편 모두 올린다.
시청자는 쿠키가 무엇이고 어떻게 오가는지, XSS가 어떻게 일어나고 어떻게 막는지, HttpOnly가 무엇을 막고 무엇을 못 막는지 모른다.

## Solution

CS 시리즈(편 번호 없음, 편마다 독립된 강의) 형식으로 세 편을 만든다. 디자인·제작 방식은 다른 CS 편과 같다.

- 순서: 쿠키 → XSS → HttpOnly. 폴더 `cs-cookie-shorts` · `cs-xss-shorts` · `cs-httponly-shorts`
- pill: 쿠키 `CS · 웹`, XSS · HttpOnly `CS · 웹 보안`. 해시태그는 `#디자인패턴` 대신 `#웹` / `#웹보안`
- 제목: `CS: 쿠키 | …`, `CS: XSS | …`, `CS: HttpOnly 쿠키 | …`
- 예제 실행: 서버 쪽은 Node, 브라우저 쪽은 `nodeshorts.webrun()`. webrun은 `server.js`(node:http)를 띄우고 헤드리스 Chrome(`tools/chrome-console.mjs`, DevTools 프로토콜)으로 페이지를 열어, 페이지가 찍은 콘솔 출력을 대본의 기대 결과와 대조한다. 새 패키지는 설치하지 않는다
- 편끼리 독립: HttpOnly 편 안에 XSS 요약 장면을 둔다. 쿠키 편은 HttpOnly를 이름만, XSS 편은 방어 한 줄로만 다룬다. 예시는 편마다 고르되(일부러 맞추지 않음) 로그인 세션 쿠키 `sid=abc123`, 회원 `민지`가 자연스럽게 쓰인다
- 나레이션 발음: 쿠키, 셋 쿠키, 도큐먼트 쿠키, 엑스에스에스, 에이치티티피 온리, 세임사이트, 씨에스피, 이너 에이치티엠엘, 텍스트 콘텐트
- 사실 근거: [research.md](research.md) (공식 문서, 2026-12-09 확인). 도입 출처
  - 쿠키: IETF RFC 6265(2011) — 상태 없는 HTTP에서 상태 유지. 그 전엔 넷스케이프 쿠키 명세(RFC 6265 본문)
  - XSS: OWASP 정의(인젝션의 한 종류), 이름은 2000년 1월 마이크로소프트 보안 엔지니어들(Microsoft 블로그 "Happy 10th birthday Cross-Site Scripting!"), OWASP Top 10:2025 A05 Injection
  - HttpOnly: RFC 6265 §4.1.2.6, 2002년 무렵 IE6 SP1에서 처음(OWASP HttpOnly 페이지)

### 쿠키 편 (진행 5칸)

| id | 칸 | 내용 | 실행 |
|---|---|---|---|
| hook | — | 정의: 서버가 브라우저에 저장해 두는 작은 데이터, 상태 없는 HTTP에서 상태 유지. 출처 `IETF RFC 6265 (2011)` | — |
| problem | 1 | `/login` 뒤 `/me`를 보내도 서버는 모름 → `누구세요?` | Chrome |
| flow | 2 | `Set-Cookie: sid=abc123` → 다음 요청부터 `Cookie` 자동 전송 → `민지님 안녕하세요` | Chrome |
| js | 2 | `document.cookie`로 읽기·쓰기 | Chrome |
| life | 3 | 세션 쿠키·영구 쿠키, Max-Age 우선, `Max-Age=0` 삭제 | Chrome |
| scope | 3 | Domain · Path. Domain을 적으면 하위 도메인까지 넓어진다 | — |
| attrs | 4 | Secure · SameSite(기본 Lax는 크롬 계열만 → 직접 적기) · HttpOnly(이름만) | — |
| third | 4 | 퍼스트·서드파티. 사파리 차단, 파이어폭스 분리, 크롬 기본 허용(2025 철회) | — |
| storage | 5 | localStorage와 비교: 쿠키는 매 요청에 실린다. 4KB는 최소 지원치 | — |
| outro | — | 정리 | — |

### XSS 편 (진행 5칸)

| id | 칸 | 내용 | 실행 |
|---|---|---|---|
| hook | — | OWASP 정의, 2000년 마이크로소프트, Top 10:2025 A05 | — |
| problem | 1 | 댓글을 `innerHTML`로 → `<img src=x onerror=…>` 실행. `<script>`는 innerHTML로는 실행 안 됨 | Chrome |
| types | 2 | 저장형 · 반사형 · DOM 기반 | — |
| damage | 2 | 실행된 스크립트가 `document.cookie`를 읽고, 사용자 대신 요청 | Chrome |
| text | 3 | 방어 ① `textContent` | Chrome |
| escape | 3 | 방어 ② 출력할 때 `& < > " '` 이스케이프 | Node |
| csp | 4 | 방어 ③ CSP nonce: nonce 없는 인라인 스크립트 차단. CSP만 믿지 말 것, X-XSS-Protection 폐기 | Chrome |
| frame | 4 | 프레임워크 자동 이스케이프와 예외(`dangerouslySetInnerHTML` · `v-html`), HTML 허용 시 정제(DOMPurify) | — |
| sum | 5 | 출력할 때 처리, 여러 겹. HttpOnly는 피해를 줄이는 장치 | — |
| outro | — | 정리 | — |

### HttpOnly 편 (진행 5칸)

| id | 칸 | 내용 | 실행 |
|---|---|---|---|
| hook | — | RFC 6265 정의, 2002 IE6 SP1 | — |
| problem | 1 | `document.cookie`에 `sid`가 보인다 | Chrome |
| xss | 1 | XSS 요약: 남이 넣은 스크립트가 그 값을 밖으로 보낸다(보여 주기만) | — |
| set | 2 | `Set-Cookie: sid=abc123; HttpOnly` → `theme=dark`만 보임 | Chrome |
| sent | 2 | 그래도 요청엔 실린다 → `민지님 안녕하세요` | Chrome |
| jsset | 3 | `document.cookie = 'x=1; HttpOnly'`는 무시 | Chrome |
| limit | 4 | XSS 자체는 못 막는다: 공격 스크립트의 `fetch`에도 쿠키가 실린다 | Chrome |
| combo | 4 | `__Host-sid=…; Secure; HttpOnly; SameSite=Strict; Path=/` (OWASP) | — |
| store | 5 | 세션 ID를 localStorage에 두지 말 것(OWASP), 쿠키면 CSRF 대책도 | — |
| outro | — | 정리 | — |

## Out of Scope

티켓 파일(과제 마감 때문에 세 편을 스펙 하나로 바로 구현), 커밋·푸시(사용자가 요청할 때만).
