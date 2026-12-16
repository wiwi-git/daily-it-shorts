# 유튜브 업로드: CS openapi-typescript

형식: [docs/youtube-upload.md](../../docs/youtube-upload.md) "CS 시리즈". 꺾쇠 없음.

## 제목

```
CS: openapi-typescript | 타입 생성 · paths · components · 실행 중 검사 없음 · 업데이트 중단 #shorts
```

## 설명

```
CS, openapi-typescript! OpenAPI(흔히 스웨거라고 부르는) 스키마를 TypeScript 타입으로 바꿔 주는 도구예요. 명령 한 줄로 타입 파일을 만들고, 서버가 바뀌면 컴파일 단계에서 어긋남을 잡는 걸 직접 실행해 보며 알아봐요. 2026년 9월 업데이트를 멈춘 이유와, 지금 쓰고 있다면 할 일까지 정리해요.

📌 오늘 배우는 것
0. openapi-typescript = OpenAPI 3.0 · 3.1 스키마로 TypeScript 타입만 만드는 도구 (실행 코드는 만들지 않음, 2018년 시작, 2026년 9월 하루 약 700만 다운로드)
1. 문제: API 응답 타입을 손으로 적으면 서버가 필드 이름을 바꿔도 타입은 그대로 → 화면이 깨질 때까지 모름
   스키마: paths에는 경로와 응답, components.schemas에는 User의 모양 (id · name 필수, email 선택)
2. 생성: npx openapi-typescript openapi.json -o schema.d.ts → User는 id: number, name: string, 필수가 아닌 email에는 물음표(email?)
   사용: import type으로 components를 가져와 components["schemas"]["User"]를 꺼내 씀 → tsc 통과, 실행하면 Minji
3. 효과: 서버가 name을 displayName으로 바꾼 뒤 다시 생성하면 같은 코드에서 tsc가 'name' does not exist 오류 → 컴파일 단계에서 발견
   ⚠️ 주의: 만들어진 건 타입뿐, 실행 중에 실제 응답을 검사하지 않음 → JSON.parse 결과를 User로 선언하면 컴파일은 통과해도 실행하면 undefined
4. 업데이트 중단: 2026-09-19 공지(maintenance mode), 보안 패치도 더는 없음, 마지막 버전 7.13.0, 공식 지원 범위는 TypeScript 5.x
   왜 멈췄나: 메인테이너의 건강 문제와 삶의 변화로 시간이 줄었음 — 돈이 아니라 시간의 문제5. 지금 쓴다면: package.json에 캐럿(^) 없이 정확한 버전 "7.13.0"으로 고정, npm ci로 락파일 그대로 설치, 공지가 권하듯 옮겨 갈 대안 검토

💡 Swagger 2.0 문서는 openapi-typescript 5.x 이하 버전에서만 지원해요

✅ 영상 속 예제는 모두 Node.js로 실제 실행해서 확인한 결과예요 (Node.js v24.11.1 · openapi-typescript 7.13.0 · typescript 5.9.3)
📚 근거: openapi-typescript 공식 문서 · GitHub 이슈 #2874(업데이트 중단 공지) · npm 레지스트리 · npm ci 공식 문서

#CS #개발도구 #openapi #타입스크립트 #typescript #shorts
```

## 썸네일

`output/cs-openapi-typescript-shorts-thumb.png` (1080×1920, 하단 300px 비움). `python3 build.py`가 `thumbnail.html`을 만들고, 저장소 루트에서 렌더링:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/output/cs-openapi-typescript-shorts-thumb.png" "file://$PWD/cs-openapi-typescript-shorts/thumbnail.html"
```
