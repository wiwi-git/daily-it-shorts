# 스펙: CS — DB와 메시지 발행의 불일치

Status: resolved

2027-01-01 사용자가 스펙과 대본을 확인하고 제작을 승인했다("이대로 제작"). 대본 원본은 `cs-dual-write-shorts/script.json`.

## Problem Statement

주문을 저장하고 메시지를 보내는 코드는 흔하지만, 둘 중 하나만 성공할 수 있다는 점은 놓치기 쉽다. 순서를 바꾸거나 재시도하면 해결된다고 생각하기도 한다.

## Solution

"주문은 저장됐는데 메시지가 사라졌다면?" 하나로 잇는다: 쓰는 곳이 둘 → 어느 순서든 어긋남 → 메시지도 DB에 함께 저장(아웃박스) → 릴레이가 전송 → 중복은 멱등 소비자가 처리 → 코드로 확인.

- 규격: 1080×1920, 2분 55초 이하, 1.2배 템포. 제작 방식은 `cs-token-theft-shorts` 그대로
- 폴더 `cs-dual-write-shorts`, pill `CS · 데이터베이스`, 브랜드 `<em>DB·메시지 불일치</em> 정리`
- 진행 표시: 1 이중 쓰기 / 2 순서 문제 / 3 아웃박스 / 4 중복 처리 / 5 직접 확인
- 예시 데이터: 주문 서버·포인트 서버, 주문 1건당 500점 적립
- 색: 주문 = 초록, 메시지 = 주황, 포인트 = 보라, 장애·취소 = 빨강
- 이론은 그림, 실행 코드는 직접 확인만. `db.mjs`(표 준비)는 저장소에 두고, 화면에는 두 표의 열만 메모로 보여 준다

## 장면과 대본

16장면, 나레이션 1352자(직전 편 1,437자). 승인되면 `cs-dual-write-shorts/script.json`이 원본이 된다.

| id | 라벨 | 화면 | 나레이션 |
|---|---|---|---|
| hook | 도입 | 제목 + 주문 DB에는 주문이 있고 포인트 서버는 비어 있는 그림 + 칩(이중 쓰기 · 아웃박스 · 멱등 소비자) | 씨에스, 디비와 메시지 발행의 불일치! 주문은 저장됐는데, 주문 완료 메시지가 사라졌어요. 왜 이런 일이 생기고, 어떻게 막는지 볼게요. |
| flow | 1. 메시지 발행 | 주문 서버 → 주문 DB, 주문 서버 → 메시지 브로커 → 포인트 서버 | 주문이 들어오면, 주문 서버는 데이터베이스에 주문을 저장하고, 메시지 브로커에 주문 완료 메시지를 보내요. 브로커는 메시지를 받아 전달하는 서버예요. 포인트 서버는 이 메시지를 받고 포인트를 적립해요. |
| dual | 1. 이중 쓰기 | 쓰는 곳 두 군데를 강조, DB만 트랜잭션 테두리로 묶음. 라벨 `dual write` | 여기서 쓰는 곳은 두 군데예요. 이걸 이중 쓰기라고 해요. 데이터베이스 트랜잭션은 그 데이터베이스 안의 작업만 묶어요. 브로커에 보내는 일은 그 밖에 있어요. |
| lost | 2. 저장하고 보내면 | 시간축: 커밋 ✓ → 서버 장애 → 발행 ✗. 결과 `주문 있음 · 메시지 없음` | 먼저 커밋하고 메시지를 보내 볼게요. 커밋한 직후에 서버가 멈추면, 주문은 있는데 메시지는 없어요. 고객은 포인트를 받지 못해요. |
| ghost | 2. 보내고 저장하면 | 시간축: 발행 ✓ → 커밋 실패 → 롤백. 결과 `주문 없음 · 메시지 있음` | 순서를 바꾸면 어떨까요? 메시지를 보냈는데 커밋이 실패하면, 없는 주문에 포인트가 쌓여요. 롤백해도 이미 보낸 메시지는 되돌릴 수 없어요. |
| retry | 2. 재시도로는 | 서버 메모리 속 `보낼 메시지`가 장애와 함께 사라지는 그림 + 2단계 커밋 카드(DB와 브로커 모두 지원해야 함) | 재시도하면 될까요? 서버가 멈추면, 메시지를 보내야 한다는 사실도 메모리에서 함께 사라져요. 투 페이즈 커밋은 데이터베이스와 브로커가 모두 지원해야 쓸 수 있어요. |
| outbox | 3. 아웃박스 | 트랜잭션 테두리 하나 안에 orders 행과 outbox 행. 라벨 `transactional outbox` | 그래서 메시지를 바로 보내지 않고, 데이터베이스에 먼저 적어요. 주문과 보낼 메시지를 한 트랜잭션으로 저장하면, 둘 다 저장되거나 둘 다 취소돼요. 이게 트랜잭셔널 아웃박스 패턴이에요. |
| relay | 3. 메시지 릴레이 | outbox 표 → 릴레이 → 브로커, 보낸 행은 `보냄`으로 바뀜 | 보내는 일은 메시지 릴레이가 따로 맡아요. 아웃박스 테이블에서 아직 안 보낸 메시지를 읽어 브로커에 보내고, 보냄으로 표시해요. 중간에 멈춰도 메시지는 테이블에 남아 있어서, 다시 켜지면 이어서 보내요. |
| ways | 3. 읽는 방법 | 두 카드: 폴링(polling publisher) / 트랜잭션 로그(transaction log tailing) | 릴레이가 읽는 방법은 두 가지예요. 테이블을 주기적으로 조회하는 폴링과, 데이터베이스의 트랜잭션 로그를 따라 읽는 방법이에요. |
| dup | 4. 중복 발행 | 시간축: 발행 ✓ → 장애 → 표시 ✗ → 다시 발행. 라벨 `at-least-once` | 그런데 릴레이가 메시지를 보낸 뒤, 표시하기 전에 멈추면요? 다시 켜졌을 때 같은 메시지를 또 보내요. 메시지를 잃지는 않지만, 두 번 갈 수 있어요. |
| idem | 4. 멱등 소비자 | 포인트 서버의 `처리한 메시지 ID` 표, 같은 ID는 건너뜀. 메모: 실제로는 ID와 포인트를 한 트랜잭션으로 저장해요 | 그래서 받는 쪽은 멱등해야 해요. 같은 메시지를 여러 번 받아도 결과가 같아야 한다는 뜻이에요. 처리한 메시지의 아이디를 저장해 두고, 이미 있으면 건너뛰어요. |
| code_order | 5. 주문 저장 | `order.mjs` 전체 + 메모로 두 표의 열 | 코드로 확인해 볼게요. 비긴과 커밋 사이에서 주문과 메시지를 함께 저장해요. 중간에 장애가 나면 롤백해서 둘 다 취소해요. |
| code_relay | 5. 릴레이 | `relay.mjs`의 relay 함수. 메모: 예제에서는 브로커 없이 바로 전달해요 | 릴레이는 안 보낸 메시지를 읽어 전달하고, 보냄으로 표시해요. 크래시가 참이면, 표시하기 전에 멈춰요. |
| code_point | 5. 포인트 적립 | `point.mjs` 전체 | 포인트 서버는 이미 처리한 아이디면 중복이라고 출력하고 끝내요. 처음 보는 아이디면 500점을 적립해요. |
| code_run | 5. 실행 | `main.mjs`의 호출 부분과 실행 결과 | 주문 두 개 중 두 번째는 장애를 냈어요. 주문도 메시지도 한 건씩만 남아요. 릴레이가 도중에 멈춰 같은 메시지를 또 보냈지만, 적립은 한 번뿐이에요. |
| outro | 정리 | 네 줄 목록 강조 + 👍 구독 · 좋아요 | 정리할게요. 디비 저장과 메시지 발행은 따로 실패할 수 있어요. 아웃박스는 주문과 메시지를 함께 저장해요. 릴레이가 나중에 메시지를 보내요. 중복은 멱등한 소비자가 걸러요. 구독과 좋아요 부탁해요. |

## 실행 예제

Node.js v26.13.1 내장 `node:sqlite`의 메모리 DB로 실행해 아래 결과를 확인했다. 모든 줄이 33자 이하다. `node:sqlite`는 아직 정식 안정 단계가 아니다(release candidate).

`db.mjs`

```js
import { DatabaseSync }
  from "node:sqlite";
const db =
  new DatabaseSync(":memory:");
db.exec(`
CREATE TABLE orders(id INTEGER);
CREATE TABLE outbox(
  id INTEGER PRIMARY KEY,
  msg TEXT,
  sent INTEGER DEFAULT 0)`);
export const run = (sql, ...v) =>
  db.prepare(sql).run(...v);
export const all = (sql) =>
  db.prepare(sql).all();
```

`order.mjs`

```js
import { run } from "./db.mjs";
export function order(id, fail) {
  run("BEGIN");
  try {
    run(`INSERT INTO orders
      VALUES (?)`, id);
    run(`INSERT INTO outbox(msg)
      VALUES (?)`, `주문 ${id}`);
    if (fail) throw Error("장애");
    run("COMMIT");
  } catch {
    run("ROLLBACK");
  }
}
```

`relay.mjs`

```js
import { run, all }
  from "./db.mjs";
import { receive }
  from "./point.mjs";
export function relay(crash) {
  const rows = all(`SELECT *
    FROM outbox WHERE sent = 0`);
  for (const m of rows) {
    receive(m);
    if (crash) return;
    run(`UPDATE outbox
      SET sent = 1
      WHERE id = ?`, m.id);
  }
}
```

`point.mjs`

```js
const done = new Set();
let point = 0;
export function receive(m) {
  if (done.has(m.id)) {
    console.log(m.msg, "중복");
    return;
  }
  done.add(m.id);
  point += 500;
  console.log(m.msg, "적립",
    point);
}
```

`main.mjs`

```js
import { all } from "./db.mjs";
import { order }
  from "./order.mjs";
import { relay }
  from "./relay.mjs";
order(1);
order(2, true);
for (const t of
  ["orders", "outbox"]) {
  const rows = all(
    `SELECT * FROM ${t}`);
  console.log(t, rows.length);
}
relay(true);
relay();
```

실행 결과

```text
orders 1
outbox 1
주문 1 적립 500
주문 1 중복
```

## 구현할 때

`docs/glossary/database.md`에 이중 쓰기·트랜잭셔널 아웃박스·메시지 릴레이·멱등 소비자를 추가한다.

## Out of Scope

이벤트 소싱, 사가, 브로커별 설정(Kafka 트랜잭션·RabbitMQ confirm), 메시지 순서 보장, 아웃박스 표 정리, 릴레이 여러 대의 동시 실행

## 업로드 제목 초안

`CS: DB와 메시지 발행의 불일치 | 이중 쓰기 · 아웃박스 패턴 · 멱등 소비자 #shorts`
